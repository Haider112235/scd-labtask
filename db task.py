import pyodbc
import tkinter as tk

conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=NEW-5CD7112ZFC\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)

cursor = conn.cursor()
print("Connected to SQL Server Successfully!")

cursor.execute("""
IF OBJECT_ID('students', 'U') IS NULL
BEGIN
    CREATE TABLE students(
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(50),
        age INT,
        grade NVARCHAR(10)
    )
END
""")
 
conn.commit()
print("Table 'students' checked/created successfully!")
def add_student():
    name = entry_name.get()
    age = entry_age.get()
    grade = entry_grade.get()

    if name == "" or age == "" or grade == "":
        print("Error", "Please fill all fields!")
        return

    try:
        cursor.execute("""
            INSERT INTO students (name, age, grade)
            VALUES (?, ?, ?)
        """, (name, age, grade))

        conn.commit()

        print("Success", "Student Added Successfully!")

        entry_name.delete(0, tk.END)
        entry_age.delete(0, tk.END)
        entry_grade.delete(0, tk.END)

    except Exception as e:
        print("Database Error", str(e))


def show_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    win = tk.Toplevel(root)
    win.title("All Students")
    win.geometry("400x300")

    text_area = tk.Text(win, width=50, height=20)
    text_area.pack()

    for row in rows:
        text_area.insert(tk.END, f"ID: {row.id} | Name: {row.name} | Age: {row.age} | Grade: {row.grade}\n")



# ---------------- GUI WINDOW ----------------
root = tk.Tk()
root.title("Student Entry Form")
root.geometry("350x250")

# Labels & Inputs
label_name = tk.Label(root, text="Student Name:")
label_name.pack()
entry_name = tk.Entry(root, width=30)
entry_name.pack()

label_age = tk.Label(root, text="Age:")
label_age.pack()
entry_age = tk.Entry(root, width=30)
entry_age.pack()

label_grade = tk.Label(root, text="Grade:")
label_grade.pack()
entry_grade = tk.Entry(root, width=30)
entry_grade.pack()

# Button
btn_add = tk.Button(root, text="Add Student to Database", command=add_student)
btn_add.pack(pady=15)
tk.Button(root, text="Show Entered Students", command=show_students).pack(pady=10)


root.mainloop()