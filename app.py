import os
from flask import Flask, render_template, redirect, url_for, session
from models import db, User
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.student import student_bp

def create_app(config_overrides=None):
    app = Flask(__name__)
    
    # Default Configuration
    app.secret_key = os.environ.get('SECRET_KEY', 'dev_secret_key_123')
    
    # MySQL Database Configuration (Default)
    db_user = os.environ.get('DB_USER', 'root')
    db_password = os.environ.get('DB_PASSWORD', '')
    db_host = os.environ.get('DB_HOST', 'localhost')
    db_name = os.environ.get('DB_NAME', 'library_db')
    
    app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{db_user}:{db_password}@{db_host}/{db_name}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Apply overrides if any
    if config_overrides:
        app.config.update(config_overrides)
    
    # Initialize DB
    db.init_app(app)
    
    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(student_bp)
    
    @app.route('/')
    def index():
        if 'user_id' in session:
            if session.get('role') == 'admin':
                return redirect(url_for('admin.dashboard'))
            return redirect(url_for('student.dashboard'))
        return redirect(url_for('auth.login'))

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)