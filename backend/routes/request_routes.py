from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from database import db
from models.blood_request import BloodRequest
from models.hospital import Hospital
from middleware.auth import role_required

request_bp = Blueprint('request', __name__)

@request_bp.route('', methods=['GET'])
@jwt_required()
def get_requests():
    claims = get_jwt_identity()
    if claims['role'] == 'HOSPITAL':
        hospital = Hospital.query.filter_by(user_id=claims['id']).first()
        if hospital:
            requests = BloodRequest.query.filter_by(hospital_id=hospital.hospital_id).all()
        else:
            requests = []
    else:
        requests = BloodRequest.query.all()
    return jsonify([r.to_dict() for r in requests]), 200

@request_bp.route('', methods=['POST'])
@jwt_required()
@role_required(['HOSPITAL', 'ADMIN'])
def create_request():
    data = request.get_json()
    claims = get_jwt_identity()

    if claims['role'] == 'HOSPITAL':
        hospital = Hospital.query.filter_by(user_id=claims['id']).first()
        if not hospital:
             return jsonify({"msg": "Hospital profile not found"}), 404
        hospital_id = hospital.hospital_id
    else:
        hospital_id = data.get('hospital_id')

    new_request = BloodRequest(
        hospital_id=hospital_id,
        blood_group=data.get('blood_group'),
        units=data.get('units')
    )
    db.session.add(new_request)
    db.session.commit()
    return jsonify(new_request.to_dict()), 201

@request_bp.route('/<int:id>', methods=['PUT'])
@jwt_required()
@role_required(['ADMIN'])
def update_request(id):
    blood_request = BloodRequest.query.get_or_404(id)
    data = request.get_json()
    
    # Can approve or reject
    new_status = data.get('status')
    if new_status in ['Approved', 'Rejected', 'Completed']:
        blood_request.status = new_status
        # Note: If Approved, we could decrement inventory here or manually through inventory update
    
    db.session.commit()
    return jsonify(blood_request.to_dict()), 200

@request_bp.route('/<int:id>', methods=['DELETE'])
@jwt_required()
@role_required(['ADMIN'])
def delete_request(id):
    blood_request = BloodRequest.query.get_or_404(id)
    db.session.delete(blood_request)
    db.session.commit()
    return jsonify({"msg": "Request deleted successfully"}), 200
