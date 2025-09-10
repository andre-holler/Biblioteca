from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, IntegerField, SubmitField
from wtforms.validators import DataRequired, EqualTo, Email
from app import db, bcrypt
from app.models import User, Book, Book_loan

class UserForm(FlaskForm):
    username = StringField('Nome Usuário', validators=[DataRequired()])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired()])
    password_confirm = PasswordField('Senha confirmação', validators=[DataRequired(), EqualTo('password')])
    btnSubmit = SubmitField('Enviar')
    
    def save(self):

        password_hash = bcrypt.generate_password_hash(self.password.data.encode('utf-8'))

        user = User(
            username = self.username.data,
            email = self.email.data,
            password = password_hash
        )

        db.session.add(user)
        db.session.commit()
        return user


class BookForm(FlaskForm):
    name_book = StringField('Nome Livro', validators=[DataRequired()])
    author = StringField('Autor', validators=[DataRequired()])
    year = IntegerField('Ano publicação', validators=[DataRequired()])
    quantity = IntegerField('Quantidade', validators=[DataRequired()])
    btnSubmit = SubmitField('Enviar')

    def save(self):
        book = Book(
            name_book = self.name_book.data,
            author = self.author.data,
            year = self.year.data,
            quantity = self.quantity.data
        )

        db.session.add(book)
        db.session.commit()
        return book
    

class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    senha = StringField('Senha', validators=[DataRequired()])
    btnSubmit = SubmitField('Enviar')

    def login(self):
        user = User.query.filter(email=self.email.data)

        if user:
            if bcrypt.check_password_hash(user.senha, self.senha.data):
                return user
        else:
            raise Exception('Usuário e/ou senha incorretos')