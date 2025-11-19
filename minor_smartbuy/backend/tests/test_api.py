import unittest
import json
from app import create_app

class TestAPI(unittest.TestCase):
    def setUp(self):
        # Create a test application
        self.app = create_app()
        self.app.config['TESTING'] = True
        # Create a test client to simulate requests
        self.client = self.app.test_client()

    def test_login(self):
        """Test the login endpoint with correct credentials."""
        response = self.client.post('/api/auth/login',
                                   data=json.dumps({'username': 'admin', 'password': 'admin123'}),
                                   content_type='application/json')
        # Check that the status code is 200 OK
        self.assertEqual(response.status_code, 200)
        # Check that the response contains an access_token
        data = json.loads(response.data)
        self.assertIn('access_token', data)

    def test_login_invalid_credentials(self):
        """Test the login endpoint with incorrect credentials."""
        response = self.client.post('/api/auth/login',
                                   data=json.dumps({'username': 'admin', 'password': 'wrongpassword'}),
                                   content_type='application/json')
        # Check that the status code is 401 Unauthorized
        self.assertEqual(response.status_code, 401)

    def test_get_products(self):
        """Test the get products endpoint."""
        response = self.client.get('/api/products/')
        # Check that the status code is 200 OK
        self.assertEqual(response.status_code, 200)
        # Check that the response is a list (even if empty)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)

    def test_get_categories(self):
        """Test the get categories endpoint."""
        response = self.client.get('/api/products/categories')
        # Check that the status code is 200 OK
        self.assertEqual(response.status_code, 200)
        # Check that the response is a list (even if empty)
        data = json.loads(response.data)
        self.assertIsInstance(data, list)

if __name__ == '__main__':
    unittest.main()