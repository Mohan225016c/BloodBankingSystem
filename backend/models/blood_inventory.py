from database import db

class BloodInventory(db.Model):
    __tablename__ = 'blood_inventory'
    inventory_id = db.Column(db.Integer, primary_key=True)
    blood_group = db.Column(db.String(10), unique=True, nullable=False)
    units = db.Column(db.Integer, default=0, nullable=False)

    def to_dict(self):
        return {
            'inventory_id': self.inventory_id,
            'blood_group': self.blood_group,
            'units': self.units
        }
