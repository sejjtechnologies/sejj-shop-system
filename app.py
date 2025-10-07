from flask import Flask, render_template
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
from extensions.db import db
from flask_bcrypt import Bcrypt
from routes.auth import auth_bp
from routes.admin import admin_bp  # ✅ Import admin blueprint
from models.user import User
from models.product import Product  # ✅ Import product model

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = SQLALCHEMY_DATABASE_URI
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = SQLALCHEMY_TRACK_MODIFICATIONS
app.config["SECRET_KEY"] = "sejjshop-secret"

db.init_app(app)
bcrypt = Bcrypt(app)

# Create tables
with app.app_context():
    db.create_all()

# Register blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp)  # ✅ Register admin blueprint

@app.route("/")
def home():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)