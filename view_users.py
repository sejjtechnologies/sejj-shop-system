from extensions.db import db
from models.user import User
from flask import Flask

app = Flask(__name__)
app.config.from_pyfile("config.py")  # Make sure config.py contains your DB settings

db.init_app(app)

with app.app_context():
    users = User.query.all()
    if not users:
        print("⚠️ No users found in the database.")
    else:
        print(f"👥 Found {len(users)} registered users:\n")
        for user in users:
            print(f"- ID: {user.id}")
            print(f"  Name: {user.first_name} {user.last_name}")
            print(f"  Email: {user.email}")
            print(f"  Phone: {user.phone}")
            print(f"  Role: {user.role}")
            print("  ------------------------")