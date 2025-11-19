from app.scraper.amazon_spider import scrape_amazon
from app.scraper.flipkart_spider import scrape_flipkart
from app.ml_models.image_similarity import calculate_image_match_score
from app.ml_models.sentiment_analysis import calculate_sentiment_score
from flask import current_app
import logging

logger = logging.getLogger(__name__)

def run_scrapers():
    try:
        db = current_app.db

        amazon_data = scrape_amazon("books")
        flipkart_data = scrape_flipkart("books")

        all_products = amazon_data + flipkart_data

        for product in all_products:
            product["image_match_score"] = calculate_image_match_score("")
            product["verified_review_score"] = calculate_sentiment_score([])
            product["combined_score"] = (product["verified_review_score"] * 0.7) + (
                product["image_match_score"] * 0.3
            )
            db.products.insert_one(product)

        logger.info("Scraping completed successfully.")
        return {"status": "success", "count": len(all_products)}

    except Exception as e:
        logger.error(f"Scraping failed: {e}")
        return {"status": "error", "message": str(e)}
