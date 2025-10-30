from flask import Flask , abort
from flask_sqlalchemy import SQLAlchemy
from flask_restful import Api , Resource , reqparse , fields , marshal_with  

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

# define the fields foe user
userFields = {
    "id" : fields.Integer,
    "username" : fields.String,
    "email" : fields.String,
}

# creating a resource 
class Users(Resource):
    @marshal_with(userFields)
    def get(self):
        users = UserModel.query.all()
        return users
    
    @marshal_with(userFields)
    def post(self):
        args = user_args.parse_args() # get the arguments and parse them
        username = args["username"]
        email = args["email"]

        # Check if username or email already exists
        if UserModel.query.filter((UserModel.username == username) | (UserModel.email == email)).first():
            abort(400 , "User already exists")
    
        user = UserModel(username = username, email = email ) # create a new user

        # add the user to the database
        db.session.add(user)
        db.session.commit()

        # return the users
        users = UserModel.query.all()
        
        return users  ,  201

class User(Resource):
    @marshal_with(userFields)
    def get(self, id):
        user = UserModel.query.filter_by(id = id).first()
        if not user:
            abort(404 , "User not found")
        return user
    
    @marshal_with(userFields)
    def patch(self , id):
        args = user_args.parse_args()

        # get the user from the database
        user = UserModel.query.filter_by(id = id).first()
        # check if the user exists
        if not user:
            abort(404 , "User not found")
        
        # update the user
        user.username = args["username"]
        user.email = args["email"]

        # commit the changes to the database
        db.session.commit()

        # return the user
        return user
    
    
    @marshal_with(userFields)
    def delete(self , id):
        # get the user from the database
        user = UserModel.query.filter_by(id = id).first()
        # check if the user exists
        if not user:
            abort(404 , "User not found")
        
        # delete the user
        db.session.delete(user)
        db.session.commit()

        users = UserModel.query.all()

        # return the user
        return users


# adding a resource to api       
api.add_resource(Users, "/users")
api.add_resource(User, "/users/<int:id>")


# create a route
@app.route("/")
def home():
    return "Flask REST API"

# run the development server
if __name__ == '__main__':
    app.run(debug=True) # will restart when there is changes 