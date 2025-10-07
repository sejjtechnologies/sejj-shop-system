from extensions.db import db
from models.user import User
from flask_bcrypt import Bcrypt
from flask import Flask
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS

bcrypt = Bcrypt(app)
db.init_app(app)

# 🔐 Hardcoded admin credentials
admin_data = {
    "first_name": "Sejjusa",
    "last_name": "Admin",
    "email": "admin@gmail.com",
    "phone": "0700000000",
    "role": "admin",
    "password": bcrypt.generate_password_hash("admin123").decode("utf-8")
}

with app.app_context():
    existing_admin = User.query.filter_by(email=admin_data["email"]).first()
    if existing_admin:
        print("✅ Admin already exists.")
    else:
        new_admin = User(**admin_data)
        db.session.add(new_admin)
        db.session.commit()
        print("🎉 Admin seeded successfully.")