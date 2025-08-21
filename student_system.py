import sqlite3

DB_NAME = "students.db"

# ---------- Database Setup ----------
def init_db():
    """Create table if not exists"""
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            roll_no TEXT UNIQUE NOT NULL,
            department TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

# ---------- CRUD Functions ----------
def add_student():
    name = input("Enter name: ")
    roll_no = input("Enter roll number: ")
    department = input("Enter department: ")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("INSERT INTO students (name, roll_no, department) VALUES (?, ?, ?)",
                (name, roll_no, department))
    conn.commit()
    conn.close()
    print("✅ Student added successfully!")

def view_students():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    rows = cur.fetchall()
    conn.close()

    print("\nID | Name | Roll No | Department")
    print("-"*40)
    for row in rows:
        print(row)

def update_student():
    roll_no = input("Enter roll number of student to update: ")
    new_name = input("Enter new name: ")
    new_dept = input("Enter new department: ")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("UPDATE students SET name=?, department=? WHERE roll_no=?",
                (new_name, new_dept, roll_no))
    conn.commit()
    conn.close()
    print("✅ Student updated successfully!")

def delete_student():
    roll_no = input("Enter roll number of student to delete: ")

    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE roll_no=?", (roll_no,))
    conn.commit()
    conn.close()
    print("✅ Student deleted successfully!")

# ---------- Main Menu ----------
def main():
    init_db()  # ensure DB exists

    while True:
        print("\n--- Student Information System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            update_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
