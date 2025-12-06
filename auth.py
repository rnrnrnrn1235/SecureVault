from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from authmodels import db, User, bcrypt

#Unauthorized access layer

auth_Bp = Blueprint('auth', __name__)

#Registeration endpoint
@auth_Bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
#additional validation for missing requests

    if not data or 'username' not in data or 'password' not in data:
        return {"msg": "Missing username or password"}, 400


    if User.query.filter_by(username=data['username']).first():
        return jsonify({"msg":"User already exists"}), 400

    user = User(username=data['username'])
    user.set_password(data['password'])

    db.session.add(user)
    db.session.commit()

    return jsonify({"msg":"User Created!"}), 201

@auth_Bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
#additional validation for missing data in reqs
    if not data or 'username' not in data or 'password' not in data:
        return jsonify({"msg": "Missing username or password"}), 400

    user = User.query.filter_by(username=data['username']).first()

    if not user or not user.check_password(data['password']):
        return jsonify({"msg":'Invalid username or password'}), 401

    access_token = create_access_token(identity=str(user.id))
    return jsonify({"access_token": access_token}), 200