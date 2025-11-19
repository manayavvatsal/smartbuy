from flask import request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app.api import auth_bp
import datetime
from werkzeug.security import check_password_hash, generate_password_hash
users = {
    "admin": generate_password_hash("admin123", method='pbkdf2:sha256'),
    "user": generate_password_hash("user123", method='pbkdf2:sha256')
}


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users and check_password_hash(users[username], password):
        token = create_access_token(identity=username, expires_delta=datetime.timedelta(days=1))
        return jsonify(access_token=token), 200

    return jsonify({"msg": "Bad username or password"}), 401


@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users:
        return jsonify({"msg": "Username already exists"}), 400

    users[username] = generate_password_hash(password)
    token = create_access_token(identity=username, expires_delta=datetime.timedelta(days=1))
    return jsonify(access_token=token), 201


@auth_bp.route('/protected', methods=['GET'])
@jwt_required()
def protected():
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user), 200
