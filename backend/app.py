from flask import Flask
from flask_cors import CORS
from config import Config
from database import db, bcrypt, jwt

# Import blueprints
from routes.auth_routes import auth_bp
from routes.donor_routes import donor_bp
from routes.hospital_routes import hospital_bp
from routes.inventory_routes import inventory_bp
from routes.request_routes import request_bp
from routes.dashboard_routes import dashboard_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    CORS(app)

    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(donor_bp, url_prefix='/api/donors')
    app.register_blueprint(hospital_bp, url_prefix='/api/hospitals')
    app.register_blueprint(inventory_bp, url_prefix='/api/inventory')
    app.register_blueprint(request_bp, url_prefix='/api/requests')
    app.register_blueprint(dashboard_bp, url_prefix='/api/dashboard')

    with app.app_context():
        db.create_all()
        # Seed initial admin if doesn't exist
        from models.user import User
        if not User.query.filter_by(email='admin@bloodlink.com').first():
            hashed_pw = bcrypt.generate_password_hash('admin123').decode('utf-8')
            admin = User(name='Admin User', email='admin@bloodlink.com', password=hashed_pw, role='ADMIN')
            db.session.add(admin)
            db.session.commit()

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
