from functools import wraps
from flask import session, redirect, url_for, request
from werkzeug.security import generate_password_hash, check_password_hash
from data import (get_admin_users, user_exists, get_user_password_hash, 
                  is_valid_registration_key, add_user)
from datetime import datetime

def is_logged_in():
    return 'user_id' in session

def is_admin():
    if not is_logged_in():
        return False
    username = session.get('username')
    admin_users = get_admin_users()
    return username in admin_users

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_logged_in():
            return redirect(url_for('login', next=request.url))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not is_admin():
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def register_user(username, password, registration_key):
    """Register a new user with a valid registration key"""
    if user_exists(username):
        return False, "Numele de utilizator există deja"
    
    if not is_valid_registration_key(registration_key):
        return False, "Cheie de înregistrare invalidă sau deja folosită"
    
    # Create user
    password_hash = generate_password_hash(password)
    add_user(username, password_hash, registration_key, is_admin=False)
    
    return True, "Cont creat cu succes"

def authenticate_user(username, password):
    """Authenticate user login"""
    if not user_exists(username):
        return False, "Nume de utilizator sau parolă incorectă"
    
    password_hash = get_user_password_hash(username)
    if password_hash and check_password_hash(password_hash, password):
        return True, "Autentificare reușită"
    
    return False, "Nume de utilizator sau parolă incorectă"

def login_user(username):
    """Set user session"""
    session['user_id'] = username
    session['username'] = username
    session['logged_in'] = True

def logout_user():
    """Clear user session"""
    session.clear()
