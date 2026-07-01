import sqlite3
import os
import json
from datetime import datetime
from services.auth_service import get_db_connection

def update_profile(user_id, profile_data):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Update profile_details
    fields = ['full_name', 'gender', 'age', 'state', 'district', 'mandal', 'village', 'address', 'pincode']
    set_clause = ", ".join([f"{f} = ?" for f in fields])
    values = [profile_data.get(f) for f in fields]
    values.append(datetime.now())
    values.append(user_id)
    
    cursor.execute(f'''
        UPDATE profile_details 
        SET {set_clause}, updated_at = ? 
        WHERE user_id = ?
    ''', values)
    
    conn.commit()
    conn.close()
    
    # Recalculate progress after update
    calculate_progress(user_id)
    return True

def update_eligibility(user_id, eligibility_data):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    fields = [
        'annual_family_income', 'occupation', 'caste_category', 'ration_card_type', 
        'aadhaar_linked', 'disability_status', 'is_farmer', 'is_student', 
        'is_working_woman', 'is_senior_citizen', 'land_size'
    ]
    set_clause = ", ".join([f"{f} = ?" for f in fields])
    values = [eligibility_data.get(f) for f in fields]
    values.append(datetime.now())
    values.append(user_id)
    
    cursor.execute(f'''
        UPDATE eligibility_details 
        SET {set_clause}, updated_at = ? 
        WHERE user_id = ?
    ''', values)
    
    conn.commit()
    conn.close()
    
    calculate_progress(user_id)
    return True

def update_conditional_details(user_id, category, details):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    details_json = json.dumps(details)
    
    # Check if exists
    cursor.execute('SELECT id FROM conditional_details WHERE user_id = ? AND category = ?', (user_id, category))
    row = cursor.fetchone()
    
    if row:
        cursor.execute('''
            UPDATE conditional_details SET details_json = ?, updated_at = ?
            WHERE id = ?
        ''', (details_json, datetime.now(), row['id']))
    else:
        cursor.execute('''
            INSERT INTO conditional_details (user_id, category, details_json, updated_at)
            VALUES (?, ?, ?, ?)
        ''', (user_id, category, details_json, datetime.now()))
        
    conn.commit()
    conn.close()
    return True

def calculate_progress(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get profile
    cursor.execute('SELECT * FROM profile_details WHERE user_id = ?', (user_id,))
    profile = dict(cursor.fetchone())
    
    # Get eligibility
    cursor.execute('SELECT * FROM eligibility_details WHERE user_id = ?', (user_id,))
    eligibility = dict(cursor.fetchone())
    
    conn.close()
    
    # Define required fields for 100%
    profile_required = ['full_name', 'gender', 'age', 'state', 'district', 'mandal', 'village', 'address', 'pincode']
    eligibility_required = ['annual_family_income', 'occupation', 'caste_category', 'ration_card_type']
    
    filled = 0
    total = len(profile_required) + len(eligibility_required)
    
    for f in profile_required:
        if profile.get(f): filled += 1
    for f in eligibility_required:
        if eligibility.get(f) is not None: filled += 1
        
    percentage = int((filled / total) * 100)
    is_completed = 1 if percentage >= 80 else 0 # Threshold for completion
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        UPDATE users SET profile_completion_percentage = ?, is_profile_completed = ?, updated_at = ?
        WHERE id = ?
    ''', (percentage, is_completed, datetime.now(), user_id))
    conn.commit()
    conn.close()
    
    return percentage

def get_full_profile(user_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    user = dict(cursor.fetchone())
    
    cursor.execute('SELECT * FROM profile_details WHERE user_id = ?', (user_id,))
    profile = dict(cursor.fetchone())
    
    cursor.execute('SELECT * FROM eligibility_details WHERE user_id = ?', (user_id,))
    eligibility = dict(cursor.fetchone())
    
    cursor.execute('SELECT category, details_json FROM conditional_details WHERE user_id = ?', (user_id,))
    conditionals = {row['category']: json.loads(row['details_json']) for row in cursor.fetchall()}
    
    # Get counts
    cursor.execute('SELECT COUNT(*) as count FROM saved_schemes WHERE user_id = ?', (user_id,))
    saved_count = cursor.fetchone()['count']
    
    # Get recently viewed
    cursor.execute('SELECT scheme_id, scheme_name, viewed_at FROM recently_viewed_schemes WHERE user_id = ? ORDER BY viewed_at DESC LIMIT 5', (user_id,))
    recent_viewed = [dict(row) for row in cursor.fetchall()]

    conn.close()
    
    # Badge logic
    badges = []
    if eligibility.get('is_farmer'): badges.append('Farmer')
    if eligibility.get('is_student'): badges.append('Student')
    if eligibility.get('is_working_woman'): badges.append('Working Woman')
    if eligibility.get('is_senior_citizen'): badges.append('Senior Citizen')
    if eligibility.get('disability_status'): badges.append('Disabled')
    
    return {
        "user": user,
        "profile": profile,
        "eligibility": eligibility,
        "conditionals": conditionals,
        "saved_schemes_count": saved_count,
        "recently_viewed": recent_viewed,
        "badges": badges
    }

def finalize_user_profile(user_id, all_data):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # 1. Update profile_details
    profile_fields = ['full_name', 'gender', 'age', 'state', 'district', 'mandal', 'village', 'address', 'pincode']
    profile_set = ", ".join([f"{f} = ?" for f in profile_fields])
    profile_values = [all_data.get(f) for f in profile_fields]
    profile_values.extend([datetime.now(), user_id])
    
    cursor.execute(f'UPDATE profile_details SET {profile_set}, updated_at = ? WHERE user_id = ?', profile_values)
    
    # 2. Update eligibility_details
    eligibility_fields = [
        'annual_family_income', 'occupation', 'caste_category', 'ration_card_type', 
        'aadhaar_linked', 'disability_status', 'is_farmer', 'is_student', 
        'is_working_woman', 'is_senior_citizen', 'land_size'
    ]
    eligibility_set = ", ".join([f"{f} = ?" for f in eligibility_fields])
    eligibility_values = [all_data.get(f) for f in eligibility_fields]
    eligibility_values.extend([datetime.now(), user_id])
    
    cursor.execute(f'UPDATE eligibility_details SET {eligibility_set}, updated_at = ? WHERE user_id = ?', eligibility_values)
    
    # 3. Force 100% completion in users table
    cursor.execute('''
        UPDATE users 
        SET is_profile_completed = 1, profile_completion_percentage = 100, updated_at = ? 
        WHERE id = ?
    ''', (datetime.now(), user_id))
    
    conn.commit()
    conn.close()
    return True

def add_recently_viewed(user_id, scheme_id, scheme_name):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Remove if already exists (to update timestamp)
    cursor.execute('DELETE FROM recently_viewed_schemes WHERE user_id = ? AND scheme_id = ?', (user_id, scheme_id))
    
    cursor.execute('''
        INSERT INTO recently_viewed_schemes (user_id, scheme_id, scheme_name, viewed_at)
        VALUES (?, ?, ?, ?)
    ''', (user_id, scheme_id, scheme_name, datetime.now()))
    
    conn.commit()
    conn.close()
    return True
