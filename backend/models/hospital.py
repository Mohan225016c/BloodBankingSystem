from database import db

class Hospital(db.Model):
    __tablename__ = 'hospitals'
    hospital_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    hospital_name = db.Column(db.String(150), nullable=False)
    address = db.Column(db.Text, nullable=False)
    contact_no = db.Column(db.String(20), nullable=False)

    user = db.relationship('User', backref=db.backref('hospital_profile', uselist=False))

    def to_dict(self):
        return {
            'hospital_id': self.hospital_id,
            'user_id': self.user_id,
            'hospital_name': self.hospital_name,
            'email': self.user.email if self.user else None,
            'address': self.address,
            'contact_no': self.contact_no
        }
