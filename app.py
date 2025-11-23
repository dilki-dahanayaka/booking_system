

import sqlite3
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'a_very_secret_key'

DATABASE = 'database.db'

# --- Database Functions ---
def get_db_connection():
    """Connect to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with tables and default services."""
    conn = get_db_connection()
    with conn:
        # Create services table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS services (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT NOT NULL,
                price REAL NOT NULL
            );
        """)

        # Create bookings table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                service_id INTEGER NOT NULL,
                customer_name TEXT NOT NULL,
                customer_email TEXT NOT NULL,
                booking_date TEXT NOT NULL,
                booking_time TEXT NOT NULL,
                FOREIGN KEY(service_id) REFERENCES services(id)
            );
        """)

        # Default services
        services_data = [
            ("Elegant Haircut", "Expert styling for a fresh and modern look, tailored to your features.", 60.00),
            ("Glamorous Makeup", "Flawless application for special occasions, enhancing your natural beauty.", 85.00),
            ("Relaxing Spa Retreat", "Indulge in a tranquil spa experience designed for ultimate relaxation and rejuvenation.", 120.00),
            ("Manicure & Pedicure", "Pamper your hands and feet with our luxurious nail treatments and vibrant polish.", 75.00),
            ("Facial Rejuvenation", "Deep cleansing and nourishing facials for radiant, healthy skin.", 95.00),
            ("Full Body Massage", "Unwind with a therapeutic full body massage to relieve tension and stress.", 110.00)
        ]

        # Insert services if table is empty
        count = conn.execute("SELECT COUNT(*) FROM services").fetchone()[0]
        if count == 0:
            conn.executemany("INSERT INTO services (name, description, price) VALUES (?, ?, ?)", services_data)

        conn.commit()

# --- Routes ---
@app.route('/')
def index():
    """Homepage showing all services."""
    conn = get_db_connection()
    services = conn.execute("SELECT * FROM services").fetchall()
    conn.close()
    return render_template('index.html', services=services)

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page."""
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        # TODO: Add authentication logic here
        flash(f'Welcome back, {username}!', 'success')
        return redirect(url_for('index'))
    
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    """Signup page."""
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        confirm_password = request.form.get('confirm-password')
        
        # TODO: Add registration logic and validation here
        if password != confirm_password:
            flash('Passwords do not match!', 'error')
            return redirect(url_for('signup'))
        
        flash(f'Account created successfully, {username}! You can now log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html')

@app.route('/book/<int:service_id>', methods=['POST'])
def book(service_id):
    """Handle booking submission."""
    name = request.form['name']
    email = request.form['email']
    date = request.form['date']
    time = request.form['time']

    if not name or not email or not date or not time:
        flash('All fields are required!', 'error')
        return redirect(url_for('index'))

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO bookings (service_id, customer_name, customer_email, booking_date, booking_time) VALUES (?, ?, ?, ?, ?)",
        (service_id, name, email, date, time)
    )
    conn.commit()
    conn.close()
    flash(f'Booking confirmed for {name}!', 'success')
    return redirect(url_for('index'))

# --- Run App ---
if __name__ == '__main__':
    init_db()
    print("Database initialized and services loaded.")
    app.run(debug=True)
