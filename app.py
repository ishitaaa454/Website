"""
Nacsanjeevan Website - Main Flask Application

To run:
1. Create virtual environment: python -m venv venv
2. Activate virtual environment:
   - Windows: venv\Scripts\activate
   - Linux/Mac: source venv/bin/activate
3. Install dependencies: pip install -r requirements.txt
4. Run: python app.py
5. Open browser: http://localhost:5000

Default login:
- Username: admin
- Password: admin123
"""

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import sqlite3
import os
import random
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'
app.config['DATABASE'] = 'data/nacsanjeevan.db'

# Ensure data directory exists
os.makedirs('data', exist_ok=True)

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(app.config['DATABASE'])
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize database with all tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Users table for authentication
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Frequency table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS frequency (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_name TEXT NOT NULL,
            frequency_type TEXT NOT NULL,
            count INTEGER DEFAULT 0,
            last_occurrence TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Location table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS location (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            state TEXT,
            district TEXT,
            pincode TEXT,
            latitude REAL,
            longitude REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Management Details table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS management_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            school_id INTEGER,
            manager_name TEXT,
            contact_number TEXT,
            email TEXT,
            designation TEXT,
            experience_years INTEGER,
            joined_date TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Menu table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            meal_type TEXT NOT NULL,
            item_name TEXT NOT NULL,
            calories INTEGER,
            protein_grams REAL,
            cost_per_serving REAL,
            available_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Practical Details table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS practical_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            session_name TEXT NOT NULL,
            duration_minutes INTEGER,
            participants_count INTEGER,
            location TEXT,
            instructor_name TEXT,
            session_date TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # School Program Mapping table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS school_program_mapping (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            school_id INTEGER,
            program_name TEXT NOT NULL,
            start_date DATE,
            end_date DATE,
            status TEXT,
            enrollment_count INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Schools table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schools (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            code TEXT UNIQUE,
            address TEXT,
            state TEXT,
            district TEXT,
            pincode TEXT,
            total_students INTEGER DEFAULT 0,
            total_teachers INTEGER DEFAULT 0,
            established_year INTEGER,
            registration_date TIMESTAMP,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Student Registration table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS student_registration (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            school_id INTEGER,
            class_level TEXT,
            age INTEGER,
            gender TEXT,
            parent_name TEXT,
            parent_contact TEXT,
            registration_date TIMESTAMP,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Tools and Equipments table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tools_and_equipments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER DEFAULT 0,
            condition_status TEXT,
            location TEXT,
            purchase_date DATE,
            cost REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # VC Details table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vc_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vc_name TEXT NOT NULL,
            vc_code TEXT UNIQUE,
            location TEXT,
            coordinator_name TEXT,
            contact_number TEXT,
            total_capacity INTEGER,
            current_enrollment INTEGER DEFAULT 0,
            established_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # VT Details table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vt_details (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vt_name TEXT NOT NULL,
            vt_code TEXT UNIQUE,
            location TEXT,
            coordinator_name TEXT,
            contact_number TEXT,
            total_capacity INTEGER,
            current_enrollment INTEGER DEFAULT 0,
            established_date DATE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # VT Reporting table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vt_reporting (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vt_id INTEGER,
            report_type TEXT NOT NULL,
            report_date TIMESTAMP,
            attendance_count INTEGER,
            activities_completed INTEGER,
            issues_raised TEXT,
            status TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # VT Student Exit Survey table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vt_student_exit_survey (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER,
            vt_id INTEGER,
            survey_date TIMESTAMP,
            satisfaction_rating INTEGER,
            skills_acquired TEXT,
            employment_status TEXT,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def seed_users():
    """Seed default admin user"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if admin user exists
    cursor.execute('SELECT COUNT(*) FROM users WHERE username = ?', ('admin',))
    if cursor.fetchone()[0] == 0:
        password_hash = generate_password_hash('admin123')
        cursor.execute(
            'INSERT INTO users (username, password_hash) VALUES (?, ?)',
            ('admin', password_hash)
        )
        conn.commit()
    
    conn.close()

def seed_data():
    """Seed all tables with fake data"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM schools')
    if cursor.fetchone()[0] > 0:
        conn.close()
        return  # Data already seeded
    
    print("Seeding database with fake data...")
    
    # Generate dates for the last 90 days
    base_date = datetime.now()
    date_range = [base_date - timedelta(days=x) for x in range(90)]
    
    # Seed Frequency
    frequency_types = ['Daily', 'Weekly', 'Monthly', 'Quarterly']
    event_names = ['Training Session', 'Assessment', 'Review Meeting', 'Workshop', 'Evaluation']
    for i in range(500):
        cursor.execute('''
            INSERT INTO frequency (event_name, frequency_type, count, last_occurrence)
            VALUES (?, ?, ?, ?)
        ''', (
            random.choice(event_names),
            random.choice(frequency_types),
            random.randint(1, 100),
            random.choice(date_range)
        ))
    
    # Seed Location
    states = ['Maharashtra', 'Gujarat', 'Karnataka', 'Tamil Nadu', 'Delhi']
    districts = ['Mumbai', 'Pune', 'Ahmedabad', 'Bangalore', 'Chennai']
    for i in range(500):
        cursor.execute('''
            INSERT INTO location (name, state, district, pincode, latitude, longitude)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            f"Location {i+1}",
            random.choice(states),
            random.choice(districts),
            str(random.randint(400000, 499999)),
            round(random.uniform(18.0, 20.0), 6),
            round(random.uniform(72.0, 74.0), 6)
        ))
    
    # Seed Schools first (needed for foreign keys)
    school_ids = []
    for i in range(500):
        cursor.execute('''
            INSERT INTO schools (name, code, address, state, district, pincode, 
                               total_students, total_teachers, established_year, registration_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"School {i+1}",
            f"SCH{i+1:04d}",
            f"Address {i+1}",
            random.choice(states),
            random.choice(districts),
            str(random.randint(400000, 499999)),
            random.randint(100, 2000),
            random.randint(10, 100),
            random.randint(1990, 2020),
            random.choice(date_range)
        ))
        school_ids.append(cursor.lastrowid)
    
    # Seed Management Details
    designations = ['Principal', 'Vice Principal', 'Administrator', 'Coordinator', 'Manager']
    for i in range(500):
        cursor.execute('''
            INSERT INTO management_details (school_id, manager_name, contact_number, email, 
                                          designation, experience_years, joined_date)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            random.choice(school_ids),
            f"Manager {i+1}",
            f"9{random.randint(100000000, 999999999)}",
            f"manager{i+1}@example.com",
            random.choice(designations),
            random.randint(1, 30),
            random.choice(date_range)
        ))
    
    # Seed Menu
    meal_types = ['Breakfast', 'Lunch', 'Snacks', 'Dinner']
    items = ['Rice', 'Dal', 'Vegetables', 'Roti', 'Salad', 'Fruit', 'Milk', 'Egg']
    for i in range(500):
        cursor.execute('''
            INSERT INTO menu (meal_type, item_name, calories, protein_grams, cost_per_serving, available_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            random.choice(meal_types),
            random.choice(items),
            random.randint(100, 500),
            round(random.uniform(5.0, 30.0), 2),
            round(random.uniform(10.0, 100.0), 2),
            random.choice(date_range).date()
        ))
    
    # Seed Practical Details
    for i in range(500):
        cursor.execute('''
            INSERT INTO practical_details (session_name, duration_minutes, participants_count, 
                                         location, instructor_name, session_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            f"Session {i+1}",
            random.randint(30, 180),
            random.randint(10, 50),
            random.choice(districts),
            f"Instructor {i+1}",
            random.choice(date_range)
        ))
    
    # Seed School Program Mapping
    programs = ['Vocational Training', 'Skill Development', 'Career Guidance', 'Placement Program']
    statuses = ['Active', 'Completed', 'Upcoming', 'On Hold']
    for i in range(500):
        start_date = random.choice(date_range).date()
        end_date = (start_date + timedelta(days=random.randint(30, 180))).date()
        cursor.execute('''
            INSERT INTO school_program_mapping (school_id, program_name, start_date, end_date, status, enrollment_count)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (
            random.choice(school_ids),
            random.choice(programs),
            start_date,
            end_date,
            random.choice(statuses),
            random.randint(10, 200)
        ))
    
    # Seed Student Registration
    classes = ['9th', '10th', '11th', '12th']
    genders = ['Male', 'Female', 'Other']
    statuses = ['active', 'inactive', 'graduated', 'transferred']
    for i in range(500):
        cursor.execute('''
            INSERT INTO student_registration (student_name, school_id, class_level, age, 
                                            gender, parent_name, parent_contact, registration_date, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"Student {i+1}",
            random.choice(school_ids),
            random.choice(classes),
            random.randint(14, 18),
            random.choice(genders),
            f"Parent {i+1}",
            f"9{random.randint(100000000, 999999999)}",
            random.choice(date_range),
            random.choice(statuses)
        ))
    
    # Seed Tools and Equipments
    categories = ['Electronics', 'Tools', 'Machinery', 'Furniture', 'Stationery']
    conditions = ['New', 'Good', 'Fair', 'Needs Repair']
    for i in range(500):
        cursor.execute('''
            INSERT INTO tools_and_equipments (item_name, category, quantity, condition_status, 
                                            location, purchase_date, cost)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"Item {i+1}",
            random.choice(categories),
            random.randint(1, 100),
            random.choice(conditions),
            random.choice(districts),
            random.choice(date_range).date(),
            round(random.uniform(100.0, 10000.0), 2)
        ))
    
    # Seed VC Details
    vc_ids = []
    for i in range(500):
        cursor.execute('''
            INSERT INTO vc_details (vc_name, vc_code, location, coordinator_name, 
                                  contact_number, total_capacity, current_enrollment, established_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"VC {i+1}",
            f"VC{i+1:04d}",
            random.choice(districts),
            f"Coordinator {i+1}",
            f"9{random.randint(100000000, 999999999)}",
            random.randint(50, 500),
            random.randint(10, 400),
            random.choice(date_range).date()
        ))
        vc_ids.append(cursor.lastrowid)
    
    # Seed VT Details
    vt_ids = []
    for i in range(500):
        cursor.execute('''
            INSERT INTO vt_details (vt_name, vt_code, location, coordinator_name, 
                                  contact_number, total_capacity, current_enrollment, established_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            f"VT {i+1}",
            f"VT{i+1:04d}",
            random.choice(districts),
            f"Coordinator {i+1}",
            f"9{random.randint(100000000, 999999999)}",
            random.randint(50, 500),
            random.randint(10, 400),
            random.choice(date_range).date()
        ))
        vt_ids.append(cursor.lastrowid)
    
    # Seed VT Reporting
    report_types = ['Weekly', 'Monthly', 'Quarterly', 'Annual']
    statuses = ['Submitted', 'Pending', 'Approved', 'Rejected']
    for i in range(500):
        cursor.execute('''
            INSERT INTO vt_reporting (vt_id, report_type, report_date, attendance_count, 
                                    activities_completed, issues_raised, status)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            random.choice(vt_ids),
            random.choice(report_types),
            random.choice(date_range),
            random.randint(20, 100),
            random.randint(1, 20),
            f"Issue {i+1}",
            random.choice(statuses)
        ))
    
    # Seed VT Student Exit Survey
    employment_statuses = ['Employed', 'Self-Employed', 'Further Education', 'Unemployed', 'Seeking']
    for i in range(500):
        cursor.execute('''
            INSERT INTO vt_student_exit_survey (student_id, vt_id, survey_date, satisfaction_rating, 
                                              skills_acquired, employment_status, feedback)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            random.randint(1, 500),
            random.choice(vt_ids),
            random.choice(date_range),
            random.randint(1, 5),
            f"Skill {i+1}",
            random.choice(employment_statuses),
            f"Feedback {i+1}"
        ))
    
    conn.commit()
    conn.close()
    print("Database seeding completed!")

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Authentication Routes
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error='Invalid username or password')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# Main Dashboard
@app.route('/')
@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html')

# Data Pages
@app.route('/schools')
@login_required
def schools():
    return render_template('schools.html')

@app.route('/students')
@login_required
def students():
    return render_template('students.html')

@app.route('/vt-reporting')
@login_required
def vt_reporting():
    return render_template('vt_reporting.html')

@app.route('/vc-vt-overview')
@login_required
def vc_vt_overview():
    return render_template('vc_vt_overview.html')

# API Endpoints for Charts and Data
@app.route('/api/dashboard/summary')
@login_required
def api_dashboard_summary():
    conn = get_db()
    cursor = conn.cursor()
    
    # Get counts
    cursor.execute('SELECT COUNT(*) FROM schools')
    total_schools = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM student_registration')
    total_students = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM vt_reporting')
    total_reports = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM vc_details')
    total_vc = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM vt_details')
    total_vt = cursor.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_schools': total_schools,
        'total_students': total_students,
        'total_reports': total_reports,
        'total_vc': total_vc,
        'total_vt': total_vt
    })

@app.route('/api/schools/by_state')
@login_required
def api_schools_by_state():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT state, COUNT(*) as count 
        FROM schools 
        GROUP BY state 
        ORDER BY count DESC
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['state'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/students/by_day')
@login_required
def api_students_by_day():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT DATE(registration_date) as date, COUNT(*) as count
        FROM student_registration
        WHERE registration_date >= datetime('now', '-30 days')
        GROUP BY DATE(registration_date)
        ORDER BY date
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['date'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/vt-reporting/status')
@login_required
def api_vt_reporting_status():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT status, COUNT(*) as count 
        FROM vt_reporting 
        GROUP BY status
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['status'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/vc-vt/enrollment')
@login_required
def api_vc_vt_enrollment():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT SUM(current_enrollment) as total FROM vc_details')
    vc_total = cursor.fetchone()[0] or 0
    
    cursor.execute('SELECT SUM(current_enrollment) as total FROM vt_details')
    vt_total = cursor.fetchone()[0] or 0
    
    conn.close()
    
    return jsonify({
        'labels': ['VC Centers', 'VT Centers'],
        'data': [vc_total, vt_total]
    })

@app.route('/api/schools/list')
@login_required
def api_schools_list():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM schools 
        ORDER BY created_at DESC 
        LIMIT ? OFFSET ?
    ''', (per_page, offset))
    schools = [dict(row) for row in cursor.fetchall()]
    
    cursor.execute('SELECT COUNT(*) FROM schools')
    total = cursor.fetchone()[0]
    conn.close()
    
    return jsonify({
        'schools': schools,
        'total': total,
        'page': page,
        'per_page': per_page
    })

@app.route('/api/students/list')
@login_required
def api_students_list():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT sr.*, s.name as school_name 
        FROM student_registration sr
        LEFT JOIN schools s ON sr.school_id = s.id
        ORDER BY sr.created_at DESC 
        LIMIT ? OFFSET ?
    ''', (per_page, offset))
    students = [dict(row) for row in cursor.fetchall()]
    
    cursor.execute('SELECT COUNT(*) FROM student_registration')
    total = cursor.fetchone()[0]
    conn.close()
    
    return jsonify({
        'students': students,
        'total': total,
        'page': page,
        'per_page': per_page
    })

@app.route('/api/vt-reporting/list')
@login_required
def api_vt_reporting_list():
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page
    
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT vr.*, vt.vt_name 
        FROM vt_reporting vr
        LEFT JOIN vt_details vt ON vr.vt_id = vt.id
        ORDER BY vr.created_at DESC 
        LIMIT ? OFFSET ?
    ''', (per_page, offset))
    reports = [dict(row) for row in cursor.fetchall()]
    
    cursor.execute('SELECT COUNT(*) FROM vt_reporting')
    total = cursor.fetchone()[0]
    conn.close()
    
    return jsonify({
        'reports': reports,
        'total': total,
        'page': page,
        'per_page': per_page
    })

@app.route('/api/vc-vt/capacity')
@login_required
def api_vc_vt_capacity():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            SUM(total_capacity) as total_capacity,
            SUM(current_enrollment) as current_enrollment
        FROM vc_details
    ''')
    vc_data = cursor.fetchone()
    
    cursor.execute('''
        SELECT 
            SUM(total_capacity) as total_capacity,
            SUM(current_enrollment) as current_enrollment
        FROM vt_details
    ''')
    vt_data = cursor.fetchone()
    
    conn.close()
    
    return jsonify({
        'vc': {
            'total_capacity': vc_data['total_capacity'] or 0,
            'current_enrollment': vc_data['current_enrollment'] or 0
        },
        'vt': {
            'total_capacity': vt_data['total_capacity'] or 0,
            'current_enrollment': vt_data['current_enrollment'] or 0
        }
    })

@app.route('/api/students/by_class')
@login_required
def api_students_by_class():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT class_level, COUNT(*) as count 
        FROM student_registration 
        GROUP BY class_level 
        ORDER BY class_level
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['class_level'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/students/by_gender')
@login_required
def api_students_by_gender():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT gender, COUNT(*) as count 
        FROM student_registration 
        GROUP BY gender
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['gender'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/schools/by_district')
@login_required
def api_schools_by_district():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT district, COUNT(*) as count 
        FROM schools 
        GROUP BY district 
        ORDER BY count DESC
        LIMIT 10
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['district'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/vt-reporting/by_type')
@login_required
def api_vt_reporting_by_type():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT report_type, COUNT(*) as count 
        FROM vt_reporting 
        GROUP BY report_type
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['report_type'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/schools/students_distribution')
@login_required
def api_schools_students_distribution():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT 
            CASE 
                WHEN total_students < 500 THEN 'Small (<500)'
                WHEN total_students < 1000 THEN 'Medium (500-1000)'
                WHEN total_students < 1500 THEN 'Large (1000-1500)'
                ELSE 'Very Large (1500+)'
            END as size_category,
            COUNT(*) as count
        FROM schools
        GROUP BY size_category
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['size_category'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/students/by_status')
@login_required
def api_students_by_status():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT status, COUNT(*) as count 
        FROM student_registration 
        GROUP BY status
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['status'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/menu/by_meal_type')
@login_required
def api_menu_by_meal_type():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT meal_type, COUNT(*) as count 
        FROM menu 
        GROUP BY meal_type
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['meal_type'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/tools/by_category')
@login_required
def api_tools_by_category():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT category, SUM(quantity) as total_quantity 
        FROM tools_and_equipments 
        GROUP BY category
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['category'] for row in results],
        'data': [row['total_quantity'] for row in results]
    })

@app.route('/api/programs/by_status')
@login_required
def api_programs_by_status():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT status, COUNT(*) as count 
        FROM school_program_mapping 
        GROUP BY status
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['status'] for row in results],
        'data': [row['count'] for row in results]
    })

@app.route('/api/vt-reporting/attendance_trend')
@login_required
def api_vt_reporting_attendance_trend():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT DATE(report_date) as date, AVG(attendance_count) as avg_attendance
        FROM vt_reporting
        WHERE report_date >= datetime('now', '-30 days')
        GROUP BY DATE(report_date)
        ORDER BY date
    ''')
    results = cursor.fetchall()
    conn.close()
    
    return jsonify({
        'labels': [row['date'] for row in results],
        'data': [round(row['avg_attendance'] or 0, 2) for row in results]
    })

if __name__ == '__main__':
    init_db()
    seed_users()
    seed_data()
    app.run(debug=True, host='0.0.0.0', port=5000)
