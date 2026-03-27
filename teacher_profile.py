from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from mysql.connector import Error

# ---------------- DB CONFIG ----------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "diya7067",
    "database": "face_recoginition"
}

def connect_db():
    return mysql.connector.connect(**DB_CONFIG)

class TeacherProfile:
    def __init__(self, root, teacher_email):
        self.root = root
        self.root.title("Teacher Profile")
        self.root.geometry("1530x890+0+0")
        self.root.configure(bg="#f5f5f5")
        self.teacher_email = teacher_email

        # Main Frame
        main_frame = Frame(self.root, bg="white", padx=30, pady=30)
        main_frame.place(relx=0.5, rely=0.5, anchor=CENTER, width=580, height=650)

        # Title
        Label(main_frame, text="Teacher Profile", font=("Arial", 24, "bold"), bg="white", fg="#1976D2").pack(pady=20)

        # Name
        Label(main_frame, text="Name", font=("Arial", 14), bg="white").pack(anchor="w", pady=(10,0))
        self.name_var = StringVar()
        self.name_entry = Entry(main_frame, textvariable=self.name_var, font=("Arial", 14), bd=2, relief=GROOVE)
        self.name_entry.pack(fill="x", pady=5)

        # Email (readonly)
        Label(main_frame, text="Email", font=("Arial", 14), bg="white").pack(anchor="w", pady=(10,0))
        self.email_var = StringVar()
        self.email_entry = Entry(main_frame, textvariable=self.email_var, font=("Arial", 14), bd=2, relief=GROOVE, state="readonly")
        self.email_entry.pack(fill="x", pady=5)

        # Profile Photo
        

        # Buttons
        btn_frame = Frame(main_frame, bg="white")
        btn_frame.pack(fill="x", pady=20)

        update_btn = Button(btn_frame, text="Update Name", bg="#43A047", fg="black", font=("Arial", 14, "bold"),
                            activebackground="#388E3C", activeforeground="white", command=self.update_name)
        update_btn.pack(fill="x", pady=10)

        close_btn = Button(btn_frame, text="Close", bg="#E53935", fg="black", font=("Arial", 14, "bold"),
                           activebackground="#D32F2F", activeforeground="white", command=self.root.destroy)
        close_btn.pack(fill="x", pady=10)

        # Load teacher data
        self.load_teacher()

    def load_teacher(self):
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT name, email FROM teachers WHERE email=%s", (self.teacher_email,))
            row = cursor.fetchone()
            cursor.close()
            conn.close()
        except Error as e:
            messagebox.showerror("DB Error", f"Failed to fetch profile:\n{e}")
            return

        if row:
            name, email = row
            self.name_var.set(name)
            self.email_var.set(email)
        else:
            messagebox.showerror("Error", "Teacher not found!")

    def update_name(self):
        new_name = self.name_var.get().strip()
        if not new_name:
            messagebox.showwarning("Validation", "Name cannot be empty")
            return

        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("UPDATE teachers SET name=%s WHERE email=%s", (new_name, self.teacher_email))
            conn.commit()
            cursor.close()
            conn.close()
        except Error as e:
            messagebox.showerror("DB Error", f"Failed to update profile:\n{e}")
            return

        messagebox.showinfo("Success", "Name updated successfully!")

# ---------- Run ----------
