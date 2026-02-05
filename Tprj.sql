-- Create database
CREATE DATABASE IF NOT EXISTS tourist_db;
USE tourist_db;

-- Tourists table (existing)
CREATE TABLE IF NOT EXISTS tourists (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL,
  email VARCHAR(100) NOT NULL,
  phone VARCHAR(15),
  destination VARCHAR(100),
  travel_date DATE
);

-- Destinations table
CREATE TABLE IF NOT EXISTS destinations (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(150) NOT NULL,
  country VARCHAR(100),
  description TEXT
);

-- Packages table (linked to destinations)
CREATE TABLE IF NOT EXISTS packages (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(150) NOT NULL,
  destination_id INT,
  price DECIMAL(10,2) DEFAULT 0,
  duration_days INT DEFAULT 1,
  description TEXT,
  FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE SET NULL
);

-- Bookings table (links tourist -> package)
CREATE TABLE IF NOT EXISTS bookings (
  id INT AUTO_INCREMENT PRIMARY KEY,
  tourist_id INT NOT NULL,
  package_id INT NOT NULL,
  booking_date DATE NOT NULL,
  status VARCHAR(30) DEFAULT 'Pending',
  guests INT DEFAULT 1,
  FOREIGN KEY (tourist_id) REFERENCES tourists(id) ON DELETE CASCADE,
  FOREIGN KEY (package_id) REFERENCES packages(id) ON DELETE CASCADE
);

-- Payments table (optional)
CREATE TABLE IF NOT EXISTS payments (
  id INT AUTO_INCREMENT PRIMARY KEY,
  booking_id INT NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  payment_date DATE NOT NULL,
  method VARCHAR(50),
  FOREIGN KEY (booking_id) REFERENCES bookings(id) ON DELETE CASCADE
);

-- Sample seed data (optional)
INSERT INTO destinations (name, country, description) VALUES
('Goa', 'India', 'Coastal beaches and nightlife'),
('Manali', 'India', 'Hills and adventure');

INSERT INTO packages (name, destination_id, price, duration_days, description) VALUES
('Goa Beach Escape', 1, 12000.00, 3, 'Relaxing 3-day beach package'),
('Manali Adventure', 2, 18000.00, 4, 'Trekking and sightseeing');

INSERT INTO tourists (name, email, phone, destination, travel_date) VALUES
('Amita', 'amita12324@gmail.com', '9047417617', 'Goa', '2025-12-25');
