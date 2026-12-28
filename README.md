
# Student Registration System

## Project Overview
The Student Registration System is a web-based application developed using Python and Flask. It allows users to register students and view registered student records.

## Features
- Student registration form
- Student details validation
- Duplicate registration number detection
- View registered students
- SQLite database for permanent data storage
- About page
- User-friendly interface

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure
```text
Student_Registration_System/
│
├── app.py
├── students.db
├── requirements.txt
├── README.md
│
├── templates/
│   ├── index.html
│   ├── result.html
│   ├── students.html
│   └── about.html
│
└── static/
    └── style.css
```

## Installation and Setup

1. Download or clone this repository.
2. Open the project folder in VS Code.
3. Install the required dependency:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
python app.py
```

5. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Database
The application uses SQLite. The `students.db` database and its students table are created automatically when the application starts.

## Developed By
Student Project

## Project Type
Academic Minor Project
