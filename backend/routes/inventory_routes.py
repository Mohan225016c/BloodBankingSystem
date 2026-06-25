from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from database import db
from models.blood_inventory import BloodInventory
from middleware.auth import role_required, admin_required

inventory_bp = Blueprint('inventory', __name__)

@inventory_bp.route('', methods=['GET'])
@jwt_required()
def get_inventory():
    inventory = BloodInventory.query.all()
    return jsonify([i.to_dict() for i in inventory]), 200

@inventory_bp.route('', methods=['POST'])
@jwt_required()
@admin_required()
def create_inventory():
    data = request.get_json()
    blood_group = data.get('blood_group')
    units = int(data.get('units', 0))

    inventory = BloodInventory.query.filter_by(blood_group=blood_group).first()
    if inventory:
        inventory.units += units
    else:
        inventory = BloodInventory(blood_group=blood_group, units=units)
        db.session.add(inventory)
    
    db.session.commit()
    return jsonify(inventory.to_dict()), 201

@inventory_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@admin_required()
def update_inventory(id):
    inventory = BloodInventory.query.get_or_404(id)
    data = request.get_json()
    inventory.units = int(data.get('units', inventory.units))
    db.session.commit()
    return jsonify(inventory.to_dict()), 200

@inventory_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@admin_required()
def delete_inventory(id):
    inventory = BloodInventory.query.get_or_404(id)
    db.session.delete(inventory)
    db.session.commit()
    return jsonify({"msg": "Inventory record deleted successfully"}), 200
