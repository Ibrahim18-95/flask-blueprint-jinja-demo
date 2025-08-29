from flask import Blueprint, render_template, request, redirect, url_for

auth = Blueprint('auth', __name__, template_folder='templates')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get("username")
        password = request.form.get("password")
        if username == "admin" and password == "12345":
            return redirect(url_for('dashboard.home'))
        else:
            return render_template('login.html', error="Invalid credentials")
    return render_template('login.html')
