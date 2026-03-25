import os
import re
import sqlite3
from datetime import datetime
from functools import wraps

from flask import (Flask, render_template, request,
                   redirect, url_for, flash, session)
from werkzeug.security import generate_password_hash, check_password_hash
from scipy.sparse import hstack

from model_loader import load_model, clean_text, predict_mood
from ai_suggestion import get_ai_suggestion
from database import save_mood, get_last_10, init_db, DB_PATH

# ── App setup ──────────────────────────────────────────────────────────────────
app = Flask(__name__, template_folder='templates', static_folder='static')
app.secret_key = "mh_tracker_secret_2024_xK9#pL"

# ── Load model once at startup ─────────────────────────────────────────────────
model, word_vec, char_vec = load_model()

# ── Initialise DB ──────────────────────────────────────────────────────────────
init_db()


# ── Auth decorator ─────────────────────────────────────────────────────────────
def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'user_id' not in session:
            flash("Please log in to access this page.", "warning")
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated


# ── Auth routes ────────────────────────────────────────────────────────────────
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        email    = request.form['email'].strip()
        password = request.form['password']

        if not username or not email or not password:
            flash("All fields are required.", "danger")
            return render_template('register.html')

        hashed = generate_password_hash(password)
        conn = sqlite3.connect(DB_PATH)
        try:
            conn.execute(
                'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                (username, email, hashed)
            )
            conn.commit()
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash("Username or email already exists.", "danger")
        finally:
            conn.close()

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']

        conn = sqlite3.connect(DB_PATH)
        user = conn.execute(
            'SELECT id, username, password FROM users WHERE username = ?',
            (username,)
        ).fetchone()
        conn.close()

        if user and check_password_hash(user[2], password):
            session['user_id']  = user[0]
            session['username'] = user[1]
            flash(f"Welcome back, {user[1]}! 👋", "success")
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid username or password.", "danger")

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for('login'))


# ── Main routes ────────────────────────────────────────────────────────────────
@app.route('/')
def home():
    return redirect(url_for('dashboard') if 'user_id' in session else url_for('login'))


@app.route('/dashboard')
@login_required
def dashboard():
    return render_template('index.html', username=session['username'])


@app.route('/predict', methods=['POST'])
@login_required
def predict():
    user_input = request.form.get('user_input', '').strip()
    if not user_input:
        flash("Please enter how you're feeling.", "warning")
        return redirect(url_for('dashboard'))

    mood = predict_mood(user_input)

    save_mood(session['user_id'], user_input, mood,
              datetime.now().strftime("%Y-%m-%d %H:%M"))

    tips = get_ai_suggestion(user_input, mood)
    return render_template(
        'result.html',
        mood                = mood,
        user_input          = user_input,
        response_title      = tips.get('title', ''),
        suggestion          = tips['mood_suggestion'],
        relaxation_tips     = tips['relaxation_tip'],
        breathing_exercises = tips['breathing_exercise'],
        motivational_quotes = tips['motivational_quote'],
    )


@app.route('/chart')
@login_required
def chart():
    data   = get_last_10(session['user_id'])   # list of (date, mood)
    dates  = [row[0] for row in data]
    moods  = [row[1] for row in data]

    # Numeric encoding for line chart
    emotion_order = ['Happy','Excited','Motivated','Neutral','Bored','Confused',
                     'Tired','Stressed','Anxious','Lonely','Sad','Angry','Fear','Depressed']
    mood_scores   = [emotion_order.index(m) if m in emotion_order else 0 for m in moods]

    # Frequency for bar chart
    mood_freq   = {}
    for m in moods:
        mood_freq[m] = mood_freq.get(m, 0) + 1
    mood_labels = list(mood_freq.keys())
    mood_values = list(mood_freq.values())

    return render_template(
        'chart.html',
        dates       = dates,
        moods       = moods,
        mood_scores = mood_scores,
        mood_labels = mood_labels,
        mood_values = mood_values,
    )


if __name__ == '__main__':
    app.run(debug=True)
