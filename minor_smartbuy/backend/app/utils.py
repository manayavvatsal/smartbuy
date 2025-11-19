from bson import json_util, ObjectId
import json

def parse_json(data):
    """
    This function parses a MongoDB document (which may contain ObjectId)
    into a JSON-compatible string.
    """
    return json.loads(json_util.dumps(data))

def is_valid_object_id(id_string):
    """
    Checks if a string is a valid MongoDB ObjectId.
    """
    if not id_string:
        return False
    try:
        ObjectId(id_string)
        return True
    except Exception:
        return False