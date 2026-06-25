from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from models.user import User
from models.donor import Donor
from models.hospital import Hospital
from models.blood_inventory import BloodInventory
from models.blood_request import BloodRequest

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/stats', methods=['GET'])
@jwt_required()
def get_dashboard_stats():
    total_donors = Donor.query.count()
    total_hospitals = Hospital.query.count()
    
    inventory = BloodInventory.query.all()
    total_blood_units = sum([item.units for item in inventory])
    
    pending_requests = BloodRequest.query.filter_by(status='Pending').count()
    approved_requests = BloodRequest.query.filter_by(status='Approved').count()

    return jsonify({
        "totalDonors": total_donors,
        "totalHospitals": total_hospitals,
        "totalBloodUnits": total_blood_units,
        "pendingRequests": pending_requests,
        "approvedRequests": approved_requests
    }), 200
