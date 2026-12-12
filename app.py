from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from datetime import date

app = Flask(__name__)
app.secret_key = "replace_with_a_random_secret"

# Configure DB connection (change credentials if needed)
conn = mysql.connector.connect(
    host="localhost",
    user="username",
    password="password",   
    database="tourist_db",
    autocommit=True
)
cursor = conn.cursor(buffered=True)

def get_destinations():
    cursor.execute("SELECT id, name FROM destinations")
    return cursor.fetchall()

def get_packages():
    cursor.execute("""
        SELECT p.id, p.name, d.name, p.price, p.duration_days
        FROM packages p
        LEFT JOIN destinations d ON p.destination_id = d.id
    """)
    return cursor.fetchall()

@app.route('/')
def index():
    cursor.execute("SELECT * FROM tourists")
    tourists = cursor.fetchall()
    return render_template('index.html', tourists=tourists)

@app.route('/add', methods=['POST'])
def add_tourist():
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone') or None
    destination = request.form.get('destination') or None
    travel_date = request.form.get('travel_date') or None

    cursor.execute(
        "INSERT INTO tourists (name, email, phone, destination, travel_date) VALUES (%s,%s,%s,%s,%s)",
        (name, email, phone, destination, travel_date)
    )
    flash("Tourist added successfully.", "success")
    return redirect('/')

@app.route('/delete/<int:id>')
def delete_tourist(id):
    cursor.execute("DELETE FROM tourists WHERE id = %s", (id,))
    flash("Tourist deleted.", "info")
    return redirect('/')

@app.route('/edit/<int:id>')
def edit_tourist(id):
    cursor.execute("SELECT * FROM tourists WHERE id = %s", (id,))
    tourist = cursor.fetchone()
    if not tourist:
        flash("Tourist not found.", "danger")
        return redirect('/')
    return render_template('edit.html', tourist=tourist)

@app.route('/update/<int:id>', methods=['POST'])
def update_tourist(id):
    name = request.form.get('name')
    email = request.form.get('email')
    phone = request.form.get('phone') or None
    destination = request.form.get('destination') or None
    travel_date = request.form.get('travel_date') or None

    cursor.execute(
        "UPDATE tourists SET name=%s, email=%s, phone=%s, destination=%s, travel_date=%s WHERE id=%s",
        (name, email, phone, destination, travel_date, id)
    )
    flash("Tourist updated.", "success")
    return redirect('/')

@app.route('/packages')
def packages():
    cursor.execute("""
        SELECT p.id, p.name, IFNULL(d.name,'-') AS dest, p.price, p.duration_days
        FROM packages p
        LEFT JOIN destinations d ON p.destination_id = d.id
        ORDER BY p.id DESC
    """)
    packages = cursor.fetchall()
    destinations = get_destinations()
    return render_template('packages.html', packages=packages, destinations=destinations)

@app.route('/packages/add', methods=['POST'])
def add_package():
    name = request.form.get('name')
    destination_id = request.form.get('destination_id') or None
    price = request.form.get('price') or 0
    duration = request.form.get('duration') or 1
    desc = request.form.get('description') or None
    cursor.execute(
        "INSERT INTO packages (name, destination_id, price, duration_days, description) VALUES (%s,%s,%s,%s,%s)",
        (name, destination_id, price, duration, desc)
    )
    flash("Package added.", "success")
    return redirect(url_for('packages'))

@app.route('/packages/delete/<int:id>')
def delete_package(id):
    cursor.execute("DELETE FROM packages WHERE id=%s", (id,))
    flash("Package deleted.", "info")
    return redirect(url_for('packages'))

@app.route('/bookings')
def bookings():
    # fetch bookings with tourist and package names
    cursor.execute("""
        SELECT b.id, t.name, p.name, b.booking_date, b.status, b.guests
        FROM bookings b
        JOIN tourists t ON b.tourist_id = t.id
        JOIN packages p ON b.package_id = p.id
        ORDER BY b.id DESC
    """)
    bookings = cursor.fetchall()
    # helper lists for new booking form
    cursor.execute("SELECT id, name FROM tourists")
    tourists = cursor.fetchall()
    cursor.execute("SELECT id, name FROM packages")
    packages = cursor.fetchall()
    return render_template('bookings.html', bookings=bookings, tourists=tourists, packages=packages)

@app.route('/bookings/add', methods=['POST'])
def add_booking():
    tourist_id = request.form.get('tourist_id')
    package_id = request.form.get('package_id')
    booking_date = request.form.get('booking_date') or date.today().isoformat()
    guests = request.form.get('guests') or 1
    cursor.execute(
        "INSERT INTO bookings (tourist_id, package_id, booking_date, status, guests) VALUES (%s,%s,%s,%s,%s)",
        (tourist_id, package_id, booking_date, 'Confirmed', guests)
    )
    flash("Booking added.", "success")
    return redirect(url_for('bookings'))

@app.route('/bookings/delete/<int:id>')
def delete_booking(id):
    cursor.execute("DELETE FROM bookings WHERE id=%s", (id,))
    flash("Booking deleted.", "info")
    return redirect(url_for('bookings'))

@app.route('/destinations/add', methods=['POST'])
def add_destination():
    name = request.form.get('name')
    country = request.form.get('country')
    desc = request.form.get('description') or None
    cursor.execute("INSERT INTO destinations (name, country, description) VALUES (%s,%s,%s)", (name, country, desc))
    flash("Destination added.", "success")
    return redirect(url_for('packages'))

@app.route('/add_package')
def add_package_page():
    destinations = get_destinations()
    return render_template('add_package.html', destinations=destinations)

if __name__ == "__main__":
    app.run(debug=True)
