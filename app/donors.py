from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from .extensions import db
from .models import Donor
from datetime import date
donors_bp = Blueprint("donors", __name__)
GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

@donors_bp.route("/register", methods=["GET", "POST"])
@login_required
def register_donor():
    if request.method == "POST":
        try:
            age = int(request.form["age"])
            if age < 18 or age > 65: raise ValueError
            donor = Donor.query.filter_by(user_id=current_user.id).first()
            if donor is None: donor = Donor(user_id=current_user.id)
            donor.blood_group = request.form["blood_group"]
            donor.phone = request.form["phone"].strip()
            donor.city = request.form["city"].strip()
            donor.age = age
            donor.consent_to_contact = request.form.get("consent") == "yes"
            donor.available = True
            db.session.add(donor); db.session.commit()
            flash("Donor profile saved. Admin verification may be required.", "success")
            return redirect(url_for("donors.search"))
        except (ValueError, KeyError):
            flash("Please enter valid donor details. Donor age must be 18–65.", "danger")
    return render_template("donor_form.html", groups=GROUPS)

@donors_bp.get("/search")
def search():
    group = request.args.get("blood_group", "")
    city = request.args.get("city", "").strip()
    query = Donor.query.join(Donor.user).filter(
        Donor.available.is_(True), Donor.verified.is_(True),
        Donor.consent_to_contact.is_(True))
    if group in GROUPS: query = query.filter(Donor.blood_group == group)
    if city: query = query.filter(Donor.city.ilike(f"%{city}%"))
    donors = query.order_by(Donor.city, Donor.blood_group).all()
    return render_template("donor_search.html", donors=donors, groups=GROUPS, selected=group, city=city)
