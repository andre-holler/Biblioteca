from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField
from wtforms.validators import DataRequired, EqualTo, Email

class User(FlaskForm):
    username = StringField('Nome Usuário', validators=[DataRequired()])
    email = EmailField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired()])
    password_confirm = PasswordField('Senha confirmação', validators=[DataRequired()])
    