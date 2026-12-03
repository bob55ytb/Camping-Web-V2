from flask import redirect, url_for, render_template, request, session, abort, flash
from app import app
from app.models import get_user_by_email, create_user, verify_password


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


@app.route("/register", methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        firstname = request.form.get('firstname')
        lastname = request.form.get('lastname')
        email = request.form.get('email')
        password = request.form.get('password')

        if firstname and lastname and email and password:
            if get_user_by_email(email):
                flash("Cet email est déjà utilisé.")
                return render_template('register.html')

            create_user(firstname, lastname, email, password)
            flash("Compte créé, vous pouvez vous connecter.")
            return redirect(url_for('login'))

    return render_template('register.html')


@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')

        user = get_user_by_email(email)

        if user and verify_password(user, password):
            session['user'] = {
                "id": user["id"],
                "firstname": user["prenom"],
                "role": user["law"]
            }
            return redirect(url_for('index'))

        flash("Email ou mot de passe incorrect.")

    return render_template('login.html')


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))