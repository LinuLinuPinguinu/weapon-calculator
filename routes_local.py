from flask import render_template, request, redirect, url_for, flash, session, jsonify
from app_local import app
from auth import login_required, admin_required, register_user, authenticate_user, login_user, logout_user, is_logged_in, is_admin
from data import (get_all_users, get_registration_keys, get_admin_users, 
                  get_unused_registration_keys, arme_data, generate_registration_key,
                  delete_user, set_admin_status, update_password, add_registration_key,
                  remove_registration_key)
from datetime import datetime
import json

@app.route('/')
def index():
    if is_logged_in():
        return redirect(url_for('calculator'))
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        success, message = authenticate_user(username, password)
        if success:
            login_user(username)
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('calculator'))
        else:
            flash(message, 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        registration_key = request.form['registration_key']
        
        success, message = register_user(username, password, registration_key)
        if success:
            flash(message, 'success')
            return redirect(url_for('login'))
        else:
            flash(message, 'error')
    
    return render_template('register.html')

@app.route('/get_key')
@admin_required
def get_key():
    unused_keys = get_unused_registration_keys()
    if unused_keys:
        # Convert to list if it's a set, otherwise get first key
        key = list(unused_keys)[0] if isinstance(unused_keys, set) else list(unused_keys.keys())[0]
        return jsonify({'key': key})
    return jsonify({'key': None})

@app.route('/admin/delete_user/<username>', methods=['POST'])
@admin_required
def admin_delete_user(username):
    if delete_user(username):
        flash(f'Utilizatorul {username} a fost șters', 'success')
    else:
        flash(f'Eroare la ștergerea utilizatorului {username}', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/quick_users')
@admin_required
def quick_users():
    """Quick endpoint pentru listarea utilizatorilor în calculator"""
    return jsonify({
        'users': get_all_users(),
        'admin_users': list(get_admin_users())
    })

@app.route('/admin/quick_keys')
@admin_required
def quick_keys():
    """Quick endpoint pentru listarea cheilor în calculator"""
    return jsonify({
        'keys': get_registration_keys()
    })

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('index'))

@app.route('/calculator')
@login_required
def calculator():
    return render_template('calculator.html', arme=list(arme_data.keys()), admin_users=get_admin_users())

@app.route('/admin')
@admin_required
def admin_panel():
    return render_template('admin.html', 
                         users=get_all_users(), 
                         registration_keys=get_registration_keys(),
                         admin_users=get_admin_users())

@app.route('/admin/generate_key', methods=['POST'])
@admin_required
def generate_key():
    key = generate_registration_key()
    add_registration_key(key)
    flash(f'Cheie generată: {key}', 'success')
    return redirect(url_for('admin_panel'))

@app.route('/admin/delete_user/<username>', methods=['POST'])
@admin_required
def delete_user_route(username):
    admin_users = get_admin_users()
    if username not in admin_users:
        if delete_user(username):
            flash(f'Utilizatorul {username} a fost șters', 'success')
        else:
            flash(f'Eroare la ștergerea utilizatorului {username}', 'error')
    else:
        flash('Nu puteți șterge un administrator', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/delete_key/<key>', methods=['POST'])
@admin_required
def delete_key(key):
    if remove_registration_key(key):
        flash(f'Cheia {key} a fost ștearsă', 'success')
    else:
        flash(f'Eroare la ștergerea cheii {key}', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/make_admin/<username>', methods=['POST'])
@admin_required
def make_admin(username):
    if set_admin_status(username, True):
        flash(f'{username} a devenit administrator', 'success')
    else:
        flash(f'Eroare la setarea privilegiilor pentru {username}', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/remove_admin/<username>', methods=['POST'])
@admin_required
def remove_admin(username):
    current_user = session.get('username')
    admin_users = get_admin_users()
    # Prevent removing admin privileges from 'Linu' user and self
    if username != 'Linu' and username != current_user and username in admin_users:
        if set_admin_status(username, False):
            flash(f'Privilegiile de administrator au fost eliminate pentru {username}', 'success')
        else:
            flash(f'Eroare la eliminarea privilegiilor pentru {username}', 'error')
    else:
        flash('Nu puteți elimina privilegiile pentru acest utilizator', 'error')
    return redirect(url_for('admin_panel'))

@app.route('/admin/reset_password/<username>', methods=['POST'])
@admin_required
def reset_password(username):
    new_password = request.form.get('new_password', username)  # Default to username as password
    from werkzeug.security import generate_password_hash
    if update_password(username, generate_password_hash(new_password)):
        flash(f'Parola pentru {username} a fost resetată la: {new_password}', 'success')
    else:
        flash(f'Eroare la resetarea parolei pentru {username}', 'error')
    return redirect(url_for('admin_panel'))