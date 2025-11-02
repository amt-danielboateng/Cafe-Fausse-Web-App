from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
import random
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Database configuration from .env file
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'database': os.getenv('DB_NAME', 'cafe_fausse'),
    'user': os.getenv('DB_USER', 'postgres'),
    'password': os.getenv('DB_PASSWORD'),
    'port': os.getenv('DB_PORT', '5432')
}

TOTAL_TABLES = 30

def get_db_connection():
    """Establish database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Database connection error: {e}")
        raise

def get_available_tables(time_slot):
    """Get list of available tables for a specific time slot"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get all reserved tables for this time slot
    cursor.execute('''
        SELECT table_number 
        FROM Reservations 
        WHERE time_slot = %s
    ''', (time_slot,))
    
    reserved_tables = [row[0] for row in cursor.fetchall()]
    cursor.close()
    conn.close()
    
    # Return available tables
    all_tables = set(range(1, TOTAL_TABLES + 1))
    available_tables = list(all_tables - set(reserved_tables))
    
    return available_tables

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({'status': 'healthy', 'message': 'API and database connected'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/reservations', methods=['POST'])
def create_reservation():
    """Create a new reservation"""
    try:
        data = request.get_json()
        print(f"Received reservation request: {data}")  # Debug log
        
        # Validate required fields
        required_fields = ['customerName', 'email', 'date', 'time', 'guests']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Parse datetime
        date_str = data['date']
        time_str = data['time']
        time_slot = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
        
        # Check if time slot is in the past
        if time_slot < datetime.now():
            return jsonify({'error': 'Cannot make reservations for past dates'}), 400
        
        # Check available tables
        available_tables = get_available_tables(time_slot)
        print(f"Available tables for {time_slot}: {available_tables}")  # Debug log
        
        if not available_tables:
            return jsonify({
                'error': 'All tables are booked for this time slot. Please select a different time.',
                'available': False
            }), 409
        
        # Select random available table
        table_number = random.choice(available_tables)
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check if customer exists
        cursor.execute('''
            SELECT customer_id FROM Customers WHERE customer_email = %s
        ''', (data['email'],))
        
        customer_row = cursor.fetchone()
        
        if customer_row:
            customer_id = customer_row['customer_id']
            print(f"Existing customer found: {customer_id}")  # Debug log
            # Update customer info
            cursor.execute('''
                UPDATE Customers 
                SET customer_name = %s,
                    phone_number = %s,
                    newsletter_signup = %s
                WHERE customer_id = %s
            ''', (data['customerName'], data.get('phone', ''), data.get('newsletter', False), customer_id))
        else:
            # Create new customer
            print(f"Creating new customer: {data['customerName']}")  # Debug log
            cursor.execute('''
                INSERT INTO Customers (customer_name, customer_email, phone_number, newsletter_signup)
                VALUES (%s, %s, %s, %s)
                RETURNING customer_id
            ''', (
                data['customerName'],
                data['email'],
                data.get('phone', ''),
                data.get('newsletter', False)
            ))
            customer_id = cursor.fetchone()['customer_id']
        
        # Create reservation
        cursor.execute('''
            INSERT INTO Reservations (customer_id, time_slot, table_number, number_of_guests)
            VALUES (%s, %s, %s, %s)
            RETURNING reservation_id
        ''', (customer_id, time_slot, table_number, data['guests']))
        
        reservation_id = cursor.fetchone()['reservation_id']
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"Reservation created successfully: ID {reservation_id}, Table {table_number}")  # Debug log
        
        return jsonify({
            'success': True,
            'message': f'Reservation confirmed! Table #{table_number} reserved for {data["guests"]} guest(s).',
            'reservationId': reservation_id,
            'tableNumber': table_number,
            'timeSlot': time_slot.isoformat(),
            'guests': data['guests']
        }), 201
        
    except ValueError as e:
        print(f"Validation error: {e}")
        return jsonify({'error': f'Invalid date/time format: {str(e)}'}), 400
    except psycopg2.IntegrityError as e:
        print(f"Database integrity error: {e}")
        conn.rollback()
        return jsonify({'error': 'Database error - reservation conflict'}), 409
    except Exception as e:
        print(f"Server error: {e}")
        return jsonify({'error': f'Server error: {str(e)}'}), 500
    
@app.route('/api/reservations/paged', methods=['GET'])
def get_reservations_paged():
    """Get reservations paginated (10 per page, newest first)"""
    try:
        # Get page number from query string
        page = int(request.args.get('page', 1))
        limit = 10
        offset = (page - 1) * limit

        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)

        cursor.execute('''
            SELECT 
                r.reservation_id,
                r.table_number,
                r.time_slot,
                r.number_of_guests,
                c.customer_name,
                c.customer_email
            FROM Reservations r
            JOIN Customers c ON r.customer_id = c.customer_id
            ORDER BY r.time_slot DESC
            LIMIT %s OFFSET %s
        ''', (limit, offset))

        reservations = cursor.fetchall()

        # Get total count for pagination
        cursor.execute('SELECT COUNT(*) FROM Reservations')
        total_count = cursor.fetchone()['count']

        cursor.close()
        conn.close()

        return jsonify({
            'reservations': reservations,
            'page': page,
            'total_pages': (total_count + limit - 1) // limit,
            'total_count': total_count
        }), 200

    except Exception as e:
        print(f"Error fetching paginated reservations: {e}")
        return jsonify({'error': 'Failed to fetch reservations'}), 500


@app.route('/api/reservations/<int:reservation_id>', methods=['GET'])
def get_reservation(reservation_id):
    """Get reservation details"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute('''
            SELECT 
                r.reservation_id,
                r.table_number,
                r.time_slot,
                r.number_of_guests,
                c.customer_name,
                c.customer_email,
                c.phone_number
            FROM Reservations r
            JOIN Customers c ON r.customer_id = c.customer_id
            WHERE r.reservation_id = %s
        ''', (reservation_id,))
        
        reservation = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not reservation:
            return jsonify({'error': 'Reservation not found'}), 404
        
        return jsonify(dict(reservation)), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/reservations', methods=['GET'])
def get_all_reservations():
    """Get all reservations"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute('''
            SELECT 
                r.reservation_id,
                r.table_number,
                r.time_slot,
                r.number_of_guests,
                c.customer_name,
                c.customer_email
            FROM Reservations r
            JOIN Customers c ON r.customer_id = c.customer_id
            ORDER BY r.time_slot DESC
            LIMIT 100
        ''')
        
        reservations = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify([dict(r) for r in reservations]), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    print("Starting Flask server...")
    print(f"Database: {DB_CONFIG['database']} at {DB_CONFIG['host']}:{DB_CONFIG['port']}")
    print(f"User: {DB_CONFIG['user']}")
    app.run(debug=True, host='0.0.0.0', port=5000)