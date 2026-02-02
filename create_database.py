"""
Create SQLite Database with all tables and seed data.

This script creates a SQLite database with all required tables and
populates each table with at least 500 records.

Usage:
    python create_database.py
"""

import sqlite3
import os
import random
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash

# Database configuration
DATABASE_DIR = 'data'
DATABASE_FILE = os.path.join(DATABASE_DIR, 'nacsanjeevan.db')

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    """Create all database tables"""
    print("Creating database tables...")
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
    print("[OK] All tables created successfully!")

def seed_users():
    """Seed default admin user"""
    print("\nSeeding users table...")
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
        print("[OK] Admin user created (username: admin, password: admin123)")
    else:
        print("[OK] Admin user already exists")
    
    conn.close()

def seed_data():
    """Seed all tables with at least 500 records each"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if data already exists
    cursor.execute('SELECT COUNT(*) FROM schools')
    existing_count = cursor.fetchone()[0]
    
    if existing_count > 0:
        print(f"\n[!] Database already contains {existing_count} records in schools table.")
        print("    Skipping data seeding. Tables already have data.")
        conn.close()
        return
    
    # If tables are empty, proceed with seeding
    print("\n[OK] Tables are empty. Proceeding with data seeding...")
    
    print("\nSeeding database with fake data...")
    print("This may take a few minutes...\n")
    
    # Generate dates for the last 90 days
    base_date = datetime.now()
    date_range = [base_date - timedelta(days=x) for x in range(90)]
    
    # Seed Frequency (500 records)
    print("  -> Seeding frequency table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Location (500 records)
    print("  -> Seeding location table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Schools first (500 records) - needed for foreign keys
    print("  -> Seeding schools table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Management Details (500 records)
    print("  -> Seeding management_details table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Menu (500 records)
    print("  -> Seeding menu table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Practical Details (500 records)
    print("  -> Seeding practical_details table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed School Program Mapping (500 records)
    print("  -> Seeding school_program_mapping table (500 records)...")
    programs = ['Vocational Training', 'Skill Development', 'Career Guidance', 'Placement Program']
    statuses = ['Active', 'Completed', 'Upcoming', 'On Hold']
    for i in range(500):
        start_date = random.choice(date_range).date()
        end_date = start_date + timedelta(days=random.randint(30, 180))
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Student Registration (500 records)
    print("  -> Seeding student_registration table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed Tools and Equipments (500 records)
    print("  -> Seeding tools_and_equipments table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed VC Details (500 records)
    print("  -> Seeding vc_details table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed VT Details (500 records)
    print("  -> Seeding vt_details table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed VT Reporting (500 records)
    print("  -> Seeding vt_reporting table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    # Seed VT Student Exit Survey (500 records)
    print("  -> Seeding vt_student_exit_survey table (500 records)...")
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
    print(f"    [OK] Inserted 500 records")
    
    conn.commit()
    conn.close()
    print("\n[OK] Database seeding completed successfully!")

def verify_database():
    """Verify database setup and show record counts"""
    print("\n" + "=" * 60)
    print("VERIFYING DATABASE")
    print("=" * 60)
    
    conn = get_db()
    cursor = conn.cursor()
    
    tables = [
        'users', 'frequency', 'location', 'management_details', 'menu',
        'practical_details', 'school_program_mapping', 'schools',
        'student_registration', 'tools_and_equipments', 'vc_details',
        'vt_details', 'vt_reporting', 'vt_student_exit_survey'
    ]
    
    print("\nTable Record Counts:")
    print("-" * 60)
    total_records = 0
    for table in tables:
        try:
            cursor.execute(f'SELECT COUNT(*) FROM {table}')
            count = cursor.fetchone()[0]
            total_records += count
            status = "[OK]" if count >= 500 else "[!]"
            print(f"  {status} {table:30} {count:>6,} records")
        except Exception as e:
            print(f"  [ERROR] {table:30} Error: {str(e)}")
    
    print("-" * 60)
    print(f"  {'Total':30} {total_records:>6,} records")
    print("=" * 60)
    
    # Check if all tables have at least 500 records
    all_valid = True
    for table in tables:
        if table != 'users':  # users table doesn't need 500 records
            cursor.execute(f'SELECT COUNT(*) FROM {table}')
            count = cursor.fetchone()[0]
            if count < 500:
                all_valid = False
                break
    
    if all_valid:
        print("\n[OK] All tables have at least 500 records!")
    else:
        print("\n[!] Some tables have less than 500 records.")
    
    conn.close()

def main():
    """Main function"""
    print("=" * 60)
    print("NACSANJEEVAN DATABASE CREATION SCRIPT")
    print("=" * 60)
    
    # Ensure data directory exists
    os.makedirs(DATABASE_DIR, exist_ok=True)
    
    # Check if database exists
    if os.path.exists(DATABASE_FILE):
        print(f"\n[!] Database file already exists: {DATABASE_FILE}")
        print("    Using existing database. Will check if tables need seeding...")
    
    # Create tables
    create_tables()
    
    # Seed users
    seed_users()
    
    # Seed data
    seed_data()
    
    # Verify
    verify_database()
    
    print("\n" + "=" * 60)
    print("[OK] DATABASE CREATION COMPLETED!")
    print(f"  Database location: {DATABASE_FILE}")
    print("=" * 60)
    print("\nYou can now:")
    print("  - Run the Flask app: python app.py")
    print("  - View data using SQLite: sqlite3 data/nacsanjeevan.db")

if __name__ == '__main__':
    main()
