import os
from app import create_app
from models import db, User
from werkzeug.security import check_password_hash

def check_db():
    db_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'demo_library.db')
    print(f"Checking database at: {db_path}")
    
    app = create_app({
        'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False
    })
    
    with app.app_context():
        user = User.query.filter_by(username='admin').first()
        if user:
            print(f"User 'admin' found.")
            print(f"Hashed Password: {user.password}")
            is_correct = check_password_hash(user.password, 'admin123')
            print(f"Password 'admin123' is correct: {is_correct}")
        else:
            print("User 'admin' NOT found!")

if __name__ == '__main__':
    check_db()
