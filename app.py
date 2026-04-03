from flask import Flask, render_template, request, redirect
import sqlite3
from datetime import datetime, timedelta

app = Flask(__name__)

# ========= DATABASE INIT =========
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS clients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            admission_date TEXT,
            membership_months INTEGER,
            expiry_date TEXT
        )
    ''')

    conn.commit()
    conn.close()

# ========= EXPIRY CALC =========
def calculate_expiry(admission_date, months):
    date_obj = datetime.strptime(admission_date, "%Y-%m-%d")
    expiry_date = date_obj + timedelta(days=30 * int(months))
    return expiry_date.strftime("%Y-%m-%d")

# ========= HOME =========
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("SELECT * FROM clients")
    clients = c.fetchall()

    conn.close()
    return render_template('index.html', clients=clients)

# ========= ADD CLIENT =========
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    admission_date = request.form['date']
    months = request.form['months']

    expiry = calculate_expiry(admission_date, months)

    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute('''
        INSERT INTO clients (name, admission_date, membership_months, expiry_date)
        VALUES (?, ?, ?, ?)
    ''', (name, admission_date, months, expiry))

    conn.commit()
    conn.close()

    return redirect('/')

# ========= DELETE =========
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    c = conn.cursor()

    c.execute("DELETE FROM clients WHERE id=?", (id,))

    conn.commit()
    conn.close()

    return redirect('/')

# ========= RUN =========
if __name__ == '__main__':
    init_db()   # ⚠️ yaha call ho raha hai
    app.run(debug=True)