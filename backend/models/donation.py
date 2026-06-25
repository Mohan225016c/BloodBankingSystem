from database import db
from datetime import datetime

class Donation(db.Model):
    __tablename__ = 'donations'
    donation_id = db.Column(db.Integer, primary_key=True)
    donor_id = db.Column(db.Integer, db.ForeignKey('donors.donor_id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    units = db.Column(db.Integer, nullable=False, default=1)
    donation_date = db.Column(db.DateTime, default=datetime.utcnow)

    donor = db.relationship('Donor', backref=db.backref('donations', lazy=True))

    def to_dict(self):
        return {
            'donation_id': self.donation_id,
            'donor_id': self.donor_id,
            'donor_name': self.donor.user.name if self.donor and self.donor.user else None,
            'blood_group': self.blood_group,
            'units': self.units,
            'donation_date': self.donation_date.isoformat()
        }
