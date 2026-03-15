from flask import Flask, render_template, request, redirect, url_for, flash,session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "cineverse_secret_key"

# 🎬 Example movie list
movies = [
  
    {"id": 1, "title": "Anabelle", "poster": "images/anabelle.jpg", "duration": "3h 0m"},
    {"id": 2, "title": "Stranger Things", "poster": "images/stranger things.jpg", "duration": "2h 5m"},
    {"id": 3, "title": "Inception", "poster": "images/inception.jpg", "duration": "2h 46m"},
    {"id": 4, "title": "IT", "poster": "images/it.jpg", "duration": "2h 15m"},
    {"id": 5, "title": "Avatar: The Way of Water", "poster": "images/avatar.jpg", "duration": "3h 12m"}
]


DB_NAME = 'cineverse.db'


# 🧩 Create database if missing
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        c = conn.cursor()
        c.execute('''CREATE TABLE bookings (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        name TEXT,
                        email TEXT,
                        movie_title TEXT,
                        date TEXT,
                        showtime TEXT,
                        seats TEXT
                    )''')
        conn.commit()
        conn.close()
        print("✅ Database created successfully")


# 🏠 Home page
@app.route('/')
def index():
    return render_template('index.html', movies=movies)


# 🎟 Booking page
@app.route('/book/<int:movie_id>')
def book(movie_id):
    movie = next((m for m in movies if m['id'] == movie_id), None)
    return render_template('booking.html', movie=movie)


# ✅ Confirm booking
@app.route('/confirm_booking', methods=['POST'])
def confirm_booking():
    name = request.form['name']
    email = request.form['email']
    date = request.form['date']
    showtime = request.form['showtime']
    seats = request.form['seats']
    movie_title = request.form['movie_title']

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("INSERT INTO bookings (name, email, movie_title, date, showtime, seats) VALUES (?, ?, ?, ?, ?, ?)",
              (name, email, movie_title, date, showtime, seats))
    conn.commit()
    conn.close()

    return render_template('success.html',name=name, email=email, date=date,showtime=showtime, seats=seats, movie_title=movie_title)

# 🔐 Admin login
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "AK123":
            session['admin_logged_in'] = True
            return redirect(url_for('admin_dashboard'))
        else:
            return render_template('admin_login.html', error="Invalid credentials ❌")

    return render_template('admin_login.html')


# 📊 Admin Dashboard
@app.route('/admin_dashboard')
def admin_dashboard():
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))

    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute("SELECT * FROM bookings")
    bookings = c.fetchall()
    conn.close()

    return render_template('admin_dashboard.html', bookings=bookings)

@app.route('/delete_booking/<int:id>', methods=['POST'])
def delete_booking(id):
    conn = sqlite3.connect('cineverse.db')
    c = conn.cursor()
    c.execute("DELETE FROM bookings WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    flash("Booking deleted successfully!", "success")
    return redirect(url_for('admin_dashboard'))

# 🚪 Admin logout
@app.route('/logout')
def logout():
    session.pop('admin_logged_in', None)
    return redirect(url_for('admin_login'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
