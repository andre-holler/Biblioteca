from app import app, db
from app.models import User

with app.app_context():
    admin = User(
        username="librarian", 
        email="andreluizholler@gmail.com", 
        password="$2b$12$hHgvAA/mUvpS1G5hC2y.oO1UYGpzWgPuhw/e4OuG0SYWKl2ZPckJS", 
        admin=1
    )

    db.session.add(admin)
    db.session.commit()