from flask import Blueprint, render_template
from .models import Donor, BloodRequest
main_bp = Blueprint("main", __name__)

@main_bp.get("/")
def index():
    return render_template("index.html",
        donor_count=Donor.query.filter_by(verified=True, available=True).count(),
        request_count=BloodRequest.query.filter_by(status="Open").count())
