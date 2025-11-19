from datetime import datetime
from flask import current_app

class Product:
    def __init__(self, platform, product_id, title, category, price, image_url, product_link, description, reviews):
        self.platform = platform
        self.product_id = product_id
        self.title = title
        self.category = category
        self.price = price
        self.image_url = image_url
        self.product_link = product_link
        self.description = description
        self.reviews = reviews
        self.avg_rating = self.calc_avg()
        self.verified_review_score = 0
        self.image_match_score = 0
        self.last_updated = datetime.now()

    def calc_avg(self):
        return sum(r['rating'] for r in self.reviews)/len(self.reviews) if self.reviews else 0

    def save(self):
        db = current_app.db
        self.combined_score = (self.verified_review_score*0.7)+(self.image_match_score*0.3)
        existing = db.products.find_one({'platform': self.platform, 'product_id': self.product_id})
        if existing:
            db.products.update_one({'_id': existing['_id']}, {'$set': self.__dict__})
        else:
            db.products.insert_one(self.__dict__)
