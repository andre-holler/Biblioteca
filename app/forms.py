from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, IntegerField, SubmitField, SelectField
from wtforms.validators import DataRequired, EqualTo, Email
from app import db, bcrypt
from app.models import User, Book, Book_loan
import datetime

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
    publisher = StringField('Editora', validators=[DataRequired()])
    genre = StringField('Gênero literário', validators=[DataRequired()])
    quantity = IntegerField('Quantidade', validators=[DataRequired()])
    btnSubmit = SubmitField('Enviar')

    def save(self):
        book = Book(
            name_book = self.name_book.data,
            author = self.author.data,
            year = self.year.data,
            publisher = self.publisher.data,
            genre = self.genre.data,
            quantity = self.quantity.data,
            avaliable = self.quantity.data
        )

        db.session.add(book)
        db.session.commit()
        return book
    

class LoginForm(FlaskForm):
    email = EmailField('Email', validators=[DataRequired()])
    password = PasswordField('Senha', validators=[DataRequired()])
    btnSubmit = SubmitField('Enviar')

    def login(self):
        user = User.query.filter_by(email=self.email.data).first()

        if user:
            if bcrypt.check_password_hash(user.password, self.password.data):
                return user
        else:
            raise Exception('Usuário e/ou senha incorretos')
        
class BookEditForm(FlaskForm):
    name_book = StringField('Título do Livro', validators=[DataRequired()])
    author = StringField('Autor', validators=[DataRequired()])
    year = IntegerField('Ano de Publicação', validators=[DataRequired()])
    publisher = StringField('Editora', validators=[DataRequired()])
    genre = StringField('Gênero literário', validators=[DataRequired()])
    quantity = IntegerField('Quantidade Total', validators=[DataRequired()])
    btnSubmit = SubmitField('Salvar Alterações')

class LoanBookForm(FlaskForm):
    book = SelectField('Livro', choices=[], coerce=int)
    user = SelectField('Solicitante', choices=[], coerce=int)
    btnSubmit = SubmitField('Emprestar')
    
    def loan(self):
        loan = Book_loan(
            id_user_fk = self.user.data,
            id_book_fk = self.book.data,
            init_loan = datetime.date.today(),
            expected_finish = datetime.date.today()+datetime.timedelta(days=7)
        )

        db.session.add(loan)
        db.session.commit()
        return loan

