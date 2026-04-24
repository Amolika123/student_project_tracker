# Student Project Tracker

A simple web application to track students and their projects, built as a DBMS mini project.

## Tech Stack

- **Frontend:** HTML, CSS
- **Backend:** Python (Flask)
- **Database:** MySQL
- **Templating:** Jinja2

## Features

- View all students in a clean card-based list
- Click on a student to view their full profile and projects
- Add new students with name, email, department, and year
- Add projects to any student with title, description, tech used, status, and start date
- Delete individual projects
- Delete a student (automatically deletes all their projects)

## Database Schema

### students
| Column | Type | Details |
|--------|------|---------|
| id | INT | Primary key, auto increment |
| name | VARCHAR(100) | Not null |
| email | VARCHAR(100) | Unique |
| department | VARCHAR(50) | |
| year | INT | |

### projects
| Column | Type | Details |
|--------|------|---------|
| id | INT | Primary key, auto increment |
| student_id | INT | Foreign key → students(id) |
| title | VARCHAR(150) | Not null |
| description | TEXT | |
| tech_used | VARCHAR(150) | |
| status | ENUM | ongoing / completed / abandoned |
| start_date | DATE | |

## Project Structure

```
student_project_tracker/
├── app.py                  # Flask routes and DB logic
├── .env                    # DB credentials (not pushed to git)
├── .gitignore
├── templates/
│   ├── index.html          # Student list page
│   ├── profile.html        # Student profile + projects
│   ├── add_student.html    # Add student form
│   └── add_project.html    # Add project form
└── static/
    └── style.css
```

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/yourusername/student_project_tracker.git
cd student_project_tracker
```

### 2. Install dependencies
```bash
py -3.11 -m pip install flask mysql-connector-python python-dotenv
```

### 3. Set up the database

Open MySQL Workbench and run:

```sql
CREATE DATABASE student_project_tracker;
USE student_project_tracker;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    department VARCHAR(50),
    year INT
);

CREATE TABLE projects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    title VARCHAR(150) NOT NULL,
    description TEXT,
    tech_used VARCHAR(150),
    status ENUM('ongoing', 'completed', 'abandoned') DEFAULT 'ongoing',
    start_date DATE,
    FOREIGN KEY (student_id) REFERENCES students(id) ON DELETE CASCADE
);
```

### 4. Create a `.env` file in the project root
```
DB_PASSWORD=your_mysql_password
```

### 5. Run the app
```bash
py -3.11 app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## SQL Concepts Used

- `CREATE TABLE` with data types and constraints
- `PRIMARY KEY` and `AUTO_INCREMENT`
- `FOREIGN KEY` with `ON DELETE CASCADE`
- `ENUM` for status field
- `INSERT`, `SELECT`, `DELETE`
- `WHERE` clause for filtering
- `JOIN` (implicit via student_id foreign key)

## Screenshots

> ![alt text](image.png)

---

Made as a DBMS mini project