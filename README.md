
# Student Information System (Python + SQLite)

## Overview
A simple, menu-driven CLI application to manage student records with full CRUD operations.
Data is persisted in a local SQLite database (`students.db`).

## Features
- Add, view, update, and delete student records
- Unique `roll_no` per student
- Basic input validation and friendly error messages
- No external dependencies (uses Python's built-in `sqlite3`)

## Tech Stack
- Python 3.x
- SQLite (embedded)

## How to Run
```bash
python student_system.py
```

## Sample Menu
```
--- Student Information System ---
1. Add Student
2. View Students
3. Update Student
4. Delete Student
5. Exit
```

## Next Steps (Ideas)
- Search students by name/department
- Export to CSV
- Flask/FastAPI web UI
- Authentication for admin actions
