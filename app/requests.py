from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from .extensions import db
from .models import BloodRequest
requests_bp = Blueprint("requests", __name__)
GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]

@requests_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_request():
    if request.method == "POST":
        try:
            units = int(request.form["units"])
            if units < 1 or units > 10: raise ValueError
            item = BloodRequest(requester_id=current_user.id,
                patient_name=request.form["patient_name"].strip(),
                blood_group=request.form["blood_group"], units=units,
                hospital=request.form["hospital"].strip(), city=request.form["city"].strip(),
                contact_phone=request.form["contact_phone"].strip(),
                urgency=request.form.get("urgency", "Normal"),
                details=request.form.get("details", "").strip())
            db.session.add(item); db.session.commit()
            flash("Blood request submitted.", "success")
            return redirect(url_for("requests.list_requests"))
        except (ValueError, KeyError):
            flash("Please enter valid request details.", "danger")
    return render_template("request_form.html", groups=GROUPS)

@requests_bp.get("/")
def list_requests():
    items = BloodRequest.query.filter_by(status="Open").order_by(BloodRequest.created_at.desc()).all()
    return render_template("requests.html", requests=items)
