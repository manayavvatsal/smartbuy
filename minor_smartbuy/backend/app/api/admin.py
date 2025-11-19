from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.api import admin_bp
from app.scraper.scheduler import run_scrapers

@admin_bp.route('/scrape', methods=['POST'])
@jwt_required()
def trigger_scrape():
    if get_jwt_identity() != 'admin':
        return jsonify({"error": "Admin access required"}), 403
    try:
        result = run_scrapers()
        return jsonify({"message": "Scraping completed", "result": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@admin_bp.route('/schedule', methods=['POST'])
@jwt_required()
def set_schedule():
    if get_jwt_identity() != 'admin':
        return jsonify({"error": "Admin access required"}), 403
    schedule = request.json.get('schedule', '')
    return jsonify({"message": f"Schedule set to {schedule}"}), 200
