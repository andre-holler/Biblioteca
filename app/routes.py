from app import app, db
from flask import render_template, redirect, url_for, flash
from app.models import User, Book, Book_loan
from app.forms import UserForm, LoginForm, BookForm, BookEditForm, LoanBookForm
from flask_login import login_user, logout_user, current_user
import datetime

def verify_admin():
    if current_user.admin:
        return redirect(url_for('homepage'))
    else:
        pass


@app.route('/', methods=['GET', 'POST'])
def homepage():

    form = LoginForm()
    loans = Book_loan.query.filter_by(status=0).all()
    today = datetime.date.today()

    for loan in loans:
        if loan.expected_finish < today:
            flash(f'{loan.book.name_book} está atrasado', 'danger')

    if form.validate_on_submit():
        user = form.login()
        login_user(user, remember=True)

    return render_template('index.html', form=form, loans=loans)

@app.route('/logout/')
def logout():
    logout_user()
    return redirect(url_for('homepage'))

@app.route('/register/', methods=['GET', 'POST'])
def register():

    form = UserForm()

    if form.validate_on_submit():
        user = form.save()
        login_user(user, remember=True)
        return redirect(url_for('homepage'))
    
    return render_template('register.html', form=form)


@app.route('/register/book/', methods=['GET', 'POST'])
def add_book():
    verify_admin()

    form = BookForm()

    if form.validate_on_submit():
        form.save()
        flash('Livro adicionado', 'success')
        return redirect(url_for('book_list'))
    
    return render_template('add_book.html', form=form)

@app.route('/book/list/')
def book_list():
    books = Book.query.all()

    return render_template('book_list.html', books=books)

@app.route('/book/edit/<int:id>', methods=['GET', 'POST'])
def edit_book(id):
    verify_admin()
    book = Book.query.get_or_404(id)
    form = BookEditForm()

    can_change = (book.quantity == book.avaliable)

    if form.validate_on_submit():
        book.name_book = form.name_book.data
        book.author = form.author.data
        book.year = form.year.data
        book.publisher = form.publisher.data
        book.genre = form.genre.data

        if can_change:
            book.quantity = form.quantity.data
            book.avaliable = form.quantity.data
        else:
            flash('Para alterar a quantidade não pode ter empréstimos', 'warning')

        db.session.commit()
        flash('Livro alterado', 'success')

        return redirect(url_for('book_list'))
    
    return render_template('edit_book.html', form=form, book=book, can_change=can_change)

@app.route('/book/loan/', methods=['GET', 'POST'])
def loan():
    verify_admin()
    form = LoanBookForm()

    books = Book.query.order_by(Book.name_book).all()
    users = User.query.order_by(User.username).all()

    form.book.choices = [(b.id, b.name_book) for b in books if b.avaliable > 0]
    form.user.choices = [(u.id, u.username) for u in users if u.admin == 0]

    if form.validate_on_submit():
        loan = form.loan()

        selected_book = Book.query.get(loan.id_book_fk)
        selected_book.avaliable -= 1

        flash('Livro emprestado', 'success')
        return redirect(url_for('book_list'))
    
    return render_template('new_loan.html', form=form)

@app.route('/book/loans/list/', methods=['GET', 'POST'])
def loans_list():
    verify_admin()
    loans = Book_loan.query.all()
    today = datetime.date.today()

    return render_template('loans_list.html', loans=loans, today=today)

@app.route('/book/loan/<int:id>/finish/', methods=['GET', 'POST'])
def finish_loan(id):
    loan = Book_loan.query.get(id)
    today = datetime.date.today()
    
    loan.finish_loan = today

    if loan.expected_finish < today:
        loan.status = 2 #entregue atrasado
    else:
        loan.status = 1 #entregue no prazo

    db.session.commit()

    return redirect(url_for('loans_list'))