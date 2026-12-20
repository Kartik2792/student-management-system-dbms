# Student Management System (MySQL + Python)

A beginner-friendly, menu-driven DBMS project for managing students, departments, courses, enrollments, and marks.

## Features
- Add, list, search, update, and delete student records
- View departments and courses
- Enroll a student in a course
- Record or update marks for an enrollment
- View student-wise course and marks reports
- Uses MySQL primary keys, foreign keys, unique constraints, joins, and aggregate queries
- Parameterized SQL queries to reduce SQL injection risk

## Technology
- Python 3.10+
- MySQL 8.0+
- `mysql-connector-python`

## Project structure
```text
student-management-system-dbms/
├── app/
│   └── main.py
├── database/
│   ├── 01_create_database_and_tables.sql
│   ├── 02_insert_sample_data.sql
│   └── 03_useful_queries.sql
├── docs/
│   └── er_diagram.mmd
├── screenshots/
│   └── .gitkeep
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 1. Install and prepare MySQL
Install MySQL Server 8.0+ and make sure the MySQL service is running. You can use MySQL Workbench or the MySQL command-line client.

Run the SQL files in this order:
1. `database/01_create_database_and_tables.sql`
2. `database/02_insert_sample_data.sql`

In MySQL Workbench, open each file and click the lightning-bolt Execute button. Alternatively, from a terminal:
```bash
mysql -u root -p < database/01_create_database_and_tables.sql
mysql -u root -p student_management < database/02_insert_sample_data.sql
```

The first SQL file creates the `student_management` database and its tables. The sample data file adds example records.

## 2. Set up Python
Open a terminal in the project folder.

Create and activate a virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate       # macOS/Linux
# .venv\Scripts\activate        # Windows
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## 3. Configure the database connection
Copy `.env.example` to `.env` and update the values to match your local MySQL setup:
```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=student_management
```

On macOS/Linux:
```bash
cp .env.example .env
```
On Windows, copy the file manually and rename it to `.env`.

**Never commit your real `.env` file or database password to GitHub.** The `.gitignore` file excludes it.

## 4. Run the application
```bash
python3 app/main.py
```

Choose an option from the menu. The application connects to the MySQL database configured in `.env`.

## 5. Useful SQL practice
Open `database/03_useful_queries.sql` and run the examples to practice:
- `SELECT`, `WHERE`, `ORDER BY`
- `INNER JOIN` and `LEFT JOIN`
- `GROUP BY` and aggregate functions
- Subqueries and updates

## Database schema
- **Departments**: one department can have many students.
- **Students**: each student belongs to one department.
- **Courses**: stores the courses offered.
- **Enrollments**: resolves the many-to-many relationship between students and courses.
- **Marks**: stores a mark record for an enrollment.

See `docs/er_diagram.mmd` for the Mermaid ER diagram. GitHub can render Mermaid diagrams in Markdown; you can also paste the source into the Mermaid Live Editor to export an image.

## Notes
- The sample records are fictional.
- Marks are stored from 0 to 100.
- A student-course pair can be enrolled only once.
- Deleting a student or course removes related enrollments; marks linked to those enrollments are also removed.
- This is an educational local project, not a production student information system.

## Future improvements
- Add a graphical interface using Flask
- Add login roles for admin and faculty
- Add attendance tracking
- Export reports to CSV or PDF
- Add input validation and automated tests

## Author

Kartik Garg

GitHub: https://github.com/Kartik2792