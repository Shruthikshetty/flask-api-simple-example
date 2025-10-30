# app/resources/user.py

from flask import abort
from flask_restful import Resource, reqparse, fields, marshal_with
from ..models import UserModel
from .. import db

# Define the fields for user serialization
userFields = {
    "id": fields.Integer,
    "username": fields.String,
    "email": fields.String,
}

# Parser for POST/PATCH requests
user_args = reqparse.RequestParser()
user_args.add_argument("username", type=str, required=True, help="username is required")
user_args.add_argument("email", type=str, required=True, help="email is required")

class Users(Resource):
    @marshal_with(userFields)
    def get(self):
        return UserModel.query.all()

    @marshal_with(userFields)
    def post(self):
        args = user_args.parse_args()
        username = args["username"]
        email = args["email"]

        if UserModel.query.filter((UserModel.username == username) | (UserModel.email == email)).first():
            abort(409, description="A user with that username or email already exists.")

        user = UserModel(username=username, email=email)
        db.session.add(user)
        db.session.commit()

        return user, 201

class User(Resource):
    @marshal_with(userFields)
    def get(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, description="User not found")
        return user

    @marshal_with(userFields)
    def patch(self, id):
        args = user_args.parse_args()
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, description="User not found")

        # Check for uniqueness on update
        if UserModel.query.filter(UserModel.username == args['username'], UserModel.id != id).first():
            abort(409, description="That username is already taken.")
        if UserModel.query.filter(UserModel.email == args['email'], UserModel.id != id).first():
            abort(409, description="That email is already in use.")

        user.username = args["username"]
        user.email = args["email"]
        db.session.commit()
        return user

    def delete(self, id):
        user = UserModel.query.filter_by(id=id).first()
        if not user:
            abort(404, message="User not found")
        
        db.session.delete(user)
        db.session.commit()
        return {"message": "User deleted successfully"}, 200
