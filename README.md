# Nacsanjeevan Website

A complete full-stack web application for managing schools, students, vocational training centers, and related data.

## Features

- **Authentication**: Simple login system with session management
- **Dashboard**: Comprehensive overview with KPIs, charts, and recent data
- **Data Management**: Views for Schools, Students, VT Reporting, and VC/VT Overview
- **Real-time Updates**: Auto-refreshing charts and tables (every 30-45 seconds)
- **Interactive Charts**: Multiple chart types (bar, line, pie, doughnut) using Chart.js
- **Database**: SQLite with 13 tables and 500+ seeded records per table

## Project Structure

```
.
├── app.py                 # Main Flask application
├── setup_database.py      # Standalone database setup script
├── database_schema.sql    # SQL schema file (reference)
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── data/                 # SQLite database directory
│   └── nacsanjeevan.db   # Database file (auto-created)
├── templates/            # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── schools.html
│   ├── students.html
│   ├── vt_reporting.html
│   └── vc_vt_overview.html
└── static/               # Static files
    ├── css/
    │   └── style.css
    └── js/
        ├── main.js
        ├── dashboard.js
        ├── schools.js
        ├── students.js
        ├── vt_reporting.js
        └── vc_vt_overview.js
```

## Installation & Setup

### Option 1: Automatic Setup (Recommended)

### 1. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
python app.py
```

The application will:
- Create the database automatically
- Seed all tables with 500+ records each
- Start the Flask server on `http://localhost:5000`

### Option 2: Manual Database Setup

If you want to set up the database separately:

```bash
python setup_database.py
```

This script will:
- Create all database tables
- Seed data (500+ records per table)
- Create default admin user
- Verify the database setup

Then run the Flask app:
```bash
python app.py
```

### 4. Access the Application

Open your browser and navigate to: `http://localhost:5000`

## Default Login Credentials

- **Username:** `admin`
- **Password:** `admin123`

## Database Tables

The application includes the following tables:

1. `users` - User authentication
2. `frequency` - Event frequency tracking
3. `location` - Location data
4. `management_details` - School management information
5. `menu` - Meal menu items
6. `practical_details` - Practical session details
7. `school_program_mapping` - School-program relationships
8. `schools` - School information
9. `student_registration` - Student registration data
10. `tools_and_equipments` - Equipment inventory
11. `vc_details` - Vocational Center details
12. `vt_details` - Vocational Training details
13. `vt_reporting` - VT reporting data
14. `vt_student_exit_survey` - Student exit survey data

## Pages & Routes

- `/login` - Login page
- `/dashboard` or `/` - Main dashboard (requires login)
- `/schools` - Schools data view with charts and tables
- `/students` - Student registration view
- `/vt-reporting` - VT reporting view
- `/vc-vt-overview` - VC/VT centers overview

## API Endpoints

All API endpoints require authentication:

- `GET /api/dashboard/summary` - Dashboard summary KPIs
- `GET /api/schools/by_state` - Schools grouped by state
- `GET /api/schools/list?page=1` - Paginated schools list
- `GET /api/students/by_day` - Student registrations by day
- `GET /api/students/list?page=1` - Paginated students list
- `GET /api/vt-reporting/status` - VT reporting status distribution
- `GET /api/vt-reporting/list?page=1` - Paginated VT reports list
- `GET /api/vc-vt/enrollment` - VC/VT enrollment comparison
- `GET /api/vc-vt/capacity` - VC/VT capacity data

## Features Details

### Auto-Refresh
- Dashboard refreshes every 30 seconds
- Data pages refresh every 45 seconds
- Visual indicator shows when data is refreshed

### Charts
- **Bar Charts**: Schools by state, capacity comparison
- **Line Charts**: Student registrations over time
- **Pie Charts**: VT reporting status distribution
- **Doughnut Charts**: VC vs VT enrollment

### Responsive Design
- Bootstrap 5 for modern, responsive UI
- Mobile-friendly navigation
- Responsive tables and charts

## Technology Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Database**: SQLite
- **Charts**: Chart.js
- **UI Framework**: Bootstrap 5
- **Authentication**: Session-based with password hashing

## Notes

- The database is automatically created on first run
- All tables are seeded with 500+ fake records
- Data spans the last 90 days for realistic time-based visualizations
- Passwords are hashed using Werkzeug's security utilities
- Session-based authentication (no JWT tokens)

## Troubleshooting

**Port already in use:**
- Change the port in `app.py`: `app.run(debug=True, port=5001)`

**Database errors:**
- Delete `data/nacsanjeevan.db` and restart the application

**Import errors:**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

## License

This project is created for educational/demonstration purposes.
