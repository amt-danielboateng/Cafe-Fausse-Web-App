from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_mail import Mail, Message
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime, timedelta
import random
import os
import secrets
from dotenv import load_dotenv
from email_templates import get_reservation_confirmation_email, get_newsletter_welcome_email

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
    'port': os.getenv('DB_PORT')
}

# Email configuration
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True') == 'True'
app.config['MAIL_USE_SSL'] = os.getenv('MAIL_USE_SSL', 'False') == 'True'
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_DEFAULT_SENDER', 'noreply@cafefausse.com')

mail = Mail(app)

TOTAL_TABLES = 30

def get_db_connection():
    """Establish database connection"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        return conn
    except psycopg2.Error as e:
        print(f"Database connection error: {e}")
        raise

def get_available_tables(start_time, end_time):
    """Get list of available tables for a specific time range"""
    conn = None
    cursor = None
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get tables that have overlapping reservations
        cursor.execute('''
            SELECT DISTINCT table_number 
            FROM Reservations 
            WHERE (start_time < %s AND end_time > %s)
               OR (start_time < %s AND end_time > %s)
               OR (start_time >= %s AND start_time < %s)
        ''', (end_time, start_time, start_time, start_time, start_time, end_time))
        
        reserved_tables = [row[0] for row in cursor.fetchall()]
        
        # Return available tables
        all_tables = set(range(1, TOTAL_TABLES + 1))
        available_tables = list(all_tables - set(reserved_tables))
        
        return available_tables
        
    except Exception as e:
        print(f"Error getting available tables: {e}")
        return []
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

def send_confirmation_email(customer_email, customer_name, reservation_details):
    """Send reservation confirmation email"""
    try:
        msg = Message(
            subject='Reservation Confirmation - Café Fausse',
            recipients=[customer_email]
        )
        
        # Format date and time
        reservation_date = reservation_details['time_slot'].strftime('%A, %B %d, %Y')
        reservation_time = reservation_details['time_slot'].strftime('%I:%M %p')
        
        # HTML email body from template
        msg.html = get_reservation_confirmation_email(customer_name, reservation_details, reservation_date, reservation_time)
        
        # Plain text version (fallback)
        msg.body = f"""
Reservation Confirmation - Café Fausse

Dear {customer_name},

Thank you for choosing Café Fausse! We're delighted to confirm your reservation.

RESERVATION DETAILS:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Reservation ID:     #{reservation_details['reservation_id']}
Date:               {reservation_date}
Time:               {reservation_time}
Table Number:       Table #{reservation_details['table_number']}
Number of Guests:   {reservation_details['guests']}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

IMPORTANT INFORMATION:
• Please arrive on time. Reservations are held for 15 minutes past the scheduled time.
• To modify or cancel, please call us at (202) 555-4567
• For any questions, contact us at reservations@cafefausse.com

We look forward to serving you!

Warm regards,
The Café Fausse Team

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Café Fausse
123 Gourmet Street | (202) 555-4567
reservations@cafefausse.com | www.cafefausse.com
        """
        
        mail.send(msg)
        print(f"✅ Confirmation email sent to {customer_email}")
        return True
        
    except Exception as e:
        print(f"❌ Error sending email: {e}")
        return False

def send_newsletter_welcome_email(subscriber_email, subscriber_name=None):
    """Send welcome email to newsletter subscriber"""
    try:
        msg = Message(
            subject='Welcome to Café Fausse Newsletter! 🎉',
            recipients=[subscriber_email]
        )
        
        # HTML email body from template
        msg.html = get_newsletter_welcome_email(subscriber_name)
        
        # Plain text version
        name_greeting = f"Dear {subscriber_name}" if subscriber_name else "Hello"
        msg.body = f"""
{name_greeting},

Thank you for subscribing to the Café Fausse newsletter!

We're thrilled to have you join our community of food enthusiasts and culinary adventurers.

AS A SUBSCRIBER, YOU'LL RECEIVE:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✨ Exclusive Offers: Special discounts and promotions
🗓️ Event Invitations: Early access to special events and tastings
📰 Menu Updates: First to know about new seasonal dishes
👨🍳 Behind the Scenes: Chef's stories and culinary insights
🎂 Birthday Treats: A special surprise on your birthday

Ready to experience Café Fausse?
Book your table at: http://www.cafefausse.com/reservations

We can't wait to serve you and share our passion for exceptional cuisine!

Warm regards,
The Café Fausse Team

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Café Fausse
1234 Culinary Ave, Suite 100, Washington, DC 20002
(202) 555-4567 | info@cafefausse.com

You're receiving this email because you subscribed to our newsletter.
        """
        
        mail.send(msg)
        print(f"✅ Newsletter welcome email sent to {subscriber_email}")
        return True
        
    except Exception as e:
        print(f"❌ Error sending newsletter email: {e}")
        return False

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        conn = get_db_connection()
        conn.close()
        return jsonify({'status': 'healthy', 'message': 'API and database connected'}), 200
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/test', methods=['GET'])
def test_endpoint():
    """Test endpoint"""
    return jsonify({'message': 'Server is working', 'timestamp': datetime.now().isoformat()}), 200

@app.route('/api/available-tables', methods=['POST'])
def get_available_tables_endpoint():
    """Get available tables for a specific time slot"""
    try:
        data = request.get_json()
        
        if 'date' not in data or 'time' not in data:
            return jsonify({'error': 'Date and time are required'}), 400
        
        # Parse datetime
        date_str = data['date']
        time_str = data['time']
        start_time = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
        
        # Default 2-hour duration
        duration_hours = data.get('duration', 2)
        end_time = start_time + timedelta(hours=duration_hours)
        
        # Check if time slot is in the past
        if start_time < datetime.now():
            return jsonify({'error': 'Cannot check availability for past dates'}), 400
        
        available_tables = get_available_tables(start_time, end_time)
        
        return jsonify({
            'available_tables': available_tables,
            'total_tables': TOTAL_TABLES,
            'duration_hours': duration_hours
        }), 200
        
    except ValueError as e:
        return jsonify({'error': f'Invalid date/time format: {str(e)}'}), 400
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@app.route('/api/reservations', methods=['POST'])
def create_reservation():
    """Create a new reservation"""
    conn = None
    cursor = None
    
    try:
        data = request.get_json()
        print(f"Received reservation request: {data}")
        
        # Default 2-hour duration (define early to avoid UnboundLocalError)
        duration_hours = data.get('duration', 2) if data else 2
        
        # Validate required fields
        required_fields = ['customerName', 'email', 'date', 'time', 'guests']
        for field in required_fields:
            if field not in data or not data[field]:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Parse datetime
        date_str = data['date']
        time_str = data['time']
        start_time = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
        end_time = start_time + timedelta(hours=duration_hours)
        
        # Check if time slot is in the past
        if start_time < datetime.now():
            return jsonify({'error': 'Cannot make reservations for past dates'}), 400
        
        # Check available tables
        available_tables = get_available_tables(start_time, end_time)
        print(f"Available tables for {start_time} to {end_time}: {available_tables}")
        
        if not available_tables:
            return jsonify({
                'error': 'All tables are booked for this time slot. Please select a different time.',
                'available': False
            }), 409
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Re-check available tables at reservation time to prevent race conditions
        cursor.execute('''
            SELECT DISTINCT table_number 
            FROM Reservations 
            WHERE (start_time < %s AND end_time > %s)
               OR (start_time < %s AND end_time > %s)
               OR (start_time >= %s AND start_time < %s)
        ''', (end_time, start_time, start_time, start_time, start_time, end_time))
        
        reserved_tables = [row[0] for row in cursor.fetchall()]
        all_tables = set(range(1, TOTAL_TABLES + 1))
        current_available_tables = list(all_tables - set(reserved_tables))
        
        if not current_available_tables:
            return jsonify({
                'error': 'All tables are booked for this time slot. Please select a different time.',
                'available': False
            }), 409
        
        # Handle table selection
        selected_table = data.get('tableNumber')
        if selected_table:
            # Validate selected table is still available
            if selected_table not in current_available_tables:
                return jsonify({
                    'error': f'Table {selected_table} is no longer available for this time slot.',
                    'available_tables': current_available_tables
                }), 409
            table_number = selected_table
        else:
            # Select random available table if none specified
            table_number = random.choice(current_available_tables)
        
        # Check if customer exists AND get their newsletter status BEFORE updating
        cursor.execute('''
            SELECT customer_id, newsletter_signup FROM Customers WHERE customer_email = %s
        ''', (data['email'],))
        
        customer_row = cursor.fetchone()
        
        # CRITICAL: Store original newsletter status BEFORE we update it
        was_already_subscribed = False
        
        if customer_row:
            customer_id = customer_row['customer_id']
            # Get the ORIGINAL newsletter status
            was_already_subscribed = customer_row.get('newsletter_signup', False) or False
            
            print(f"Existing customer found: {customer_id}")
            print(f"📰 Original newsletter status: {was_already_subscribed}")
            
            cursor.execute('''
                UPDATE Customers 
                SET customer_name = %s,
                    phone_number = %s,
                    newsletter_signup = %s
                WHERE customer_id = %s
            ''', (data['customerName'], data.get('phone', ''), data.get('newsletter', False), customer_id))
        else:
            # New customer - definitely not subscribed before
            was_already_subscribed = False
            
            print(f"Creating new customer: {data['customerName']}")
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
        
        
        # Create reservation with final availability check
        cursor.execute('''
            INSERT INTO Reservations (customer_id, time_slot, table_number, number_of_guests, start_time, end_time)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING reservation_id
        ''', (customer_id, start_time, table_number, data['guests'], start_time, end_time))
        
        reservation_id = cursor.fetchone()['reservation_id']

        conn.commit()
        print(f"Reservation created successfully: ID {reservation_id}, Table {table_number}")
        
        # Prepare reservation details
        reservation_details = {
            'reservation_id': reservation_id,
            'table_number': table_number,
            'time_slot': start_time,
            'end_time': end_time,
            'guests': data['guests']
        }
        
        # 1. ALWAYS send reservation confirmation email
        print(f"📧 Sending reservation confirmation email to {data['email']}")
        reservation_email_sent = send_confirmation_email(
            data['email'],
            data['customerName'],
            reservation_details
        )
        
        # 2. Check if newsletter signup requested
        newsletter_email_sent = False
        newsletter_already_subscribed = False
        
        if data.get('newsletter', False):
            print(f"📰 Newsletter signup requested during reservation")
            
            # Check if customer was already subscribed before this reservation
            # This prevents duplicate welcome emails
            try:
                cursor_check = conn.cursor(cursor_factory=RealDictCursor)
                
                # Query the database for previous newsletter status
                cursor_check.execute('''
                    SELECT newsletter_signup 
                    FROM Customers 
                    WHERE customer_id = %s
                ''', (customer_id,))
                
                customer_status = cursor_check.fetchone()
                cursor_check.close()
                
                # Use the ORIGINAL status we stored earlier
                if was_already_subscribed:
                    # Customer was already subscribed (maybe via footer earlier)
                    newsletter_already_subscribed = True
                    print(f"ℹ️ Customer already subscribed to newsletter - skipping welcome email")
                else:
                    # New subscriber! Send welcome email
                    print(f"✉️ Sending newsletter welcome email (new subscriber via reservation)")
                    newsletter_email_sent = send_newsletter_welcome_email(
                        data['email'],
                        data['customerName']
                    )
                    
            except Exception as e:
                print(f"❌ Error checking newsletter status: {e}")
                # On error, send welcome email to be safe
                newsletter_email_sent = send_newsletter_welcome_email(
                    data['email'],
                    data['customerName']
                )
        
        # Close database connections
        cursor.close()
        conn.close()
        
        # Build comprehensive response message
        response_message = f'Reservation confirmed! Table #{table_number} reserved for {data["guests"]} guest(s).'
        
        # Add reservation email status
        if reservation_email_sent:
            response_message += ' A confirmation email has been sent to your inbox.'
        else:
            response_message += ' Note: Reservation email could not be sent, but your reservation is confirmed.'
        
        # Add newsletter subscription status
        if data.get('newsletter', False):
            if newsletter_email_sent:
                response_message += ' 🎉 Welcome to our newsletter! Check your inbox for a special welcome message.'
            elif newsletter_already_subscribed:
                response_message += ' You are already subscribed to our newsletter.'
            else:
                response_message += ' You have been added to our newsletter.'
        
        return jsonify({
            'success': True,
            'message': response_message,
            'reservationId': reservation_id,
            'tableNumber': table_number,
            'timeSlot': start_time.isoformat(),
            'endTime': end_time.isoformat(),
            'guests': data['guests'],
            'emailSent': reservation_email_sent,
            'newsletterEmailSent': newsletter_email_sent,
            'newsletterAlreadySubscribed': newsletter_already_subscribed
        }), 201
        
    except ValueError as e:
        print(f"Validation error: {e}")
        return jsonify({'error': f'Invalid date/time format: {str(e)}'}), 400
    except psycopg2.IntegrityError as e:
        print(f"Database integrity error: {e}")
        if conn:
            conn.rollback()
        return jsonify({
            'error': f'Table {table_number} was just booked by another customer. Please select a different table.',
            'available': False
        }), 409
    except Exception as e:
        print(f"Server error: {e}")
        if conn:
            conn.rollback()
        return jsonify({'error': f'Server error: {str(e)}'}), 500
    finally:
        # Always close database connections
        if cursor:
            cursor.close()
        if conn:
            conn.close()
    
@app.route('/api/reservations/paged', methods=['GET'])
def get_reservations_paged():
    """Get reservations paginated (10 per page, newest first)"""
    try:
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

@app.route('/api/reservations/my', methods=['GET'])
def get_my_reservations():
    """Get reservations for authenticated user (or all reservations if admin)"""
    try:
        token = request.headers.get('Authorization', '').replace('Bearer ', '')
        if not token:
            return jsonify({'error': 'Authentication required'}), 401
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Verify token and get email
        cursor.execute('''
            SELECT customer_email FROM User_Sessions 
            WHERE session_token = %s AND expires_at > NOW()
        ''', (token,))
        
        session = cursor.fetchone()
        if not session:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        user_email = session['customer_email']
        
        # Check if user is admin (hardcoded admin email)
        ADMIN_EMAIL = 'admin@cafefausse.com'
        
        if user_email == ADMIN_EMAIL:
            # Admin: Get all reservations
            cursor.execute('''
                SELECT 
                    r.reservation_id,
                    r.table_number,
                    r.time_slot,
                    r.number_of_guests,
                    COALESCE(c.customer_name, 'Unknown') as customer_name,
                    COALESCE(c.customer_email, 'Unknown') as customer_email
                FROM Reservations r
                LEFT JOIN Customers c ON r.customer_id = c.customer_id
                ORDER BY r.time_slot DESC
                LIMIT 200
            ''')
        else:
            # Regular user: Get only their reservations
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
                WHERE c.customer_email = %s
                ORDER BY r.time_slot DESC
            ''', (user_email,))
        
        reservations = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return jsonify({
            'reservations': [dict(r) for r in reservations],
            'isAdmin': user_email == ADMIN_EMAIL
        }), 200
        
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

@app.route('/api/newsletter/subscribe', methods=['POST'])
def subscribe_newsletter():
    """Subscribe to newsletter"""
    try:
        data = request.get_json()
        print(f"Newsletter subscription request: {data}")
        
        # Validate email
        if 'email' not in data or not data['email']:
            return jsonify({'error': 'Email is required'}), 400
        
        email = data['email'].strip().lower()
        name = data.get('name', '').strip()
        
        # Email validation
        import re
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            return jsonify({'error': 'Invalid email address'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check if customer already exists
        cursor.execute('''
            SELECT customer_id, newsletter_signup FROM Customers 
            WHERE customer_email = %s
        ''', (email,))
        
        customer = cursor.fetchone()
        
        if customer:
            if customer['newsletter_signup']:
                cursor.close()
                conn.close()
                return jsonify({
                    'success': True,
                    'message': 'You are already subscribed to our newsletter!',
                    'alreadySubscribed': True
                }), 200
            else:
                # Update existing customer to subscribe
                cursor.execute('''
                    UPDATE Customers 
                    SET newsletter_signup = TRUE,
                        customer_name = COALESCE(NULLIF(%s, ''), customer_name)
                    WHERE customer_email = %s
                    RETURNING customer_id
                ''', (name, email))
                customer_id = cursor.fetchone()['customer_id']
                print(f"Existing customer {customer_id} subscribed to newsletter")
        else:
            # Create new customer record with newsletter subscription
            cursor.execute('''
                INSERT INTO Customers (customer_name, customer_email, newsletter_signup)
                VALUES (%s, %s, TRUE)
                RETURNING customer_id
            ''', (name if name else 'Newsletter Subscriber', email))
            customer_id = cursor.fetchone()['customer_id']
            print(f"New newsletter subscriber created: {customer_id}")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        # Send welcome email
        email_sent = send_newsletter_welcome_email(email, name if name else None)
        
        response_message = 'Thank you for subscribing to our newsletter!'
        if email_sent:
            response_message += ' A welcome email has been sent to your inbox.'
        
        return jsonify({
            'success': True,
            'message': response_message,
            'emailSent': email_sent
        }), 201
        
    except Exception as e:
        print(f"Newsletter subscription error: {e}")
        return jsonify({'error': 'Failed to process subscription. Please try again.'}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    """Simple email-based login"""
    try:
        data = request.get_json()
        email = data.get('email', '').strip().lower()
        
        if not email:
            return jsonify({'error': 'Email is required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check if customer exists
        cursor.execute('SELECT customer_email FROM Customers WHERE customer_email = %s', (email,))
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'No account found with this email'}), 404
        
        # Generate session token
        token = secrets.token_urlsafe(32)
        expires_at = datetime.now() + timedelta(hours=24)
        
        # Create session
        cursor.execute('''
            INSERT INTO User_Sessions (customer_email, session_token, expires_at)
            VALUES (%s, %s, %s)
        ''', (email, token, expires_at))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'token': token,
            'expires_at': expires_at.isoformat()
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Login failed: {str(e)}'}), 500

@app.route('/api/auth/verify', methods=['POST'])
def verify_session():
    """Verify session token"""
    try:
        data = request.get_json()
        token = data.get('token')
        
        if not token:
            return jsonify({'error': 'Token required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        cursor.execute('''
            SELECT customer_email FROM User_Sessions 
            WHERE session_token = %s AND expires_at > NOW()
        ''', (token,))
        
        session = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if not session:
            return jsonify({'error': 'Invalid or expired token'}), 401
        
        return jsonify({
            'valid': True,
            'email': session['customer_email']
        }), 200
        
    except Exception as e:
        return jsonify({'error': f'Verification failed: {str(e)}'}), 500

@app.route('/api/reservations/<int:reservation_id>', methods=['DELETE'])
def delete_reservation(reservation_id):
    """Delete a reservation"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor(cursor_factory=RealDictCursor)
        
        # Check if reservation exists
        cursor.execute('SELECT reservation_id FROM Reservations WHERE reservation_id = %s', (reservation_id,))
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'Reservation not found'}), 404
        
        # Delete reservation
        cursor.execute('DELETE FROM Reservations WHERE reservation_id = %s', (reservation_id,))
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Reservation deleted successfully'}), 200
        
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    print("=" * 50)
    print("Starting Flask server...")
    print("=" * 50)
    print(f"📊 Database: {DB_CONFIG['database']} at {DB_CONFIG['host']}:{DB_CONFIG['port']}")
    print(f"👤 User: {DB_CONFIG['user']}")
    print(f"📧 Email Server: {app.config['MAIL_SERVER']}:{app.config['MAIL_PORT']}")
    print(f"📧 Email From: {app.config['MAIL_DEFAULT_SENDER']}")
    print("=" * 50)
    app.run(debug=True, host='0.0.0.0', port=5000)