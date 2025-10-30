from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api , Resource , reqparse , fields

app = Flask(__name__)

# create a database  (local SQLite database)
# database.db is the name of the database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)

# create a restful api (wraps your Flask app to add RESTful capabilities)
api = Api(app)

# create a model
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"User :{self.username} , Email :{self.email}"

# This is a parser for incoming POST/PUT requests.
user_args = reqparse.RequestParser()
user_args.add_argument("username", type=str, required=True, help="username is required")
user_args.add_argument("email", type=str, required=True, help="email is required")


# creating a resource 
class Users(Resource):
    def get(self):
        users = UserModel.query.all()
        return users

# adding a resource to api       
api.add_resource(Users, "/users")


# create a route
@app.route("/")
def home():
    return "Flask REST API"

# run the development server
if __name__ == '__main__':
    app.run(debug=True) # will restart when there is changes 