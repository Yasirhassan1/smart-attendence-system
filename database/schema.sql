-- Create database if not exists
CREATE DATABASE IF NOT EXISTS attendance_system;
USE attendance_system;

-- Create students table
CREATE TABLE IF NOT EXISTS students (
    registration_number VARCHAR(10) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create attendance table
CREATE TABLE IF NOT EXISTS attendance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    registration_number VARCHAR(10),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    recognition_method ENUM('face', 'card') NOT NULL,
    FOREIGN KEY (registration_number) REFERENCES students(registration_number)
);

-- Create index on attendance timestamp for faster queries
CREATE INDEX idx_attendance_timestamp ON attendance(timestamp); 