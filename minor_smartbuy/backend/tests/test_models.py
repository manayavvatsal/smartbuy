import unittest
from app.models.product import Product
from app import create_app

class TestProductModel(unittest.TestCase):
    def setUp(self):
        # Create an application context for the model to access configurations
        self.app = create_app()
        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        # Pop the context after the test is done
        self.app_context.pop()

    def test_product_creation(self):
        """Test if a Product object is created with the correct attributes."""
        product = Product(
            platform='Amazon',
            product_id='B08XYZ123',
            title='Test Book',
            category='Books',
            price=10.99,
            image_url='https://example.com/image.jpg',
            product_link='https://example.com/product',
            description='A test book',
            reviews=[{'rating': 5, 'text': 'Great book!'}]
        )

        self.assertEqual(product.platform, 'Amazon')
        self.assertEqual(product.product_id, 'B08XYZ123')
        self.assertEqual(product.title, 'Test Book')
        self.assertEqual(product.category, 'Books')
        self.assertEqual(product.price, 10.99)
        self.assertEqual(product.avg_rating, 5.0) # Single review rating

    def test_avg_rating_calculation(self):
        """Test the average rating calculation with multiple reviews."""
        product = Product(
            platform='Amazon',
            product_id='B08XYZ123',
            title='Test Book',
            category='Books',
            price=10.99,
            image_url='https://example.com/image.jpg',
            product_link='https://example.com/product',
            description='A test book',
            reviews=[
                {'rating': 5, 'text': 'Great book!'},
                {'rating': 4, 'text': 'Good book'},
                {'rating': 3, 'text': 'Average book'}
            ]
        )
        # (5 + 4 + 3) / 3 = 4.0
        self.assertEqual(product.avg_rating, 4.0)

    def test_avg_rating_with_no_reviews(self):
        """Test the average rating calculation when there are no reviews."""
        product = Product(
            platform='Flipkart',
            product_id='FKL456ABC',
            title='Test Game',
            category='Board Games',
            price=25.50,
            image_url='https://example.com/game.jpg',
            product_link='https://example.com/game',
            description='A test game',
            reviews=[] # No reviews
        )
        self.assertEqual(product.avg_rating, 0.0)

if __name__ == '__main__':
    unittest.main()