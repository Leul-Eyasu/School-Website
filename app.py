from flask import Flask, render_template, request, redirect, url_for, flash, session
import os
from dotenv import load_dotenv
import sqlite3
from datetime import datetime
from functools import wraps

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY')

# Admin credentials are supplied through the local .env file.
ADMIN_USERNAME = os.getenv('ADMIN_USERNAME')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD')

# ── School information dictionary ─────────────────────────────────────────────
SCHOOL_INFO = {
    'name':             'Higa Model Boarding School',
    'tagline':          'Nurturing young minds with excellence, discipline, and integrity.',
    'established':      2009,
    'phone_main':       '+251 9xx xxx xxx',
    'phone_admissions': '+251 9xx xxx xxx',
    'email_main':       'higamodelboardingschool@gmail.com',
    'email_admissions': 'admissions@higamodelschool.ac.ug',
    'office_hours':     'Mon – Fri: 8:00 AM – 5:00 PM',
    'saturday_hours':   'Saturday: 9:00 AM – 1:00 PM',
    'facebook':         '#',
    'twitter':          '#',
    'instagram':        '#',
    'telegram':          '#',
}

# ── Auth helpers ──────────────────────────────────────────────────────────────

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get('admin_logged_in'):
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated

# ── Database helpers ──────────────────────────────────────────────────────────

def get_db():
    db = sqlite3.connect(os.path.join(app.root_path, 'school.db'))
    db.row_factory = sqlite3.Row
    return db

def init_db():
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS registrations (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name    TEXT NOT NULL,
            dob             TEXT NOT NULL,
            gender          TEXT NOT NULL,
            parent_name     TEXT NOT NULL,
            contact_phone   TEXT NOT NULL,
            contact_email   TEXT NOT NULL,
            previous_school TEXT,
            school_type     TEXT NOT NULL,
            submitted_at    TEXT NOT NULL,
            status          TEXT DEFAULT 'pending'
        )
    ''')
    db.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            name         TEXT NOT NULL,
            email        TEXT NOT NULL,
            phone        TEXT,
            subject      TEXT NOT NULL,
            message      TEXT NOT NULL,
            submitted_at TEXT NOT NULL
        )
    ''')
    db.commit()
    db.close()

# ── Public routes ─────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html', school=SCHOOL_INFO)

@app.route('/about')
def about():
    return render_template('about.html', school=SCHOOL_INFO)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        student_name    = request.form.get('student_name')
        dob             = request.form.get('dob')
        gender          = request.form.get('gender')
        parent_name     = request.form.get('parent_name')
        contact_phone   = request.form.get('contact_phone')
        contact_email   = request.form.get('contact_email')
        previous_school = request.form.get('previous_school', '')
        school_type     = request.form.get('school_type')

        db = get_db()
        db.execute('''
            INSERT INTO registrations
            (student_name, dob, gender, parent_name, contact_phone, contact_email,
             previous_school, school_type, submitted_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (student_name, dob, gender, parent_name, contact_phone, contact_email,
              previous_school, school_type, datetime.now().isoformat()))
        db.commit()
        db.close()

        flash('success')
        return redirect(url_for('register'))

    return render_template('register.html', school=SCHOOL_INFO)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name    = request.form.get('name')
        email   = request.form.get('email')
        phone   = request.form.get('phone', '')
        subject = request.form.get('subject')
        message = request.form.get('message')

        db = get_db()
        db.execute('''
            INSERT INTO contacts (name, email, phone, subject, message, submitted_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (name, email, phone, subject, message, datetime.now().isoformat()))
        db.commit()
        db.close()

        flash('contact_success')
        return redirect(url_for('contact'))

    return render_template('contact.html', school=SCHOOL_INFO)

@app.route('/events')
def events():
    return render_template('events.html', school=SCHOOL_INFO)

@app.route('/students')
def students():
    return render_template('students.html', school=SCHOOL_INFO)


# ── Admin routes ──────────────────────────────────────────────────────────────

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if ADMIN_USERNAME and ADMIN_PASSWORD and username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session['admin_logged_in'] = True
            return redirect(url_for('admin'))
        else:
            error = 'Incorrect username or password.'
    return render_template('admin_login.html', school=SCHOOL_INFO, error=error)

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    return redirect(url_for('admin_login'))

@app.route('/admin')
@login_required
def admin():
    db = get_db()
    registrations = db.execute('SELECT * FROM registrations ORDER BY submitted_at DESC').fetchall()
    contacts      = db.execute('SELECT * FROM contacts ORDER BY submitted_at DESC').fetchall()
    db.close()
    return render_template('admin.html', registrations=registrations, contacts=contacts, school=SCHOOL_INFO)


if __name__ == '__main__':
    init_db()
    app.run(debug=os.getenv('FLASK_DEBUG') == '1')




