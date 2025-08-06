import secrets
import string
from datetime import datetime
from werkzeug.security import generate_password_hash
from models import db, User, RegistrationKey

def generate_registration_key():
    """Generate a secure random registration key"""
    return ''.join(secrets.choice(string.ascii_uppercase + string.digits) for _ in range(12))

def initialize_default_data():
    """Initialize default admin user and registration keys if they don't exist"""
    # Check if admin user Linu exists
    linu_user = User.query.filter_by(username='Linu').first()
    if not linu_user:
        # Create default admin user Linu
        linu_user = User(
            username='Linu',
            password_hash=generate_password_hash('Linu'),
            registration_key='ADMIN_DEFAULT',
            is_admin=True
        )
        db.session.add(linu_user)
    
    # Check if we have any registration keys
    key_count = RegistrationKey.query.filter_by(used=False).count()
    if key_count < 5:
        # Generate initial keys
        for _ in range(5):
            new_key = RegistrationKey(key=generate_registration_key())
            db.session.add(new_key)
    
    db.session.commit()

def get_all_users():
    """Get all users from database as dictionary"""
    users = {}
    for user in User.query.all():
        users[user.username] = {
            'password_hash': user.password_hash,
            'created_at': user.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'registration_key': user.registration_key
        }
    return users

def get_admin_users():
    """Get set of admin usernames"""
    return {user.username for user in User.query.filter_by(is_admin=True).all()}

def get_registration_keys():
    """Get registration keys as dictionary"""
    keys = {}
    for key in RegistrationKey.query.all():
        keys[key.key] = {
            'used': key.used,
            'created_at': key.created_at.strftime('%Y-%m-%d %H:%M:%S'),
            'used_by': key.used_by,
            'used_at': key.used_at.strftime('%Y-%m-%d %H:%M:%S') if key.used_at else None
        }
    return keys

def get_unused_registration_keys():
    """Get set of unused registration keys"""
    return {key.key for key in RegistrationKey.query.filter_by(used=False).all()}

def add_user(username, password_hash, registration_key, is_admin=False):
    """Add a new user to database"""
    user = User(
        username=username,
        password_hash=password_hash,
        registration_key=registration_key,
        is_admin=is_admin
    )
    db.session.add(user)
    
    # Mark registration key as used
    key_record = RegistrationKey.query.filter_by(key=registration_key).first()
    if key_record:
        key_record.used = True
        key_record.used_by = username
        key_record.used_at = datetime.utcnow()
    
    db.session.commit()

def delete_user(username):
    """Delete a user from database"""
    user = User.query.filter_by(username=username).first()
    if user:
        db.session.delete(user)
        db.session.commit()
        return True
    return False

def set_admin_status(username, is_admin):
    """Set admin status for a user"""
    user = User.query.filter_by(username=username).first()
    if user:
        user.is_admin = is_admin
        db.session.commit()
        return True
    return False

def update_password(username, new_password_hash):
    """Update user password"""
    user = User.query.filter_by(username=username).first()
    if user:
        user.password_hash = new_password_hash
        db.session.commit()
        return True
    return False

def add_registration_key(key):
    """Add a new registration key"""
    reg_key = RegistrationKey(key=key)
    db.session.add(reg_key)
    db.session.commit()

def remove_registration_key(key):
    """Remove a registration key"""
    reg_key = RegistrationKey.query.filter_by(key=key).first()
    if reg_key:
        db.session.delete(reg_key)
        db.session.commit()
        return True
    return False

def user_exists(username):
    """Check if user exists"""
    return User.query.filter_by(username=username).first() is not None

def get_user_password_hash(username):
    """Get user password hash"""
    user = User.query.filter_by(username=username).first()
    return user.password_hash if user else None

def is_valid_registration_key(key):
    """Check if registration key is valid and unused"""
    reg_key = RegistrationKey.query.filter_by(key=key, used=False).first()
    return reg_key is not None

# Weapons data from the original HTML - EXACT copy from user's code
arme_data = {
    # Pistoale
    "Pistol": { 
        "murdari": 13000, "fixare": 1, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 1, "otel": 1, "arc": 5},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1, "lupa": 2},
        "suppressor": {"fixare": 1, "otel": 1, "cauciuc": 3}
    },
    "Pistol50": { 
        "murdari": 52500, "fixare": 3, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 2, "otel": 1, "arc": 5},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1, "lupa": 2},
        "suppressor": {"fixare": 2, "otel": 1, "cauciuc": 3}
    },
    "Pistol MK2": { 
        "murdari": 32500, "fixare": 3, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 3, "otel": 1, "arc": 5},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1, "lupa": 2},
        "suppressor": {"fixare": 3, "otel": 1, "cauciuc": 3},
        "scope": {"fixare": 1, "otel": 1, "lupa": 2},
        "compensator": {"fixare": 1, "otel": 1}
    },
    "Machine Pistol (Tec)": { 
        "murdari": 97500, "fixare": 5, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 3, "otel": 1, "arc": 5},
        "suppressor": {"fixare": 3, "otel": 1, "cauciuc": 3}
    },
    "Double Action": {"murdari": 130000, "fixare": 9, "cadre": 1, "tevi": 1, "mecanisme": 1},
    "Vintage Pistol": { 
        "murdari": 117000, "fixare": 9, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 1, "otel": 1, "arc": 5},
        "suppressor": {"fixare": 3, "otel": 1, "cauciuc": 3}
    },
    "Ceramic Pistol": { 
        "murdari": 45500, "fixare": 4, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 1, "otel": 1, "arc": 5},
        "suppressor": {"fixare": 3, "otel": 1, "cauciuc": 3}
    },
    "Navy": {"murdari": 195000, "fixare": 15, "cadre": 1, "tevi": 1, "mecanisme": 1},
    "Revolver": {"murdari": 182000, "fixare": 15, "cadre": 1, "tevi": 1, "mecanisme": 1},
    
    # Assault
    "Micro SMG": { 
        "murdari": 39000, "fixare": 3, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 2, "otel": 1, "arc": 5},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1},
        "suppressor": {"fixare": 2, "otel": 1, "cauciuc": 3},
        "scope": {"fixare": 1, "otel": 1}
    },
    "Sawnoff Shotgun": {"murdari": 145000, "fixare": 12, "cadre": 1, "tevi": 1, "mecanisme": 1},
    "Assault Rifle": { 
        "murdari": 58500, "fixare": 7, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 8, "otel": 1, "arc": 8},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1, "lupa": 2},
        "scope": {"fixare": 2, "otel": 1, "bec": 1, "lupa": 2},
        "grip": {"cauciuc": 2}
    },
    "Assault Rifle MK2": { 
        "murdari": 65000, "fixare": 10, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 8, "otel": 1, "arc": 8},
        "flashlight": {"fixare": 1, "otel": 1, "bec": 1, "lupa": 2},
        "scope": {"fixare": 2, "otel": 1, "bec": 1, "lupa": 2},
        "suppressor": {"fixare": 2, "otel": 1, "cauciuc": 3},
        "grip": {"cauciuc": 2},
        "holographic": {"fixare": 2, "otel": 1, "bec": 1, "lupa": 2},
        "largescope": {"fixare": 2, "otel": 1, "bec": 1, "lupa": 2},
        "muzzleflat": {"fixare": 2, "otel": 2},
        "muzzletactical": {"fixare": 2, "otel": 2},
        "muzzleend": {"fixare": 2, "otel": 2},
        "heavymuzzle": {"fixare": 2, "otel": 2},
        "slantedmuzzle": {"fixare": 2, "otel": 2},
        "splitendmuzzle": {"fixare": 2, "otel": 2},
        "heavybarrel": {"fixare": 2, "otel": 2}
    },
    "Compact Rifle": { 
        "murdari": 117000, "fixare": 12, "cadre": 1, "tevi": 1, "mecanisme": 1,
        "extended": {"fixare": 8, "otel": 1, "arc": 8}
    },
    "Gusenberg": {"murdari": 162500, "fixare": 13, "cadre": 1, "tevi": 1, "mecanisme": 1},
    "MG": { 
        "murdari": 390000, "fixare": 15,
        "extended": {"fixare": 5, "otel": 1, "arc": 10},
        "scope": {"fixare": 1, "otel": 1, "lupa": 2}
    }
}