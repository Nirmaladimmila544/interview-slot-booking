from flask import Flask, render_template, request, redirect, session
from db import cursor, conn

app = Flask(__name__)
app.secret_key = "blueapple_secret"


# ---------------- LOGIN PAGE ----------------
@app.route('/')
def login():
    return render_template("login.html")


# ---------------- LOGIN CHECK ----------------
@app.route('/login', methods=['POST'])
def login_user():

    email = request.form['email']
    password = request.form['password']

    cursor.execute(
        "SELECT * FROM users WHERE email=%s AND password=%s",
        (email, password)
    )

    user = cursor.fetchone()

    if user:
        session['user'] = user['name']
        return redirect('/dashboard')
    else:
        return "Invalid Login"


# ---------------- REGISTER PAGE ----------------
@app.route('/register')
def register():
    return render_template("register.html")


# ---------------- REGISTER USER ----------------
@app.route('/register_user', methods=['POST'])
def register_user():

    name = request.form['name']
    email = request.form['email']
    password = request.form['password']

    cursor.execute(
        "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
        (name, email, password)
    )

    conn.commit()

    return redirect('/')


# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect('/')

    cursor.execute("SELECT * FROM slots")
    slots = cursor.fetchall()

    return render_template("dashboard.html", slots=slots, user=session['user'])


# ---------------- BOOK SLOT ----------------
@app.route('/book/<int:id>')
def book(id):

    if 'user' not in session:
        return redirect('/')

    # Get slot details
    cursor.execute("SELECT * FROM slots WHERE id=%s", (id,))
    slot = cursor.fetchone()

    # Update slot status
    cursor.execute(
        "UPDATE slots SET status='booked' WHERE id=%s",
        (id,)
    )

    conn.commit()

    return render_template(
        "success.html",
        user=session['user'],
        slot=slot
    )


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')


# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(debug=True)