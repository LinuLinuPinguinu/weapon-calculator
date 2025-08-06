import os
import logging
from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = "your-secret-key-change-this"  # Schimbați cu o cheie secretă
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Database configuration pentru XAMPP/MySQL
# Configurați username și password pentru MySQL din XAMPP
MYSQL_USER = "root"  # Default XAMPP username
MYSQL_PASSWORD = ""  # Default XAMPP password (goală)
MYSQL_HOST = "localhost"
MYSQL_PORT = "3306"
MYSQL_DATABASE = "weapon_calculator"

app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# Initialize database
from models import db
db.init_app(app)

with app.app_context():
    # Import models to ensure tables are created
    from models import User, RegistrationKey
    db.create_all()
    logging.info("Database tables created")
    
    # Initialize default data
    from data import initialize_default_data
    initialize_default_data()
    logging.info("Default data initialized")

# Import routes after app initialization
import routes_local

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)