from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__)
client = MongoClient("mongodb://localhost:27017/")  # Change to Atlas URI if using MongoDB Atlas
db = client["user_database"]  # Database Name
users_collection = db["users"]  # Collection Name

@app.route('/')
def login():
    return render_template('reg.html')

@app.route('/login')
def home():
    return render_template('login.html')

@app.route('/home')
def register():
    return render_template('home.html')

@app.route('/authenticate', methods=['POST'])
def authenticate():
    username = request.form.get('username')
    password = request.form.get('password')
    user = users_collection.find_one({"username": username, "password": password})

    if user:
        return redirect(url_for('home'))
    else:
        return "Invalid Credentials! Please <a href='/'>try again</a>."

@app.route('/register_user', methods=['POST'])
def register_user():
    username = request.form.get('username')
    password = request.form.get('password')
    if users_collection.find_one({"username": username}):
        return "Username already exists! <a href='/register'>Try again</a>."
    users_collection.insert_one({"username": username, "password": password})

    return "Registration successful! <a href='/'>Login here</a>."

if __name__ == '__main__':
    app.run(debug=True)
