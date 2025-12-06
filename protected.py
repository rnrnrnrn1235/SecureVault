#Specifies the routes barred from Unauthorized access
#Zay /homepage /dashboard /welcome and all app content ya3ny

from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

protected = Blueprint('protected', __name__)

@protected.route('/dashboard', methods=['GET'])
@jwt_required()
def dashboard():
    #extracts the username from jwt
    user_identity = get_jwt_identity()
    return jsonify({"msg": f"Welcome user {user_identity}!"}), 200