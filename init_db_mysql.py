import pymysql
from app import app, db
from models import User, Category, Student, Book
from werkzeug.security import generate_password_hash
from datetime import datetime

# --- CONFIGURATION (Adjust as needed) ---
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '',
    'db': 'library_db'
}

def create_database():
    try:
        conn = pymysql.connect(host=DB_CONFIG['host'], user=DB_CONFIG['user'], password=DB_CONFIG['password'])
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['db']}")
        conn.close()
        print(f"Database '{DB_CONFIG['db']}' checked/created.")
    except Exception as e:
        print(f"Error creating database: {e}")

def seed_data():
    with app.app_context():
        # Create tables
        db.create_all()
        print("Tables created successfully.")

        # Seed Admin
        if not User.query.filter_by(username='admin').first():
            admin = User(
                username='admin',
                password=generate_password_hash('admin123'),
                role='admin',
                full_name='System Administrator',
                email='admin@libmaster.com'
            )
            db.session.add(admin)
            print("Admin user created: admin / admin123")

        # Seed Categories
        if not Category.query.first():
            categories = ['Programming', 'Fiction', 'Science', 'History', 'Mathematics']
            for cat_name in categories:
                db.session.add(Category(name=cat_name))
            print("Categories seeded.")

        # Seed a Student
        if not User.query.filter_by(username='student').first():
            student_user = User(
                username='student',
                password=generate_password_hash('student123'),
                role='student',
                full_name='John Doe',
                email='john@example.com'
            )
            db.session.add(student_user)
            db.session.flush()

            student_info = Student(
                user_id=student_user.id,
                student_id='S1001',
                department='Computer Science'
            )
            db.session.add(student_info)
            print("Student user created: student / student123")

        # Seed Books
        if not Book.query.first():
            prog_cat = Category.query.filter_by(name='Programming').first()
            books = [
                Book(title='Clean Code', author='Robert C. Martin', category_id=prog_cat.id, total_copies=5, available_copies=5),
                Book(title='The Pragmatic Programmer', author='Andrew Hunt', category_id=prog_cat.id, total_copies=3, available_copies=3),
                Book(title='Python Crash Course', author='Eric Matthes', category_id=prog_cat.id, total_copies=4, available_copies=4),
            ]
            db.session.add_all(books)
            print("Initial books seeded.")

        db.session.commit()
        print("Seeding completed successfully!")

if __name__ == '__main__':
    create_database()
    seed_data()
