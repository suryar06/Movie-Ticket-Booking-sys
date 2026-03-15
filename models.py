from db import get_db_connection

def get_shows():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM shows")
    return cursor.fetchall()

def get_seats(show_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT seat_number, is_booked FROM seats WHERE show_id = %s", (show_id,))
    return cursor.fetchall()

def book_ticket(show_id, name, selected_seats):
    conn = get_db_connection()
    cursor = conn.cursor()

    for seat in selected_seats:
        cursor.execute( "INSERT INTO bookings (show_id, name, seat) VALUES (%s, %s, %s)",
                       (show_id, name, seat))
        cursor.execute("UPDATE seats SET is_booked = TRUE WHERE show_id = %s AND seat_number = %s",
                       (show_id, seat))

    conn.commit()
    conn.close()
