from pymongo import MongoClient
import os
import json
from datetime import datetime
from app.ml_models.sentiment_analysis import calculate_sentiment_score

# This connection string now matches your Flask app's connection string
# It uses the IP address and has no authentication.
MONGO_URI = 'mongodb://localhost:27017/smartbuy'

try:
    # Attempt to connect to MongoDB
    client = MongoClient(MONGO_URI)
    print("Successfully connected to MongoDB.")

    # Select the database
    db = client.smartbuy
    print("Using database: 'smartbuy'")

    # Clear existing data (optional, but good for a clean start)
    result_delete = db.products.delete_many({})
    print(f"Cleared {result_delete.deleted_count} old products.")

    # Load products from JSON file
    try:
        with open('data.json', 'r') as file:
            products_to_add = json.load(file)
        print(f"Loaded {len(products_to_add)} products from data.json")
    except FileNotFoundError:
        print("Error: data.json file not found. Please make sure the file exists in the backend directory.")
        exit(1)
    except json.JSONDecodeError:
        print("Error: Invalid JSON format in data.json file.")
        exit(1)

    # Process each product to calculate sentiment scores
    processed_products = []
    for product in products_to_add:
        print(f"Processing sentiment analysis for: {product['title']}")
        
        # Calculate sentiment score using the ML model
        verified_review_score = calculate_sentiment_score(product['reviews'])
        
        # Calculate average rating
        avg_rating = sum(r['rating'] for r in product['reviews']) / len(product['reviews']) if product['reviews'] else 0
        
        # Set image_match_score to 0 for now (as requested)
        image_match_score = 0
        
        # Calculate combined score (70% review sentiment, 30% image match)
        combined_score = (verified_review_score * 0.7) + (image_match_score * 0.3)
        
        # Create the final product document with the structure expected by your database
        final_product = {
            "platform": product['product_links'][0]['platform'],  # Use the first platform
            "product_id": product['id'],
            "title": product['title'],
            "category": product['category'],
            "price": product['price'],
            "image_url": product['image_url'],
            "product_link": product['product_links'][0]['link'],  # Use the first link
            "description": product['description_match'],
            "reviews": product['reviews'],
            "avg_rating": avg_rating,
            "verified_review_score": verified_review_score,
            "image_match_score": image_match_score,
            "combined_score": combined_score,
            "last_updated": datetime.now()
        }
        
        processed_products.append(final_product)
        print(f"Sentiment score: {verified_review_score:.2f}, Average rating: {avg_rating:.2f}")

    # Insert the processed data
    result = db.products.insert_many(processed_products)
    print(f"Successfully inserted {len(result.inserted_ids)} products into the database.")

except Exception as e:
    print(f"An error occurred: {e}")