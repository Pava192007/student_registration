import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# DB Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="student_registration"
)
cursor = db.cursor()

# ---------------- FUNCTIONS ---------------- #

def get_courses():
    cursor.execute("SELECT course_name FROM courses")
    return [row[0] for row in cursor.fetchall()]

def add_student():
    name = name_entry.get()
    email = email_entry.get()
    dept = dept_entry.get()
    course = course_combo.get()

    if not name or not email or not dept or not course:
        messagebox.showwarning("Error", "Fill all fields")
        return

    sql = "INSERT INTO students(name,email,department,course) VALUES (%s,%s,%s,%s)"
    cursor.execute(sql, (name, email, dept, course))
    db.commit()

    messagebox.showinfo("Success", "Student Added")
    show_students()
    clear_fields()

def delete_student():
    sid = id_entry.get()
    cursor.execute("DELETE FROM students WHERE student_id=%s", (sid,))
    db.commit()
    messagebox.showinfo("Deleted", "Student Deleted")
    show_students()

def update_student():
    sid = id_entry.get()
    cursor.execute("""UPDATE students 
                      SET name=%s, email=%s, department=%s, course=%s 
                      WHERE student_id=%s""",
                   (name_entry.get(), email_entry.get(),
                    dept_entry.get(), course_combo.get(), sid))
    db.commit()
    messagebox.showinfo("Updated", "Student Updated")
    show_students()

def show_students():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT * FROM students")
    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def search_student():
    value = search_entry.get()

    for row in tree.get_children():
        tree.delete(row)

    sql = "SELECT * FROM students WHERE student_id=%s OR name LIKE %s"
    cursor.execute(sql, (value, "%" + value + "%"))

    for row in cursor.fetchall():
        tree.insert("", tk.END, values=row)

def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    course_combo.set("")

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("Student Management System")
root.geometry("900x600")
root.configure(bg="#0f172a")

# Title
tk.Label(root, text="Student Management System",
         font=("Segoe UI", 22, "bold"),
         bg="#0f172a", fg="white").pack(pady=15)

# 🔍 SEARCH BAR (NOW BELOW TITLE)
search_frame = tk.Frame(root, bg="#0f172a")
search_frame.pack(pady=5)

tk.Label(search_frame, text="Search (ID / Name):",
         font=("Segoe UI", 12, "bold"),
         bg="#0f172a", fg="white").grid(row=0, column=0, padx=5)

search_entry = tk.Entry(search_frame, font=("Segoe UI", 12), width=25)
search_entry.grid(row=0, column=1, padx=10)

tk.Button(search_frame, text="Search",
          font=("Segoe UI", 11, "bold"),
          bg="#6366f1", fg="white",
          command=search_student).grid(row=0, column=2, padx=5)

tk.Button(search_frame, text="Show All",
          font=("Segoe UI", 11, "bold"),
          bg="#10b981", fg="white",
          command=show_students).grid(row=0, column=3, padx=5)

# Form Frame
form = tk.Frame(root, bg="#1e293b", padx=20, pady=20)
form.pack(pady=10)

def create_field(label):
    tk.Label(form, text=label,
             font=("Segoe UI", 12, "bold"),
             bg="#1e293b", fg="#e2e8f0").pack(anchor="w", pady=3)

    entry = tk.Entry(form,
                     font=("Segoe UI", 12),
                     bg="#334155", fg="white",
                     insertbackground="white",
                     relief="flat",
                     width=30)

    entry.pack(pady=5, ipady=6)
    return entry

id_entry = create_field("Student ID")
name_entry = create_field("Name")
email_entry = create_field("Email")
dept_entry = create_field("Department")

# Dropdown
tk.Label(form, text="Course",
         font=("Segoe UI", 12, "bold"),
         bg="#1e293b", fg="#e2e8f0").pack(anchor="w", pady=3)

course_combo = ttk.Combobox(form,
                            values=get_courses(),
                            font=("Segoe UI", 12),
                            state="readonly",
                            width=28)
course_combo.pack(pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#0f172a")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add", bg="#22c55e", fg="white",
          font=("Segoe UI", 12, "bold"),
          command=add_student).grid(row=0, column=0, padx=10)

tk.Button(btn_frame, text="Update", bg="#f59e0b", fg="white",
          font=("Segoe UI", 12, "bold"),
          command=update_student).grid(row=0, column=1, padx=10)

tk.Button(btn_frame, text="Delete", bg="#ef4444", fg="white",
          font=("Segoe UI", 12, "bold"),
          command=delete_student).grid(row=0, column=2, padx=10)

# Table
table_frame = tk.Frame(root)
table_frame.pack(fill="both", expand=True, padx=20, pady=10)

columns = ("ID", "Name", "Email", "Department", "Course")
tree = ttk.Treeview(table_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=140, anchor="center")

tree.pack(fill="both", expand=True)

root.mainloop()
