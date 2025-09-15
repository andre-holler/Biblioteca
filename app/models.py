from app import db, login_manager
from flask_login import UserMixin

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String, nullable=False)
    email = db.Column(db.String, unique=True, nullable=False)
    password = db.Column(db.String, nullable=False)
    admin = db.Column(db.Boolean, default=False)

    books_loan = db.relationship("Book_loan", back_populates="user", lazy=True)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name_book = db.Column(db.String)
    author = db.Column(db.String)
    year = db.Column(db.Integer)
    publisher = db.Column(db.String)
    genre = db.Column(db.String)
    quantity = db.Column(db.Integer)
    avaliable = db.Column(db.Integer, nullable=True)

    loans = db.relationship("Book_loan", back_populates="book", lazy=True)

class Book_loan(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    id_user_fk = db.Column(db.Integer, db.ForeignKey("user.id", name="fk_bookloan_user_id"), nullable=False)
    id_book_fk = db.Column(db.Integer, db.ForeignKey("book.id", name="fk_bookloan_book_id"), nullable=False)
    init_loan = db.Column(db.Date)
    expected_finish = db.Column(db.Date)
    finish_loan = db.Column(db.Date, nullable=True)
    status = db.Column(db.Integer, default=0)
    
    user = db.relationship("User", back_populates="books_loan")
    book = db.relationship("Book", back_populates="loans")
