#!/usr/bin/env python3
"""
Check what tables exist in the database
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'cafe_fausse'),
    'user': os.getenv('DB_USER', 'postgres'),
    'password': os.getenv('DB_PASSWORD'),
    'port': os.getenv('DB_PORT', '5432')
}

def check_tables():
    """Check what tables exist in the database"""
    try:
        print("Connecting to PostgreSQL database...")
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        print("\n=== Checking existing tables ===")
        cursor.execute("""
            SELECT table_name, table_schema
            FROM information_schema.tables 
            WHERE table_schema = 'public'
            ORDER BY table_name;
        """)
        tables = cursor.fetchall()
        
        if tables:
            print("Found tables:")
            for table in tables:
                print(f"  - {table['table_name']}")
        else:
            print("No tables found in public schema")
        
        print("\n=== Checking for specific tables ===")
        # Check for the exact table names the app is looking for
        expected_tables = ['Customers', 'Reservations', 'customers', 'reservations']
        
        for table_name in expected_tables:
            cursor.execute("""
                SELECT EXISTS (
                    SELECT FROM information_schema.tables 
                    WHERE table_schema = 'public' 
                    AND table_name = %s
                );
            """, (table_name,))
            exists = cursor.fetchone()['exists']
            status = "✅ EXISTS" if exists else "❌ NOT FOUND"
            print(f"  {table_name}: {status}")
        
        print("\n=== Testing query that's failing ===")
        try:
            cursor.execute('''
                SELECT COUNT(*) as count
                FROM "Reservations" r
                LIMIT 1
            ''')
            result = cursor.fetchone()
            print(f"✅ Query successful - found {result['count']} reservations")
        except Exception as e:
            print(f"❌ Query failed: {e}")
            
            # Try without quotes
            try:
                cursor.execute('''
                    SELECT COUNT(*) as count
                    FROM reservations r
                    LIMIT 1
                ''')
                result = cursor.fetchone()
                print(f"✅ Query without quotes successful - found {result['count']} reservations")
            except Exception as e2:
                print(f"❌ Query without quotes also failed: {e2}")
        
        cursor.close()
        conn.close()
        
    except Exception as e:
        print(f"❌ Error checking database: {e}")

if __name__ == "__main__":
    check_tables()