import os
from app import create_app
from models import db, User, Category, Student, Book, Transaction, Fine
from werkzeug.security import generate_password_hash

def start_demo():
    # Use absolute path to avoid ambiguity
    db_path = os.path.join(os.path.abspath(os.path.dirname(__file__)), 'demo_library.db')
    
    if os.path.exists(db_path) and os.environ.get('WERKZEUG_RUN_MAIN') != 'true':
        try:
            os.remove(db_path)
            print(f"Removed old demo database at {db_path}")
        except PermissionError:
            print("Database file is locked, skipping removal.")

    app = create_app({
        'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}',
        'SQLALCHEMY_TRACK_MODIFICATIONS': False
    })
    
    with app.app_context():
        db.create_all()
        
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
            
            # Seed Categories
            categories = ['Programming', 'Fiction', 'Science']
            for cat_name in categories:
                db.session.add(Category(name=cat_name))
            db.session.commit()
            
            # Seed Books
            prog_cat = Category.query.filter_by(name='Programming').first()
            books = [
                Book(title='Clean Code', author='Robert C. Martin', category_id=prog_cat.id),
                Book(title='The Pragmatic Programmer', author='Andrew Hunt', category_id=prog_cat.id)
            ]
            db.session.add_all(books)
            
            # Seed Student
            student_user = User(
                username='student',
                password=generate_password_hash('student123'),
                role='student',
                full_name='John Doe',
                email='john@example.com'
            )
            db.session.add(student_user)
            db.session.flush()
            
            db.session.add(Student(user_id=student_user.id, student_id='S1001', department='CS'))
            
            # Seed an overdue transaction with a fine
            from datetime import timedelta, datetime
            overdue_date = datetime.utcnow() - timedelta(days=5)
            t_overdue = Transaction(
                book_id=books[0].id, 
                user_id=student_user.id, 
                status='overdue', 
                issue_date=datetime.utcnow() - timedelta(days=20),
                due_date=overdue_date,
                return_date=datetime.utcnow()
            )
            db.session.add(t_overdue)
            db.session.flush()

            db.session.add(Fine(transaction_id=t_overdue.id, amount=10.0, paid=False))
            
            db.session.commit()
            print("Demo database initialized with SQLite.")
            print("-" * 30)
            print("LOGIN CREDENTIALS:")
            print("  ADMIN:   admin / admin123")
            print("  STUDENT: student / student123")
            print("-" * 30)

    app.run(debug=True, port=5001)

if __name__ == '__main__':
    start_demo()
