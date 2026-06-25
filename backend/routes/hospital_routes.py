from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.hospital import Hospital
from middleware.auth import role_required, admin_required

hospital_bp = Blueprint('hospital', __name__)

@hospital_bp.route('', methods=['GET'])
@jwt_required()
def get_hospitals():
    hospitals = Hospital.query.all()
    return jsonify([h.to_dict() for h in hospitals]), 200

@hospital_bp.route('/<int:id>', methods=['GET'])
@jwt_required()
def get_hospital(id):
    hospital = Hospital.query.get_or_404(id)
    return jsonify(hospital.to_dict()), 200

@hospital_bp.route('', methods=['POST'])
@jwt_required()
def create_hospital():
    data = request.get_json()
    claims = get_jwt_identity()
    user_id = data.get('user_id', claims['id'])

    if Hospital.query.filter_by(user_id=user_id).first():
        return jsonify({"msg": "Hospital profile already exists for this user"}), 409

    new_hospital = Hospital(
        user_id=user_id,
        hospital_name=data.get('hospital_name'),
        address=data.get('address'),
        contact_no=data.get('contact_no')
    )
    db.session.add(new_hospital)
    db.session.commit()
    return jsonify(new_hospital.to_dict()), 201

@hospital_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
def update_hospital(id):
    hospital = Hospital.query.get_or_404(id)
    data = request.get_json()

    claims = get_jwt_identity()
    if claims['role'] != 'ADMIN' and hospital.user_id != claims['id']:
        return jsonify({"msg": "Unauthorized"}), 403

    hospital.hospital_name = data.get('hospital_name', hospital.hospital_name)
    hospital.address = data.get('address', hospital.address)
    hospital.contact_no = data.get('contact_no', hospital.contact_no)
    db.session.commit()
    return jsonify(hospital.to_dict()), 200

@hospital_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@admin_required()
def delete_hospital(id):
    hospital = Hospital.query.get_or_404(id)
    db.session.delete(hospital)
    db.session.commit()
    return jsonify({"msg": "Hospital deleted successfully"}), 200
