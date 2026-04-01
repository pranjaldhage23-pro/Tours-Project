from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
# Secure secret key for sessions
app.secret_key = os.environ.get('SECRET_KEY', 'default_secret_key_12345')

# Database configuration
BASE_DIR = os.path.abspath(os.path.dirname(__name__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(BASE_DIR, 'travel.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- Models ---
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    bookings = db.relationship('Booking', backref='user', lazy=True)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(100), nullable=False)
    guests = db.Column(db.Integer, nullable=False)
    arrival_date = db.Column(db.String(50), nullable=False)
    leaving_date = db.Column(db.String(50), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

# --- Routes ---
@app.route('/')
def home():
    # Render the main page
    return render_template('index.html', current_user=session.get('user_email'))

@app.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({'success': False, 'message': 'Missing email or password'}), 400

    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return jsonify({'success': False, 'message': 'Email already exists'}), 400

    # Create new user
    hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
    new_user = User(email=email, password=hashed_pw)
    db.session.add(new_user)
    db.session.commit()

    # Log them in automatically
    session['user_id'] = new_user.id
    session['user_email'] = new_user.email

    return jsonify({'success': True, 'message': 'Account created successfully!'})

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    user = User.query.filter_by(email=email).first()

    if user and check_password_hash(user.password, password):
        session['user_id'] = user.id
        session['user_email'] = user.email
        return jsonify({'success': True, 'message': f'Welcome back, {email}!'})
    else:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/logout', methods=['GET'])
def logout():
    session.pop('user_id', None)
    session.pop('user_email', None)
    return redirect(url_for('home'))

@app.route('/book', methods=['POST'])
def book():
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'You must be logged in to book a trip.'}), 401

    data = request.get_json()
    destination = data.get('destination')
    guests = data.get('guests')
    arrival = data.get('arrival')
    leaving = data.get('leaving')

    if not all([destination, guests, arrival, leaving]):
        return jsonify({'success': False, 'message': 'All fields are required.'}), 400

    new_booking = Booking(
        destination=destination,
        guests=int(guests),
        arrival_date=arrival,
        leaving_date=leaving,
        user_id=session['user_id']
    )
    db.session.add(new_booking)
    db.session.commit()

    return jsonify({'success': True, 'message': 'Booking saved successfully!'})

@app.route('/bookings', methods=['GET'])
def view_bookings():
    if 'user_id' not in session:
        flash("Please log in to view your bookings.", "warning")
        return redirect(url_for('home'))

    user_bookings = Booking.query.filter_by(user_id=session['user_id']).all()
    return render_template('bookings.html', bookings=user_bookings, current_user=session.get('user_email'))

if __name__ == '__main__':
    with app.app_context():
        # Ensure tables are created if run directly
        db.create_all()
    app.run(debug=True, port=5000)
