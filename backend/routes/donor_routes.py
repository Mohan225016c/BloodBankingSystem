from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.donor import Donor
from models.user import User
from middleware.auth import role_required, admin_required

donor_bp = Blueprint('donor', __name__)

@donor_bp.route('', methods=['GET'])
@jwt_required()
def get_donors():
    donors = Donor.query.all()
    return jsonify([d.to_dict() for d in donors]), 200

@donor_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def get_donor(id):
    donor = Donor.query.get_or_404(id)
    return jsonify(donor.to_dict()), 200

@donor_bp.route('', methods=['POST'])
@jwt_required()
def create_donor():
    data = request.get_json()
    claims = get_jwt_identity()
    user_id = data.get('user_id', claims['id']) # defaulting to the logged in user if not admin provided
    
    # Check if donor profile already exists
    if Donor.query.filter_by(user_id=user_id).first():
        return jsonify({"msg": "Donor profile already exists for this user"}), 409

    new_donor = Donor(
        user_id=user_id,
        blood_group=data.get('blood_group'),
        age=data.get('age'),
        gender=data.get('gender'),
        phone=data.get('phone'),
        address=data.get('address')
    )
    db.session.add(new_donor)
    db.session.commit()
    return jsonify(new_donor.to_dict()), 201

@donor_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_donor(id):
    donor = Donor.query.get_or_404(id)
    data = request.get_json()
    
    # Check authorization (only admin or the donor themselves can update)
    claims = get_jwt_identity()
    if claims['role'] != 'ADMIN' and donor.user_id != claims['id']:
        return jsonify({"msg": "Unauthorized"}), 403

    donor.blood_group = data.get('blood_group', donor.blood_group)
    donor.age = data.get('age', donor.age)
    donor.gender = data.get('gender', donor.gender)
    donor.phone = data.get('phone', donor.phone)
    donor.address = data.get('address', donor.address)
    db.session.commit()
    return jsonify(donor.to_dict()), 200

@donor_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@admin_required()
def delete_donor(id):
    donor = Donor.query.get_or_404(id)
    db.session.delete(donor)
    db.session.commit()
    return jsonify({"msg": "Donor deleted successfully"}), 200
