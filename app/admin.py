from functools import wraps
from flask import Blueprint, render_template, abort, redirect, url_for, flash
from flask_login import login_required, current_user
from .extensions import db
from .models import Donor, BloodRequest
admin_bp = Blueprint("admin", __name__)

def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapped(*args, **kwargs):
        if current_user.role != "admin": abort(403)
        return fn(*args, **kwargs)
    return wrapped

@admin_bp.get("/")
@admin_required
def dashboard():
    return render_template("admin.html", donors=Donor.query.order_by(Donor.id.desc()).all(),
        requests=BloodRequest.query.order_by(BloodRequest.created_at.desc()).all())

@admin_bp.get("/verify-donor/<int:donor_id>")
@admin_required
def verify_donor(donor_id):
    donor = db.get_or_404(Donor, donor_id)
    donor.verified = not donor.verified
    db.session.commit()
    flash("Donor verification status updated.", "success")
    return redirect(url_for("admin.dashboard"))

@admin_bp.get("/close-request/<int:request_id>")
@admin_required
def close_request(request_id):
    item = db.get_or_404(BloodRequest, request_id)
    item.status = "Closed"
    db.session.commit()
    flash("Request closed.", "success")
    return redirect(url_for("admin.dashboard"))
