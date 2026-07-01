import sqlite3
import bcrypt
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database', 'schemes_app.db')

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def register_user(phone, password, role='user'):
    # Validations
    if not phone or len(phone) != 10 or not phone.isdigit():
        return {"error": "Phone number must be exactly 10 digits"}
    
    if not password or len(password) < 6:
        return {"error": "Password must be at least 6 characters long"}

    conn = get_db_connection()
    cursor = conn.cursor()
    
    password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    try:
        cursor.execute('''
            INSERT INTO users (phone, password_hash, role, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (phone, password_hash, role, datetime.now(), datetime.now()))
        user_id = cursor.lastrowid
        
        # Initialize empty profile and eligibility
        cursor.execute('INSERT INTO profile_details (user_id) VALUES (?)', (user_id,))
        cursor.execute('INSERT INTO eligibility_details (user_id) VALUES (?)', (user_id,))
        
        conn.commit()
        return {"status": "success", "user_id": user_id}
    except sqlite3.IntegrityError:
        return {"error": "User with this phone number already exists"}
    except Exception as e:
        return {"error": str(e)}
    finally:
        conn.close()

def login_user(phone, password):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, password_hash, role, is_profile_completed FROM users WHERE phone = ?', (phone,))
    user = cursor.fetchone()
    conn.close()
    
    if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
        return {
            "id": user['id'],
            "role": user['role'],
            "is_profile_completed": bool(user['is_profile_completed'])
        }
    return None

def verify_otp(phone, otp):
    # Simulated OTP verification
    DEMO_OTP = "123456"
    return otp == DEMO_OTP

def get_user_by_id(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT u.*, p.full_name 
        FROM users u 
        LEFT JOIN profile_details p ON u.id = p.user_id 
        WHERE u.id = ?
    ''', (user_id,))
    user = cursor.fetchone()
    conn.close()
    return dict(user) if user else None
