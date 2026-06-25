from database import db
from datetime import datetime

class BloodRequest(db.Model):
    __tablename__ = 'blood_requests'
    request_id = db.Column(db.Integer, primary_key=True)
    hospital_id = db.Column(db.Integer, db.ForeignKey('hospitals.hospital_id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    units = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='Pending') # Pending, Approved, Rejected, Completed
    request_date = db.Column(db.DateTime, default=datetime.utcnow)

    hospital = db.relationship('Hospital', backref=db.backref('requests', lazy=True))

    def to_dict(self):
        return {
            'request_id': self.request_id,
            'hospital_id': self.hospital_id,
            'hospital_name': self.hospital.hospital_name if self.hospital else None,
            'blood_group': self.blood_group,
            'units': self.units,
            'status': self.status,
            'request_date': self.request_date.isoformat()
        }
