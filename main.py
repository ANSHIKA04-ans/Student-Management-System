from tkinter import *
from tkinter import ttk, messagebox
from database import add_student, get_students, delete_student

root = Tk()
root.title("Student Management System")
root.geometry("1100x700")
root.configure(bg="#0F172A")


def load_students():
    for item in tree.get_children():
        tree.delete(item)

    students = get_students()

    for student in students:
        tree.insert("", END, values=student)


def save_student():
    name = name_entry.get().strip()
    course = course_entry.get().strip()
    phone = phone_entry.get().strip()

    if not name or not course or not phone:
        messagebox.showerror(
            "Error",
            "All fields are required!"
        )
        return

    add_student(name, course, phone)

    name_entry.delete(0, END)
    course_entry.delete(0, END)
    phone_entry.delete(0, END)

    load_students()

    messagebox.showinfo(
        "Success",
        "Student added successfully!"
    )


def remove_student():
    selected = tree.focus()

    if not selected:
        messagebox.showerror(
            "Error",
            "Please select a student!"
        )
        return

    data = tree.item(selected)

    student_id = data["values"][0]

    delete_student(student_id)

    load_students()

    messagebox.showinfo(
        "Success",
        "Student deleted successfully!"
    )


# Title
title = Label(
    root,
    text="Student Management System",
    bg="#0F172A",
    fg="white",
    font=("Arial", 24, "bold")
)
title.pack(pady=20)


# Dashboard
dashboard = Frame(
    root,
    bg="#1E293B",
    padx=20,
    pady=15
)
dashboard.pack(pady=10)

dashboard_label = Label(
    dashboard,
    text="Student Records Dashboard",
    bg="#1E293B",
    fg="white",
    font=("Arial", 14, "bold")
)
dashboard_label.pack()


# Form
form_frame = Frame(
    root,
    bg="#1E293B",
    padx=25,
    pady=25
)
form_frame.pack(pady=10)

Label(
    form_frame,
    text="Student Name",
    bg="#1E293B",
    fg="white",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=10)

name_entry = Entry(
    form_frame,
    width=35,
    font=("Arial", 11)
)
name_entry.grid(row=0, column=1)

Label(
    form_frame,
    text="Course",
    bg="#1E293B",
    fg="white",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=10)

course_entry = Entry(
    form_frame,
    width=35,
    font=("Arial", 11)
)
course_entry.grid(row=1, column=1)

Label(
    form_frame,
    text="Phone",
    bg="#1E293B",
    fg="white",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=10)

phone_entry = Entry(
    form_frame,
    width=35,
    font=("Arial", 11)
)
phone_entry.grid(row=2, column=1)

Button(
    form_frame,
    text="Add Student",
    bg="#2563EB",
    fg="white",
    width=20,
    font=("Arial", 11, "bold"),
    command=save_student
).grid(row=3, column=1, pady=10)

Button(
    form_frame,
    text="Delete Selected",
    bg="#DC2626",
    fg="white",
    width=20,
    font=("Arial", 11, "bold"),
    command=remove_student
).grid(row=4, column=1, pady=10)


# Table
table_frame = Frame(root)
table_frame.pack(
    fill=BOTH,
    expand=True,
    padx=20,
    pady=20
)

scrollbar = Scrollbar(table_frame)
scrollbar.pack(side=RIGHT, fill=Y)

tree = ttk.Treeview(
    table_frame,
    columns=("ID", "Name", "Course", "Phone"),
    show="headings",
    yscrollcommand=scrollbar.set
)

scrollbar.config(command=tree.yview)

tree.heading("ID", text="Student ID")
tree.heading("Name", text="Student Name")
tree.heading("Course", text="Course")
tree.heading("Phone", text="Phone")

tree.column("ID", width=100, anchor=CENTER)
tree.column("Name", width=250)
tree.column("Course", width=250)
tree.column("Phone", width=200)

tree.pack(fill=BOTH, expand=True)

load_students()

root.mainloop()
