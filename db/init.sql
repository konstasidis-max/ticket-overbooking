CREATE DATABASE IF NOT EXISTS ticket_overbooking CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE ticket_overbooking;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(120) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) NOT NULL DEFAULT 'USER',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE events (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(30) NOT NULL UNIQUE,
    title VARCHAR(150) NOT NULL,
    base_capacity INT NOT NULL,
    overbooking_percent DECIMAL(5,2) NOT NULL DEFAULT 0.00,
    departure_at DATETIME NOT NULL,
    CONSTRAINT chk_base_capacity CHECK (base_capacity > 0),
    CONSTRAINT chk_overbooking_pct CHECK (overbooking_percent >= 0 AND overbooking_percent <= 100)
);

CREATE TABLE bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    event_id INT NOT NULL,
    seats INT NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'CONFIRMED',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_seats CHECK (seats > 0),
    CONSTRAINT chk_status CHECK (status IN ('CONFIRMED', 'CANCELLED')),
    CONSTRAINT fk_bookings_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE RESTRICT,
    CONSTRAINT fk_bookings_event FOREIGN KEY (event_id) REFERENCES events(id) ON DELETE RESTRICT
);

CREATE INDEX idx_bookings_event_status ON bookings(event_id, status);

CREATE VIEW event_availability AS
SELECT
    e.id AS event_id,
    e.code,
    e.title,
    e.base_capacity,
    e.overbooking_percent,
    CAST(FLOOR(e.base_capacity * (1 + e.overbooking_percent / 100.0)) AS SIGNED) AS max_capacity,
    COALESCE(SUM(CASE WHEN b.status = 'CONFIRMED' THEN b.seats ELSE 0 END), 0) AS booked_seats,
    CAST(FLOOR(e.base_capacity * (1 + e.overbooking_percent / 100.0)) AS SIGNED)
        - COALESCE(SUM(CASE WHEN b.status = 'CONFIRMED' THEN b.seats ELSE 0 END), 0) AS available_seats
FROM events e
LEFT JOIN bookings b ON b.event_id = e.id
GROUP BY e.id, e.code, e.title, e.base_capacity, e.overbooking_percent;