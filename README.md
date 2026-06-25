# BloodLink - Blood Bank Management System

BloodLink is a complete, production-ready Blood Bank Management System built with a Flask backend and a React (Vite) frontend.

## Tech Stack
- **Frontend**: ReactJS, Vite, React Router DOM, Axios, Chart.js, Lucide Icons
- **Backend**: Python, Flask, Flask-RESTful, Flask-SQLAlchemy, Flask-JWT-Extended, Flask-Bcrypt, Flask-Cors
- **Database**: SQLite (Local)

## Features
- **Authentication**: JWT-based secure login and registration with bcrypt password hashing.
- **Role-Based Access Control**: ADMIN, DONOR, HOSPITAL roles.
- **Dashboard**: High-level overview of donors, hospitals, blood units, and request stats with Chart.js visualizations.
- **Donor Management**: Add, view, edit, and delete donors.
- **Hospital Management**: Manage registered hospitals and their contact details.
- **Blood Inventory**: Track available blood units.
- **Request Management**: Hospitals can request blood; Admins can approve or reject.

## Folder Structure
```
d:\bloodbankingsystem
├── backend/
│   ├── app.py             # Entry point
│   ├── config.py          # Configuration
│   ├── database.py        # Database and extensions setup
│   ├── models/            # SQLAlchemy Models
│   ├── routes/            # API Endpoints
│   ├── middleware/        # JWT & Auth Decorators
│   └── requirements.txt
└── frontend/
    ├── src/
    │   ├── components/    # Reusable UI components
    │   ├── pages/         # Page views
    │   ├── services/      # Axios & Auth services
    │   ├── routes/        # App routing
    │   ├── index.css      # Global styles
    │   ├── App.jsx
    │   └── main.jsx
    ├── package.json
    └── vite.config.js
```

## Setup Instructions

### 1. Backend Setup
1. Open a terminal and navigate to `backend/`:
   ```bash
   cd backend
   ```
2. (Optional) Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the application (this will auto-create the `bloodlink.db` and the default Admin user):
   ```bash
   python app.py
   ```
   *Default Admin credentials:*
   Email: `admin@bloodlink.com`
   Password: `admin123`

### 2. Frontend Setup
1. Open a new terminal and navigate to `frontend/`:
   ```bash
   cd frontend
   ```
2. Start the Vite dev server:
   ```bash
   npm run dev
   ```
3. Open your browser to the URL provided (usually `http://localhost:5173`).

Enjoy managing your blood bank with BloodLink!
