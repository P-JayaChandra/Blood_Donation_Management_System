from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from .extensions import db

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="user")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Donor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False, unique=True)
    blood_group = db.Column(db.String(3), nullable=False, index=True)
    phone = db.Column(db.String(20), nullable=False)
    city = db.Column(db.String(100), nullable=False, index=True)
    age = db.Column(db.Integer, nullable=False)
    last_donation_date = db.Column(db.Date)
    available = db.Column(db.Boolean, default=True, nullable=False)
    verified = db.Column(db.Boolean, default=False, nullable=False)
    consent_to_contact = db.Column(db.Boolean, default=False, nullable=False)
    user = db.relationship("User", backref=db.backref("donor_profile", uselist=False))

class BloodRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    requester_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    patient_name = db.Column(db.String(100), nullable=False)
    blood_group = db.Column(db.String(3), nullable=False, index=True)
    units = db.Column(db.Integer, nullable=False, default=1)
    hospital = db.Column(db.String(150), nullable=False)
    city = db.Column(db.String(100), nullable=False, index=True)
    contact_phone = db.Column(db.String(20), nullable=False)
    urgency = db.Column(db.String(20), default="Normal")
    status = db.Column(db.String(20), default="Open", index=True)
    details = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    requester = db.relationship("User", backref="blood_requests")

class Donation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey("donor.id"), nullable=False)
    request_id = db.Column(db.Integer, db.ForeignKey("blood_request.id"))
    donation_date = db.Column(db.Date, nullable=False)
    units = db.Column(db.Integer, default=1)
    notes = db.Column(db.String(255))
    donor = db.relationship("Donor", backref="donations")
