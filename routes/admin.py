import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from werkzeug.utils import secure_filename
from extensions.db import db
from models.product import Product

admin_bp = Blueprint("admin", __name__)

@admin_bp.route("/add-product", methods=["GET", "POST"])
def add_product():
    if request.method == "POST":
        name = request.form.get("name", "").strip().capitalize()
        description = request.form.get("description", "").strip()
        price = request.form.get("price", "0").strip()
        stock = request.form.get("stock", "0").strip()
        image_file = request.files.get("image")

        image_filename = None
        if image_file and image_file.filename != "":
            try:
                # Ensure folder exists
                upload_folder = os.path.join(current_app.root_path, "static", "products")
                os.makedirs(upload_folder, exist_ok=True)

                # Save image
                image_filename = secure_filename(image_file.filename)
                image_path = os.path.join(upload_folder, image_filename)
                image_file.save(image_path)
            except Exception as e:
                flash("⚠️ Failed to save image.", "warning")
                print(f"[ERROR] Image upload failed: {e}")

        try:
            new_product = Product(
                name=name,
                description=description,
                price=float(price),
                stock=int(stock),
                image_url=f"products/{image_filename}" if image_filename else None
            )
            db.session.add(new_product)
            db.session.commit()
            flash("✅ Product added successfully!", "success")
            return redirect(url_for("admin.add_product"))
        except Exception as e:
            db.session.rollback()
            flash("❌ Failed to add product.", "danger")
            print(f"[ERROR] Product creation failed: {e}")

    return render_template("add_product.html")


@admin_bp.route("/view-products")
def view_products():
    try:
        products = Product.query.all()
        return render_template("view_products.html", products=products)
    except Exception as e:
        flash("❌ Failed to load products.", "danger")
        print(f"[ERROR] Product fetch failed: {e}")
        return render_template("view_products.html", products=[])