from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from mysql.connector import Error
from main import Face_Recognition_system

# ---------------- DB CONFIG ----------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "diya7067",
    "database": "face_recoginition"
}


def connect_db():
    return mysql.connector.connect(**DB_CONFIG)

# ---------------- Helper ----------------
def hash_password(password: str) -> str:
    import hashlib
    return hashlib.sha256(password.encode()).hexdigest()

# ---------------- LOGIN APP ----------------
class TeacherAuthApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Teacher Login & Registration")
        self.root.geometry("1100x650")
        self.root.resizable(False, False)
        self.root.configure(bg="#f5f5f5")

        # ---------- Left Panel ----------
        left_frame = Frame(self.root, bg="#1976D2", width=550, height=400)
        left_frame.pack(side=LEFT, fill=Y)


        try:
            img = Image.open("IMAGE/istockphoto-1124560262-1024x1024 (3).jpg").resize((500, 400))
            self.logo_img = ImageTk.PhotoImage(img)
            Label(left_frame, image=self.logo_img, bg="#1976D2").place(x=10, y=50)
        except:
            Label(left_frame, text="Welcome!", font=("Arial", 24, "bold"), fg="white", bg="#1976D2").place(x=50, y=120)

        Label(left_frame, text="Face Recognition\nAttendance System", 
              font=("Arial",50,"bold"), fg="white", bg="#1976D2").place(x=30, y=480)

        # ---------- Right Panel ----------
        right_frame = Frame(self.root, bg="white")
        right_frame.pack(side=RIGHT, expand=True, fill=BOTH)

        self.notebook = ttk.Notebook(right_frame)
        self.notebook.pack(expand=True, fill=BOTH, padx=10, pady=10)

        self.frame_login = Frame(self.notebook, bg="white")
        self.frame_register = Frame(self.notebook, bg="white")

        self.notebook.add(self.frame_login, text="Login")
        self.notebook.add(self.frame_register, text="Register")

        self._build_login_tab()
        self._build_register_tab()

    # ---------- LOGIN TAB ----------
    def _build_login_tab(self):
        Label(self.frame_login, text="Teacher Login", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        # Email
        Label(self.frame_login, text="Email", bg="white").pack(anchor="w", padx=20)
        self.login_email = Entry(self.frame_login, font=("Arial", 12))
        self.login_email.pack(fill="x", padx=20, pady=5)

        # Password
        Label(self.frame_login, text="Password", bg="white").pack(anchor="w", padx=20)
        pw_frame = Frame(self.frame_login, bg="white")
        pw_frame.pack(fill="x", padx=20, pady=5)
        self.login_password = Entry(pw_frame, font=("Arial", 12), show="*")
        self.login_password.pack(side=LEFT, expand=True, fill="x")
        self.show_login_pw = IntVar()
        Checkbutton(pw_frame, text="Show", bg="white", variable=self.show_login_pw,
                    command=self._toggle_login_pw).pack(side=RIGHT)

        btn_frame = Frame(self.frame_login, bg="white")
        btn_frame.pack(fill="x", padx=20, pady=20)
        
        Button(btn_frame, text="Login", bg="#1976D2", fg="black",
               font=("Arial", 12, "bold"), command=self.login_action).pack(
               side=LEFT, expand=True, fill="x", padx=5)
        
        Button(btn_frame, text="Exit", bg="#B71C1C", fg="black",
               font=("Arial", 12, "bold"), command=self.root.quit).pack(
               side=LEFT, expand=True, fill="x", padx=5)
    def _toggle_login_pw(self):
        self.login_password.config(show="" if self.show_login_pw.get() else "*")

    # ---------- LOGIN FUNCTION ----------
    def login_action(self):
        email = self.login_email.get().strip()
        password = self.login_password.get().strip()

        if not email or not password:
            messagebox.showwarning("Error", "Enter email & password")
            return

        hashed_pw = hash_password(password)

        # --- Check MySQL ---
        try:
            conn = connect_db()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM teachers WHERE email=%s AND password=%s",
                           (email, hashed_pw))
            result = cursor.fetchone()
            conn.close()
        except Error as e:
            messagebox.showerror("DB Error", str(e))
            return

        if not result:
            messagebox.showerror("Error", "Invalid email or password")
            return

        messagebox.showinfo("Success", "Login Successful!")

        # Open main window
    
        main_window = Toplevel(self.root)
        Face_Recognition_system(main_window, teacher_email=email)

    # ---------- REGISTER TAB ----------
    def _build_register_tab(self):
        Label(self.frame_register, text="Teacher Registration", font=("Arial", 18, "bold"), bg="white").pack(pady=20)

        Label(self.frame_register, text="Full Name", bg="white").pack(anchor="w", padx=20)
        self.reg_name = Entry(self.frame_register, font=("Arial", 12))
        self.reg_name.pack(fill="x", padx=20, pady=5)

        Label(self.frame_register, text="Email", bg="white").pack(anchor="w", padx=20)
        self.reg_email = Entry(self.frame_register, font=("Arial", 12))
        self.reg_email.pack(fill="x", padx=20, pady=5)

        Label(self.frame_register, text="Password", bg="white").pack(anchor="w", padx=20)
        pw_frame = Frame(self.frame_register, bg="white")
        pw_frame.pack(fill="x", padx=20, pady=5)
        self.reg_password = Entry(pw_frame, font=("Arial", 12), show="*")
        self.reg_password.pack(side=LEFT, expand=True, fill="x")

        self.show_reg_pw = IntVar()
        Checkbutton(pw_frame, text="Show", bg="white", variable=self.show_reg_pw,
                    command=self._toggle_reg_pw).pack(side=RIGHT)

        Button(self.frame_register, text="Register", bg="#4CAF50", fg="black",
               font=("Arial", 12, "bold"), command=self.register_action).pack(fill="x", padx=20, pady=20)

    def _toggle_reg_pw(self):
        self.reg_password.config(show="" if self.show_reg_pw.get() else "*")

    # ---------- REGISTER FUNCTION ----------
    def register_action(self):
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        password = self.reg_password.get().strip()

        if not name or not email or not password:
            messagebox.showwarning("Error", "All fields required")
            return

        hashed_pw = hash_password(password)

        try:
            conn = connect_db()
            cursor = conn.cursor()

            # check duplicate email
            cursor.execute("SELECT email FROM teachers WHERE email=%s", (email,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Email already registered")
                conn.close()
                return

            # insert teacher
            cursor.execute(
                "INSERT INTO teachers (name, email, password) VALUES (%s, %s, %s)",
                (name, email, hashed_pw)
            )
            conn.commit()
            conn.close()

        except Error as e:
            messagebox.showerror("DB Error", str(e))
            return

        messagebox.showinfo("Success", "Registration successful! Now login.")
        # move to login tab

# ---------- Run ----------
if __name__ == "__main__":
    root = Tk()
    app=TeacherAuthApp(root)
    root.mainloop()
