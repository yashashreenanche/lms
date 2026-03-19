from app import app
from models import db, User, Book
from werkzeug.security import generate_password_hash
from datetime import datetime

with app.app_context():
    # First, configure the app to use SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///library.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Ensure db is initialized with app
    if 'sqlalchemy' not in app.extensions:
        db.init_app(app)

    # Create all tables
    db.create_all()

    # Seed Admin User
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        new_admin = User(
            username='admin',
            password=generate_password_hash('adminpass'),
            role='admin'
        )
        db.session.add(new_admin)

    # Seed Student User
    student = User.query.filter_by(username='student1').first()
    if not student:
        new_student = User(
            username='student1',
            password=generate_password_hash('studentpass'),
            role='student'
        )
        db.session.add(new_student)

    # Seed Books
    if not Book.query.first():
        books = [
            Book(title='The Great Gatsby', author='F. Scott Fitzgerald', total_copies=5, available_copies=5),
            Book(title='1984', author='George Orwell', total_copies=3, available_copies=3),
            Book(title='To Kill a Mockingbird', author='Harper Lee', total_copies=4, available_copies=4),
            Book(title='Programming Python', author='Mark Lutz', total_copies=2, available_copies=2),
        ]
        db.session.add_all(books)

    db.session.commit()
    print("Database library.db initialized successfully!")
    print("You can log in as 'admin' / 'adminpass' or 'student1' / 'studentpass'")
