# Face Recognition Attendance System

A Python-based attendance system that uses face recognition and student card scanning to mark attendance.

## Features
- Face recognition using student photos
- Student card recognition using OCR
- MySQL database integration for attendance records
- Modern GUI interface

## Prerequisites
- Python 3.8 or higher
- MySQL Server
- Tesseract OCR

## Installation

1. Install Tesseract OCR:
   - Windows: Download and install from https://github.com/UB-Mannheim/tesseract/wiki
   - Add Tesseract to your system PATH

2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Set up MySQL database:
   - Create a new database named 'attendance_system'
   - Update the database credentials in .env file

4. Configure environment variables:
   - Create a .env file in the project root
   - Add your MySQL credentials:
     ```
     DB_HOST=localhost
     DB_USER=your_username
     DB_PASSWORD=your_password
     DB_NAME=attendance_system
     ```

## Project Structure
- `student_pics/`: Contains student photos for face recognition
- `student_cards/`: Contains student card images
- `src/`: Source code files
- `database/`: Database schema and utilities

## Usage
1. Run the main application:
   ```bash
   python src/main.py
   ```

2. Choose between face recognition or card scanning
3. Follow the on-screen instructions

## Note
Make sure you have good lighting conditions for accurate face recognition and card scanning. 