from database import db

class Donor(db.Model):
    __tablename__ = 'donors'
    donor_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    blood_group = db.Column(db.String(10), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    address = db.Column(db.Text, nullable=False)
    last_donation_date = db.Column(db.Date, nullable=True)

    user = db.relationship('User', backref=db.backref('donor_profile', uselist=False))

    def to_dict(self):
        return {
            'donor_id': self.donor_id,
            'user_id': self.user_id,
            'name': self.user.name if self.user else None,
            'email': self.user.email if self.user else None,
            'blood_group': self.blood_group,
            'age': self.age,
            'gender': self.gender,
            'phone': self.phone,
            'address': self.address,
            'last_donation_date': self.last_donation_date.isoformat() if self.last_donation_date else None
        }
