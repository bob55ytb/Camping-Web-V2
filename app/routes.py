from flask import redirect, url_for, render_template, request, session, abort, flash
from app import app

@app.route('/')
@app.route('/index')
@app.route('/accueil')
def index():
    return render_template('index.html')

@app.route('/planning')
def planning():
    return render_template('planning.html')

@app.route('/reservation')
def reservation():
    return render_template('reservation.html')


@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        firstname = request.form.get('firstname')
        lastname = request.form.get('lastname')

        if firstname and lastname:
            session['user'] = {
                "firstname" : firstname,
                "lastname" : lastname
            }
            return redirect(url_for('index'))
    return render_template('login.html')


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))