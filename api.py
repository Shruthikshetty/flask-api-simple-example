from flask import Flask

app = Flask(__name__)

# create a route
@app.route("/")
def home():
    return "Flask REST API"

# run the development server
if __name__ == '__main__':
    app.run(debug=True)