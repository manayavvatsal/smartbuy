from flask import request, jsonify, current_app
from bson.objectid import ObjectId
from app.api import products_bp

@products_bp.route('/', methods=['GET'])
def get_products():
    db = current_app.db
    category = request.args.get('category', '')
    platform = request.args.get('platform', '')
    search = request.args.get('search_term', '')
    min_price = float(request.args.get('min_price', 0))
    max_price = float(request.args.get('max_price', 10000))
    min_rating = float(request.args.get('min_rating', 0))
    sort_by = request.args.get('sort_by', 'recommended')

    query = {'price': {'$gte': min_price, '$lte': max_price},
             'verified_review_score': {'$gte': min_rating}}
    if category: query['category'] = category
    if platform: query['platform'] = platform
    if search: query['$text'] = {'$search': search}

    sort_map = {
        'price_low_high': ('price', 1),
        'price_high_low': ('price', -1),
        'rating': ('verified_review_score', -1),
        'image_match': ('image_match_score', -1),
        'recommended': ('combined_score', -1)
    }
    sort_key, sort_order = sort_map.get(sort_by, ('combined_score', -1))

    products = list(db.products.find(query).sort(sort_key, sort_order))
    for p in products:
        p['_id'] = str(p['_id'])
    return jsonify(products), 200


@products_bp.route('/<product_id>', methods=['GET'])
def get_product(product_id):
    db = current_app.db
    product = db.products.find_one({'_id': ObjectId(product_id)})
    if not product:
        return jsonify({"error": "Product not found"}), 404
    product['_id'] = str(product['_id'])
    return jsonify(product), 200


@products_bp.route('/categories', methods=['GET'])
def get_categories():
    db = current_app.db
    return jsonify(db.products.distinct('category')), 200


@products_bp.route('/platforms', methods=['GET'])
def get_platforms():
    db = current_app.db
    return jsonify(db.products.distinct('platform')), 200
