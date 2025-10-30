from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# create a database  (local SQLite database)
# database.db is the name of the database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = SQLAlchemy(app)

# create a model
class UserModel(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"User :{self.username} , Email :{self.email}"

# create a route
@app.route("/")
def home():
    return "Flask REST API"

# run the development server
if __name__ == '__main__':
    app.run(debug=True) # will restart when there is changes 