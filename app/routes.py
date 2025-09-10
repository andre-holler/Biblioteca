from app import app, db
from flask import render_template, redirect, url_for, flash
from app.models import User, Book, Book_loan
from app.forms import UserForm, LoginForm, BookForm
from flask_login import login_user, logout_user, current_user

@app.route('/', methods=['GET', 'POST'])
def homepage():

    form = LoginForm()

    if form.validate_on_submit():
        user = LoginForm
        login_user(user, remember=True)

    return render_template('index.html', form=form)

@app.route('/register/', methods=['GET', 'POST'])
def register():

    form = UserForm()

    if form.validate_on_submit:
        user = form.save()
        login_user(user, remember=True)
        return redirect(url_for('homepage'))
    
    return render_template('register.html', form=form)

