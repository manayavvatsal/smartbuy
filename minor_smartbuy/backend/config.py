import os
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'smartbuy-secret-key')
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/smartbuy')
    JWT_SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'smartbuy-jwt-secret-key')
    UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'static/uploads')
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024
