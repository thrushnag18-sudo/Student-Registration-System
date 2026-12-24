# Student Registration System

## Project Description
A web-based Student Registration System developed using Python Flask, HTML, CSS, JavaScript, and Microsoft SQL Server.

The application allows users to register students, view student records, update student information, and delete student records.

## Technologies Used
- Python
- Flask
- HTML
- CSS
- JavaScript
- Microsoft SQL Server
- pyodbc
- VS Code
- Postman

## Features
- Register new students
- View registered students
- Edit student information
- Delete student records
- Store student information in SQL Server
- Perform CRUD operations using REST APIs

## Project Structure
studentregistration/
- app.py — Flask backend and REST APIs
- db.py — SQL Server database connection
- templates/index.html — Frontend interface
- requirements.txt — Python dependencies
- README.md — Project documentation

## API Endpoints
- GET /students — View all students
- POST /students — Register a student
- PUT /students/{id} — Update a student
- DELETE /students/{id} — Delete a student

## How to Run
1. Install Python and Microsoft SQL Server.
2. Configure the database connection in db.py.
3. Install dependencies using `pip install -r requirements.txt`.
4. Run the application using `python app.py`.
5. Open http://127.0.0.1:5000 in your browser.

## Project Status
Completed and tested CRUD operations.