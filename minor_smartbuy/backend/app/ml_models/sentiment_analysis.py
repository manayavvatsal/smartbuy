from transformers import pipeline
import numpy as np

# Initialize sentiment analysis pipeline
# This will download the model on the first run
# Using a lightweight model for efficiency
try:
    sentiment_pipeline = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
except Exception as e:
    print(f"Failed to load sentiment analysis model: {e}")
    # Fallback to a dummy pipeline if model loading fails
    class DummyPipeline:
        def __call__(self, text):
            return [{'label': 'POSITIVE', 'score': 0.5}]
    sentiment_pipeline = DummyPipeline()


def analyze_review_sentiment(review_text):
    """
    Analyze the sentiment of a single review text.
    Returns a score between 0 (very negative) and 1 (very positive).
    """
    try:
        if not review_text or not isinstance(review_text, str):
            return 0.5 # Neutral score for empty or invalid text
            
        # Truncate the review text if it's too long for the model
        # Most transformer models have a max sequence length (e.g., 512 tokens)
        if len(review_text) > 512:
            review_text = review_text[:512]
        
        # Get sentiment prediction
        result = sentiment_pipeline(review_text)[0]
        
        # The pipeline returns a label ('POSITIVE' or 'NEGATIVE') and a score (confidence)
        # We want a unified score where 0 is negative and 1 is positive
        if result['label'] == 'POSITIVE':
            return float(result['score'])
        else: # 'NEGATIVE'
            # The score is the confidence of it being negative. We want the opposite.
            return float(1 - result['score'])
    except Exception as e:
        print(f"Error analyzing sentiment for text '{review_text[:50]}...': {str(e)}")
        return 0.5  # Default to neutral score if analysis fails

def calculate_sentiment_score(reviews):
    """
    Calculate the overall sentiment score for a list of reviews.
    The final score is scaled to a 1-5 rating system to match the UI.
    """
    if not reviews:
        return 0.0
    
    try:
        # Analyze sentiment for each review
        sentiment_scores = []
        for review in reviews:
            review_text = review.get('text', '')
            if review_text:
                sentiment = analyze_review_sentiment(review_text)
                sentiment_scores.append(sentiment)
        
        if not sentiment_scores:
            return 2.5 # Default to neutral if no valid reviews were analyzed

        # Calculate the average sentiment score (0 to 1)
        avg_sentiment = np.mean(sentiment_scores)
        
        # Scale the 0-1 score to a 1-5 rating system
        # 0 -> 1, 0.5 -> 3, 1 -> 5
        scaled_score = 1 + (avg_sentiment * 4)
        
        return float(scaled_score)
    except Exception as e:
        print(f"Error calculating overall sentiment score: {str(e)}")
        return 2.5  # Default to neutral score if calculation fails