CREATE DATABASE movie_db;
USE movie_db;

CREATE TABLE shows (
    id INT AUTO_INCREMENT PRIMARY KEY,
    movie_name VARCHAR(255),
    show_time VARCHAR(100)
);

INSERT INTO shows (movie_name, show_time) VALUES
('Interstellar', '10:00 AM'),
('Inception', '1:00 PM'),
('Avengers: Endgame', '4:00 PM'),
('Joker', '7:00 PM'),
('Jurassic World', '9:00 PM');

CREATE TABLE seats (
    id INT AUTO_INCREMENT PRIMARY KEY,
    show_id INT,
    seat_number VARCHAR(5),
    is_booked BOOLEAN DEFAULT FALSE,
    FOREIGN KEY (show_id) REFERENCES shows(id)
);

CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    show_id INT,
    name VARCHAR(255),
    seat VARCHAR(5),
    FOREIGN KEY (show_id) REFERENCES shows(id)
);
