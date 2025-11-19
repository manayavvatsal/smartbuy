import cv2
import numpy as np
import requests
from tensorflow.keras.applications.resnet50 import ResNet50, preprocess_input
from tensorflow.keras.models import Model
from tensorflow.keras.preprocessing import image
from sklearn.metrics.pairwise import cosine_similarity
import os

# Load pre-trained ResNet50 model + higher level layers
# We remove the final classification layer to get feature vectors
base_model = ResNet50(weights='imagenet')
model = Model(inputs=base_model.input, outputs=base_model.get_layer('avg_pool').output)

def extract_features(img_path):
    """
    Extract a 2048-dimensional feature vector from an image using ResNet50.
    """
    try:
        img_array = None
        # Check if the image path is a URL
        if img_path.startswith('http'):
            try:
                response = requests.get(img_path, stream=True, timeout=10)
                response.raise_for_status() # Raise an exception for bad status codes
                img_array = np.asarray(bytearray(response.content), dtype=np.uint8)
                img = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
            except requests.exceptions.RequestException as e:
                print(f"Error fetching image from URL {img_path}: {e}")
                return np.zeros(2048) # Return zero vector on error
        else:
            # Load image from local path
            if not os.path.exists(img_path):
                print(f"Local image file not found: {img_path}")
                return np.zeros(2048)
            img = cv2.imread(img_path)

        if img is None:
            print(f"Could not decode image from path: {img_path}")
            return np.zeros(2048)

        # Convert BGR to RGB (OpenCV loads as BGR)
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Resize image to (224, 224) as required by ResNet50
        img = cv2.resize(img, (224, 224))
        
        # Convert to array and expand dimensions to match model input (1, 224, 224, 3)
        x = image.img_to_array(img)
        x = np.expand_dims(x, axis=0)
        x = preprocess_input(x)
        
        # Extract features
        features = model.predict(x)
        
        return features.flatten()
    except Exception as e:
        print(f"General error during feature extraction: {str(e)}")
        return np.zeros(2048)  # Return zero vector if extraction fails

def calculate_image_match_score(image_url, reference_images=None):
    """
    Calculate a normalized image match score for a product image.
    The score is a value between 0 and 1.
    """
    try:
        # Extract features from the product image
        product_features = extract_features(image_url)
        
        # If no reference images are provided, we can't calculate a relative score.
        # We can return a default score or a score based on some internal metric.
        # For this project, we'll return a default score.
        if reference_images is None or len(reference_images) == 0:
            return 0.7  # Default score, assuming images are generally okay
        
        # Calculate similarity with reference images
        similarities = []
        for ref_img in reference_images:
            ref_features = extract_features(ref_img)
            # Cosine similarity returns a value between -1 and 1. We map it to 0-1.
            similarity = cosine_similarity([product_features], [ref_features])[0][0]
            # Normalize to [0, 1] range
            normalized_similarity = (similarity + 1) / 2
            similarities.append(normalized_similarity)
        
        # Return the average similarity
        if not similarities:
            return 0.5 # Return neutral score if no similarities were calculated
            
        avg_similarity = np.mean(similarities)
        return float(avg_similarity)
    except Exception as e:
        print(f"Error calculating image match score: {str(e)}")
        return 0.5  # Default score if calculation fails