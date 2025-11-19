from flask import Blueprint

auth_bp = Blueprint('auth', __name__)
products_bp = Blueprint('products', __name__)
admin_bp = Blueprint('admin', __name__)

from . import auth, products, admin
