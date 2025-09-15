from app import app, db
from app.models import User

with app.app_context():
    admin = User(
        username="librarian", 
        email="andreluizholler@gmail.com", 
        password="$2b$12$ve0ebruWQZuG9Gl7z30k/uEuND.fYMDxR7WDYFWMZgtwQmIOjjK3C", 
        admin=1
    )

    db.session.add(admin)
    db.session.commit()