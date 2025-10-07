from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from extensions.db import db
from models.user import User
from flask_bcrypt import Bcrypt

bcrypt = Bcrypt()
auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        first_name = request.form.get("first_name", "").strip().capitalize()
        last_name = request.form.get("last_name", "").strip().capitalize()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()
        password = request.form.get("password")

        hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

        new_user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            role="customer",  # Default role assignment
            password=hashed_pw
        )

        try:
            db.session.add(new_user)
            db.session.commit()
            flash("✅ Registration successful!", "success")
            return redirect(url_for("auth.login"))
        except Exception as e:
            db.session.rollback()
            flash("❌ Registration failed. Email or phone may already exist.", "danger")

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password")

        user = User.query.filter_by(email=email).first()

        if user:
            if bcrypt.check_password_hash(user.password, password):
                session["user_id"] = user.id
                flash(f"✅ Welcome back, {user.first_name}!", "success")

                print(f"[DEBUG] Logged in user role: {user.role}")  # ✅ Role check

                if user.role == "admin":
                    return redirect(url_for("auth.admin_dashboard"))
                elif user.role == "customer":
                    return redirect(url_for("auth.customer_dashboard"))
                else:
                    flash("❌ Unknown role. Contact support.", "danger")
                    return redirect(url_for("auth.login"))
            else:
                flash("❌ Incorrect password.", "danger")
        else:
            flash("❌ No account found with that email.", "danger")

    return render_template("login.html")


@auth_bp.route("/dashboard")
def customer_dashboard():
    user_id = session.get("user_id")
    if not user_id:
        flash("⚠️ Please log in to access your dashboard.", "warning")
        return redirect(url_for("auth.login"))

    user = User.query.get(user_id)
    if not user or user.role != "customer":
        flash("❌ Unauthorized access.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("dashboard.html", user=user)


@auth_bp.route("/admin/dashboard")
def admin_dashboard():
    user_id = session.get("user_id")
    if not user_id:
        flash("⚠️ Please log in to access your dashboard.", "warning")
        return redirect(url_for("auth.login"))

    user = User.query.get(user_id)
    if not user or user.role != "admin":
        flash("❌ Unauthorized access.", "danger")
        return redirect(url_for("auth.login"))

    return render_template("admin_dashboard.html", admin=user)


@auth_bp.route("/logout")
def logout():
    session.clear()
    flash("👋 You’ve been logged out successfully.", "info")
    return redirect(url_for("auth.login"))