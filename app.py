import os
import logging
from flask import Flask
from werkzeug.middleware.proxy_fix import ProxyFix

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key-change-in-production")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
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
import routes

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
