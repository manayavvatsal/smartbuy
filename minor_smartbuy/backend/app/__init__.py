from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from pymongo import MongoClient
import os

def create_app():
    app = Flask(__name__)

    # Config
    app.config["JWT_SECRET_KEY"] = os.environ.get("JWT_SECRET_KEY", "smartbuy-secret-key")
    # Change this line:
    app.config["MONGO_URI"] = os.environ.get('MONGO_URI', 'mongodb://localhost:27017/smartbuy')
    # Init extensions
    CORS(app)
    jwt = JWTManager(app)

    # Mongo
    client = MongoClient(app.config["MONGO_URI"])
    app.db = client.smartbuy

    # Blueprints
    from app.api import auth_bp, products_bp, admin_bp
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(products_bp, url_prefix="/api/products")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")

    return app
