"""
Simple SQLite Database Query Tool

This script allows you to query and view your SQLite database using Python.
No need to install SQLite command-line tools.

Usage:
    python query_database.py                    # Interactive mode
    python query_database.py --query "SELECT * FROM schools LIMIT 10"
    python query_database.py --table schools    # View a specific table
    python query_database.py --counts           # Show all table counts
"""

import sqlite3
import os
import sys
from datetime import datetime

DATABASE_FILE = 'data/nacsanjeevan.db'

def get_db():
    """Get database connection"""
    if not os.path.exists(DATABASE_FILE):
        print(f"❌ Database file not found: {DATABASE_FILE}")
        print("   Please run 'python create_database.py' first.")
        sys.exit(1)
    
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def show_table_counts():
    """Show record counts for all tables"""
    conn = get_db()
    cursor = conn.cursor()
    
    tables = [
        'users', 'frequency', 'location', 'management_details', 'menu',
        'practical_details', 'school_program_mapping', 'schools',
        'student_registration', 'tools_and_equipments', 'vc_details',
        'vt_details', 'vt_reporting', 'vt_student_exit_survey'
    ]
    
    print("\n" + "=" * 60)
    print("DATABASE TABLE RECORD COUNTS")
    print("=" * 60)
    
    total = 0
    for table in tables:
        try:
            cursor.execute(f'SELECT COUNT(*) as count FROM {table}')
            count = cursor.fetchone()['count']
            total += count
            print(f"  {table:30} {count:>8,} records")
        except Exception as e:
            print(f"  {table:30} Error: {str(e)}")
    
    print("-" * 60)
    print(f"  {'Total':30} {total:>8,} records")
    print("=" * 60 + "\n")
    
    conn.close()

def show_table_data(table_name, limit=20):
    """Show data from a specific table"""
    conn = get_db()
    cursor = conn.cursor()
    
    # Check if table exists
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table_name,))
    if not cursor.fetchone():
        print(f"❌ Table '{table_name}' does not exist.")
        print("\nAvailable tables:")
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
        tables = [row[0] for row in cursor.fetchall()]
        for t in tables:
            print(f"  - {t}")
        conn.close()
        return
    
    # Get total count
    cursor.execute(f'SELECT COUNT(*) as count FROM {table_name}')
    total = cursor.fetchone()['count']
    
    # Get column names
    cursor.execute(f'PRAGMA table_info({table_name})')
    columns = [row[1] for row in cursor.fetchall()]
    
    # Get data
    cursor.execute(f'SELECT * FROM {table_name} LIMIT {limit}')
    rows = cursor.fetchall()
    
    print("\n" + "=" * 80)
    print(f"TABLE: {table_name.upper()}")
    print(f"Total Records: {total:,} | Showing: {min(limit, len(rows))}")
    print("=" * 80)
    
    if rows:
        # Print header
        header = " | ".join([f"{col:20}" for col in columns])
        print(header)
        print("-" * len(header))
        
        # Print rows
        for row in rows:
            values = []
            for col in columns:
                val = row[col]
                if val is None:
                    val = "NULL"
                elif isinstance(val, str) and len(val) > 20:
                    val = val[:17] + "..."
                else:
                    val = str(val)
                values.append(f"{val:20}")
            print(" | ".join(values))
    else:
        print("No records found.")
    
    print("=" * 80 + "\n")
    
    conn.close()

def execute_query(query):
    """Execute a custom SQL query"""
    conn = get_db()
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        
        # Check if it's a SELECT query
        if query.strip().upper().startswith('SELECT'):
            rows = cursor.fetchall()
            
            if rows:
                # Get column names
                columns = [description[0] for description in cursor.description]
                
                print("\n" + "=" * 80)
                print("QUERY RESULTS")
                print("=" * 80)
                print(f"Rows returned: {len(rows)}")
                print("=" * 80)
                
                # Print header
                header = " | ".join([f"{col:20}" for col in columns])
                print(header)
                print("-" * len(header))
                
                # Print rows
                for row in rows:
                    values = []
                    for col in columns:
                        val = row[col]
                        if val is None:
                            val = "NULL"
                        elif isinstance(val, str) and len(val) > 20:
                            val = val[:17] + "..."
                        else:
                            val = str(val)
                        values.append(f"{val:20}")
                    print(" | ".join(values))
                
                print("=" * 80 + "\n")
            else:
                print("Query returned no results.")
        else:
            # For INSERT, UPDATE, DELETE
            conn.commit()
            print(f"✓ Query executed successfully. Rows affected: {cursor.rowcount}")
        
    except Exception as e:
        print(f"❌ Error executing query: {str(e)}")
    finally:
        conn.close()

def interactive_mode():
    """Interactive mode for running queries"""
    print("\n" + "=" * 80)
    print("SQLITE DATABASE QUERY TOOL - INTERACTIVE MODE")
    print("=" * 80)
    print("Enter SQL queries (type 'exit' or 'quit' to exit)")
    print("Commands:")
    print("  help          - Show sample queries")
    print("  tables        - List all tables")
    print("  counts        - Show record counts for all tables")
    print("  schema <table> - Show table structure")
    print("=" * 80 + "\n")
    
    conn = get_db()
    cursor = conn.cursor()
    
    while True:
        try:
            query = input("SQL> ").strip()
            
            if not query:
                continue
            
            if query.lower() in ['exit', 'quit', 'q']:
                print("Exiting...")
                break
            
            if query.lower() == 'help':
                print("\nSample Queries:")
                print("  SELECT * FROM schools LIMIT 10;")
                print("  SELECT COUNT(*) FROM student_registration;")
                print("  SELECT state, COUNT(*) FROM schools GROUP BY state;")
                print("  SELECT * FROM student_registration WHERE status='active' LIMIT 5;")
                print()
                continue
            
            if query.lower() == 'tables':
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")
                tables = [row[0] for row in cursor.fetchall()]
                print("\nAvailable tables:")
                for t in tables:
                    cursor.execute(f'SELECT COUNT(*) FROM {t}')
                    count = cursor.fetchone()[0]
                    print(f"  - {t} ({count:,} records)")
                print()
                continue
            
            if query.lower() == 'counts':
                show_table_counts()
                continue
            
            if query.lower().startswith('schema '):
                table_name = query.split(' ', 1)[1].strip()
                cursor.execute(f'PRAGMA table_info({table_name})')
                columns = cursor.fetchall()
                if columns:
                    print(f"\nTable structure: {table_name}")
                    print("-" * 60)
                    print(f"{'Column':20} {'Type':15} {'Nullable':10}")
                    print("-" * 60)
                    for col in columns:
                        nullable = "YES" if col[3] == 0 else "NO"
                        print(f"{col[1]:20} {col[2]:15} {nullable:10}")
                    print()
                else:
                    print(f"Table '{table_name}' not found.\n")
                continue
            
            execute_query(query)
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"❌ Error: {str(e)}\n")
    
    conn.close()

def main():
    """Main function"""
    if len(sys.argv) == 1:
        # Interactive mode
        interactive_mode()
        return
    
    if '--counts' in sys.argv or '-c' in sys.argv:
        show_table_counts()
        return
    
    if '--table' in sys.argv or '-t' in sys.argv:
        table_index = sys.argv.index('--table') if '--table' in sys.argv else sys.argv.index('-t')
        if table_index + 1 < len(sys.argv):
            table_name = sys.argv[table_index + 1]
            limit = 20
            if '--limit' in sys.argv:
                limit_index = sys.argv.index('--limit')
                if limit_index + 1 < len(sys.argv):
                    try:
                        limit = int(sys.argv[limit_index + 1])
                    except ValueError:
                        print("❌ Invalid limit value")
                        return
            show_table_data(table_name, limit)
        else:
            print("❌ Please specify a table name: --table <table_name>")
        return
    
    if '--query' in sys.argv or '-q' in sys.argv:
        query_index = sys.argv.index('--query') if '--query' in sys.argv else sys.argv.index('-q')
        if query_index + 1 < len(sys.argv):
            query = sys.argv[query_index + 1]
            execute_query(query)
        else:
            print("❌ Please provide a SQL query: --query \"SELECT * FROM schools\"")
        return
    
    if '--help' in sys.argv or '-h' in sys.argv:
        print(__doc__)
        return
    
    print("Unknown arguments. Use --help for usage information.")

if __name__ == '__main__':
    main()
