from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import mysql.connector
from tkinter import messagebox
import csv
from datetime import datetime
import os


class Student_Dashboard:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Dashboard - Complete Information System")
        
        # Variables
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()
        
        # Title
        title_lbl = Label(self.root, text="STUDENT DASHBOARD", 
                         font=("times new roman", 35, "bold"), 
                         bg="darkblue", fg="white")
        title_lbl.place(x=0, y=0, width=1530, height=50)
        back_btn = Button(title_lbl, text="Back", command=self.root.destroy,
                         font=("times new roman", 15, "bold"), 
                         bg="white", fg="black", bd=2, relief=RIDGE, cursor="hand2")
        back_btn.place(x=1200, y=3, width=100, height=40)
        # Main Frame
        main_frame = Frame(self.root, bd=2, bg="white")
        main_frame.place(x=10, y=60, width=1510, height=720)
        
        # ============= Left Frame - Student List =============
        left_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, 
                               text="Student List", 
                               font=("times new roman", 12, "bold"),fg="white")
        left_frame.place(x=10, y=10, width=730, height=700)
        
        # Search Frame
        search_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        search_frame.place(x=5, y=5, width=710, height=70)
        
        search_label = Label(search_frame, text="Search By:", 
                            font=("times new roman", 12, "bold"), 
                            bg="white")
        search_label.grid(row=0, column=0, padx=5, pady=10, sticky=W)
        
        search_combo = ttk.Combobox(search_frame, 
                                   textvariable=self.var_search_by,
                                   font=("times new roman", 12), 
                                   state="readonly", width=15)
        search_combo["values"] = ("Select", "Roll_no", "Name", "Phone")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5, pady=10)
        
        search_entry = ttk.Entry(search_frame, 
                                textvariable=self.var_search_txt,
                                font=("times new roman", 12), 
                                width=20)
        search_entry.grid(row=0, column=2, padx=5, pady=10)
        
        search_btn = Button(search_frame, text="Search", 
                           command=self.search_student,
                           font=("times new roman", 11, "bold"), 
                           bg="blue", fg="black", width=10)
        search_btn.grid(row=0, column=3, padx=5, pady=10)
        
        show_all_btn = Button(search_frame, text="Show All", 
                             command=self.fetch_all_students,
                             font=("times new roman", 11, "bold"), 
                             bg="green", fg="black", width=10)
        show_all_btn.grid(row=0, column=4, padx=5, pady=10)
        
        # Student Table Frame
        table_frame = Frame(left_frame, bd=2, relief=RIDGE)
        table_frame.place(x=5, y=80, width=710, height=600)
        
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)
        
        self.student_table = ttk.Treeview(table_frame, 
                                         columns=("id", "roll", "name", "dep", "phone"),
                                         xscrollcommand=scroll_x.set, 
                                         yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("dep", text="Department")
        self.student_table.heading("phone", text="Phone")
        
        self.student_table["show"] = "headings"
        
        self.student_table.column("id", width=100)
        self.student_table.column("roll", width=100)
        self.student_table.column("name", width=200)
        self.student_table.column("dep", width=150)
        self.student_table.column("phone", width=150)
        
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        
        # ============= Right Frame - Student Details =============
        right_frame = LabelFrame(main_frame, bd=2, relief=RIDGE, 
                                text="Student Information", 
                                font=("times new roman", 12, "bold"),fg="white")
        right_frame.place(x=750, y=10, width=750, height=700)
        
        # Student Personal Info
        personal_frame = LabelFrame(right_frame, bd=2, relief=RIDGE, 
                                   text="Personal Information",
                                   font=("times new roman", 11, "bold"),fg="white")
        personal_frame.place(x=10, y=10, width=720, height=250)
        
        # Student ID
        Label(personal_frame, text="Student ID:", 
              font=("times new roman", 11, "bold")).grid(row=0, column=0, 
                                                         padx=10, pady=10, sticky=W)
        self.student_id_label = Label(personal_frame, text="Not Selected", 
                                     font=("times new roman", 11), 
                                     fg="white")
        self.student_id_label.grid(row=0, column=1, padx=10, pady=10, sticky=W)
        
        # Roll Number
        Label(personal_frame, text="Roll Number:", 
              font=("times new roman", 11, "bold")).grid(row=1, column=0, 
                                                         padx=10, pady=10, sticky=W)
        self.roll_no_label = Label(personal_frame, text="Not Selected", 
                                  font=("times new roman", 11))
        self.roll_no_label.grid(row=1, column=1, padx=10, pady=10, sticky=W)
        
        # Name
        Label(personal_frame, text="Name:", 
              font=("times new roman", 11, "bold")).grid(row=2, column=0, 
                                                         padx=10, pady=10, sticky=W)
        self.name_label = Label(personal_frame, text="Not Selected", 
                               font=("times new roman", 11))
        self.name_label.grid(row=2, column=1, padx=10, pady=10, sticky=W)
        
        # Department
        Label(personal_frame, text="Department:", 
              font=("times new roman", 11, "bold")).grid(row=3, column=0, 
                                                         padx=10, pady=10, sticky=W)
        self.dep_label = Label(personal_frame, text="Not Selected", 
                              font=("times new roman", 11))
        self.dep_label.grid(row=3, column=1, padx=10, pady=10, sticky=W)
        
        # Phone
        Label(personal_frame, text="Phone Number:", 
              font=("times new roman", 11, "bold")).grid(row=0, column=2, 
                                                         padx=10, pady=10, sticky=W)
        self.phone_label = Label(personal_frame, text="Not Selected", 
                                font=("times new roman", 11))
        self.phone_label.grid(row=0, column=3, padx=10, pady=10, sticky=W)
        
        # Email
        Label(personal_frame, text="Email:", 
              font=("times new roman", 11, "bold")).grid(row=1, column=2, 
                                                         padx=10, pady=10, sticky=W)
        self.email_label = Label(personal_frame, text="Not Selected", 
                                font=("times new roman", 11))
        self.email_label.grid(row=1, column=3, padx=10, pady=10, sticky=W)
        
        # Gender
        Label(personal_frame, text="Gender:", 
              font=("times new roman", 11, "bold")).grid(row=2, column=2, 
                                                         padx=10, pady=10, sticky=W)
        self.gender_label = Label(personal_frame, text="Not Selected", 
                                 font=("times new roman", 11))
        self.gender_label.grid(row=2, column=3, padx=10, pady=10, sticky=W)
        
        # DOB
        Label(personal_frame, text="Date of Birth:", 
              font=("times new roman", 11, "bold")).grid(row=3, column=2, 
                                                         padx=10, pady=10, sticky=W)
        self.dob_label = Label(personal_frame, text="Not Selected", 
                              font=("times new roman", 11))
        self.dob_label.grid(row=3, column=3, padx=10, pady=10, sticky=W)
        
        # ============= Attendance Statistics =============
        stats_frame = LabelFrame(right_frame, bd=2, relief=RIDGE, 
                                text="Attendance Statistics",
                                font=("times new roman", 11, "bold"))
        stats_frame.place(x=10, y=270, width=720, height=150)
        
        # Total Classes
        Label(stats_frame, text="Total Classes:", 
              font=("times new roman", 12, "bold")).grid(row=0, column=0, 
                                                         padx=20, pady=15, sticky=W)
        self.total_classes_label = Label(stats_frame, text="0", 
                                        font=("times new roman", 12, "bold"), 
                                        fg="blue")
        self.total_classes_label.grid(row=0, column=1, padx=20, pady=15, sticky=W)
        
        # Present Days
        Label(stats_frame, text="Present Days:", 
              font=("times new roman", 12, "bold")).grid(row=0, column=2, 
                                                         padx=20, pady=15, sticky=W)
        self.present_days_label = Label(stats_frame, text="0", 
                                       font=("times new roman", 12, "bold"), 
                                       fg="green")
        self.present_days_label.grid(row=0, column=3, padx=20, pady=15, sticky=W)
        
        # Absent Days
        Label(stats_frame, text="Absent Days:", 
              font=("times new roman", 12, "bold")).grid(row=1, column=0, 
                                                         padx=20, pady=15, sticky=W)
        self.absent_days_label = Label(stats_frame, text="0", 
                                      font=("times new roman", 12, "bold"), 
                                      fg="red")
        self.absent_days_label.grid(row=1, column=1, padx=20, pady=15, sticky=W)
        
        # Attendance Percentage
        Label(stats_frame, text="Attendance %:", 
              font=("times new roman", 12, "bold")).grid(row=1, column=2, 
                                                         padx=20, pady=15, sticky=W)
        self.attendance_percent_label = Label(stats_frame, text="0%", 
                                             font=("times new roman", 12, "bold"), 
                                             fg="darkgreen")
        self.attendance_percent_label.grid(row=1, column=3, padx=20, pady=15, sticky=W)
        
        # ============= Attendance Records Table =============
        records_frame = LabelFrame(right_frame, bd=2, relief=RIDGE, 
                                  text="Recent Attendance Records",
                                  font=("times new roman", 11, "bold"))
        records_frame.place(x=10, y=430, width=720, height=250)
        
        scroll_x2 = ttk.Scrollbar(records_frame, orient=HORIZONTAL)
        scroll_y2 = ttk.Scrollbar(records_frame, orient=VERTICAL)
        
        self.attendance_table = ttk.Treeview(records_frame, 
                                            columns=("date", "time", "status"),
                                            xscrollcommand=scroll_x2.set, 
                                            yscrollcommand=scroll_y2.set)
        
        scroll_x2.pack(side=BOTTOM, fill=X)
        scroll_y2.pack(side=RIGHT, fill=Y)
        scroll_x2.config(command=self.attendance_table.xview)
        scroll_y2.config(command=self.attendance_table.yview)
        
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("status", text="Status")
        
        self.attendance_table["show"] = "headings"
        
        self.attendance_table.column("date", width=200)
        self.attendance_table.column("time", width=200)
        self.attendance_table.column("status", width=200)
        
        self.attendance_table.pack(fill=BOTH, expand=1)
        
        # Load all students initially
        self.fetch_all_students()
    
    # ============= Database Functions =============
    def fetch_all_students(self):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="diya7067",
                database="face_recoginition"
            )
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT Student_id, Roll_no, Name, Dep, Phone_no FROM student")
            data = my_cursor.fetchall()
            
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
                conn.commit()
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)
    
    def search_student(self):
        if self.var_search_by.get() == "Select" or self.var_search_txt.get() == "":
            messagebox.showerror("Error", "Please select search criteria and enter value", 
                               parent=self.root)
            return
        
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="diya7067",
                database="face_recoginition"
            )
            my_cursor = conn.cursor()
            
            search_column = self.var_search_by.get()
            search_value = self.var_search_txt.get()
            
            query = f"SELECT Student_id, Roll_no, Name, Dep, Phone_no FROM student WHERE {search_column} LIKE %s"
            my_cursor.execute(query, (f"%{search_value}%",))
            data = my_cursor.fetchall()
            
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
            else:
                messagebox.showinfo("Info", "No records found", parent=self.root)
            
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)
    
    def get_cursor(self, event=""):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        data = content["values"]
        
        if len(data) != 0:
            student_id = data[0]
            self.load_student_details(student_id)
    
    def load_student_details(self, student_id):
        try:
            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="diya7067",
                database="face_recoginition"
            )
            my_cursor = conn.cursor()
            
            # Fetch complete student details
            my_cursor.execute("""
                SELECT Student_id, Roll_no, Name, Dep, Phone_no, Email, Gender, Dob 
                FROM student WHERE Student_id=%s
            """, (student_id,))
            
            student_data = my_cursor.fetchone()
            
            if student_data:
                self.student_id_label.config(text=student_data[0])
                self.roll_no_label.config(text=student_data[1])
                self.name_label.config(text=student_data[2])
                self.dep_label.config(text=student_data[3])
                self.phone_label.config(text=student_data[4])
                self.email_label.config(text=student_data[5] if student_data[5] else "N/A")
                self.gender_label.config(text=student_data[6] if student_data[6] else "N/A")
                self.dob_label.config(text=student_data[7] if student_data[7] else "N/A")
                
                # Load attendance records
                self.load_attendance_records(student_data[1])  # Roll number
            
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {str(e)}", parent=self.root)
    
    def load_attendance_records(self, roll_no):
        # Clear attendance table
        self.attendance_table.delete(*self.attendance_table.get_children())
        
        if not os.path.exists("attendance.csv"):
            self.total_classes_label.config(text="0")
            self.present_days_label.config(text="0")
            self.absent_days_label.config(text="0")
            self.attendance_percent_label.config(text="0%")
            return
        
        try:
            with open("attendance.csv", "r", newline="\n") as f:
                reader = csv.reader(f)
                next(reader)  # Skip header
                
                all_dates = set()  # To track all unique class dates
                attendance_records = []
                present_count = 0
                
                # First pass: collect all unique dates (total classes)
                f.seek(0)
                next(reader)  # Skip header again
                for row in reader:
                    if len(row) >= 5:
                        date = row[4]
                        all_dates.add(date)
                
                # Second pass: get this student's attendance
                f.seek(0)
                reader = csv.reader(f)
                next(reader)  # Skip header
                
                for row in reader:
                    if len(row) >= 5:
                        if row[0] == str(roll_no):  # Match roll number
                            date = row[4]
                            time = row[3]
                            status = row[5] if len(row) > 5 else "Present"
                            
                            attendance_records.append((date, time, status))
                            if status.lower() == "present":
                                present_count += 1
                
                # Sort by date (newest first)
                attendance_records.sort(reverse=True)
                
                # Display records (latest 10)
                for record in attendance_records[:10]:
                    self.attendance_table.insert("", END, values=record)
                
                # Calculate statistics based on TOTAL classes held
                total_classes = len(all_dates)
                absent_days = total_classes - present_count
                
                if total_classes > 0:
                    percentage = (present_count / total_classes) * 100
                else:
                    percentage = 0
                
                self.total_classes_label.config(text=str(total_classes))
                self.present_days_label.config(text=str(present_count))
                self.absent_days_label.config(text=str(absent_days))
                self.attendance_percent_label.config(text=f"{percentage:.2f}%")
                
                # Color code percentage
                if percentage >= 75:
                    self.attendance_percent_label.config(fg="darkgreen")
                elif percentage >= 50:
                    self.attendance_percent_label.config(fg="orange")
                else:
                    self.attendance_percent_label.config(fg="red")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error reading attendance: {str(e)}", 
                               parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Student_Dashboard(root)
    root.mainloop()