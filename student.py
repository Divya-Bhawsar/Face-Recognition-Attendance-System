from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os
class Student:
   
      
     def __init__(self, root):
         self.root=root
         self.root.geometry("1530x890+0+0")
         self.root.title("Face_Recognition_system")
         self.root.configure(bg="white") 
         #------variables-----------
         self.var_dep = StringVar()
         self.var_course = StringVar()
         self.var_year = StringVar()
         self.var_semester = StringVar()
         self.var_std_id = StringVar()
         self.var_std_name = StringVar()
         self.var_div = StringVar()
         self.var_roll = StringVar()
         self.var_gender = StringVar()
         self.var_dob = StringVar()
         self.var_email = StringVar()
         self.var_phone = StringVar()
         self.var_address = StringVar()
         self.var_teacher = StringVar()
         self.var_radio1 = StringVar()
         
         
         img1=Image.open("IMAGE/coaching.webp")
         img1=img1.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg1=ImageTk.PhotoImage(img1)
         f_lbl=Label(self.root,image=self.photoImg1)
         f_lbl.place(x=0,y=0,width=500,height=130)
         
         
         img2=Image.open("IMAGE/face-recognition.jpg")
         img2=img2.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg2=ImageTk.PhotoImage(img2)
         f_lbl=Label(self.root,image=self.photoImg2)
         f_lbl.place(x=500,y=0,width=500,height=130)
         
         
         img3=Image.open("IMAGE/school-facial-recognition.jpg")
         img3=img3.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg3=ImageTk.PhotoImage(img3)
         f_lbl=Label(self.root,image=self.photoImg3)
         f_lbl.place(x=1000,y=0,width=500,height=130)
         
         
         
         img4=Image.open("IMAGE/istockphoto-1124560262-1024x1024 (3).jpg")
         img4=img4.resize((1500,900),Image.Resampling.LANCZOS)
         self.photoImg4=ImageTk.PhotoImage(img4)
         bg_img=Label(self.root,image=self.photoImg4)
         bg_img.place(x=0,y=130,width=1500,height=900)
         
         
         
         title_lbl=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM",font=("times new roman",35,"bold"),bg="white",fg="darkgreen")
         title_lbl.place(x=0,y=0,width=1530,height=45)
         
         back_btn = Button(title_lbl, text="Back", command=self.root.destroy,
                         font=("times new roman", 15, "bold"), 
                         bg="white", fg="black", bd=2, relief=RIDGE, cursor="hand2")
         back_btn.place(x=1300, y=0, width=100, height=40)
        
         style = ttk.Style()
         style.theme_use("default")
         style.map("TCombobox",
          fieldbackground=[('readonly', 'white')],
          background=[('readonly', 'white')],
          foreground=[('readonly', 'black')])

         style.configure("TCombobox",
                fieldbackground="white",
                background="white",
                foreground="black",
                selectbackground="white",
                selectforeground="black")
         
         main_frame=Frame(bg_img,bg="white",bd=2)
         
         main_frame.place(x=20,y=60,width=1480,height=600)
         
         
         left_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"),fg="black")
         left_frame.place(x=10,y=10,width=700,height=580)
         
         
         img_left=Image.open("IMAGE/images.jpeg")
         img_left=img_left.resize((700,100),Image.Resampling.LANCZOS)
         self.photoImg_left=ImageTk.PhotoImage(img_left)
         f_lbl=Label(left_frame,image=self.photoImg_left)
         f_lbl.place(x=5,y=0,width=700,height=100)
         
         
         current_course_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Current Course Information",font=("times new roman",12,"bold"),fg="black")
         current_course_frame.place(x=17,y=140,width=688,height=120)

         # Department
         dep_label = Label(current_course_frame, text="Department", font=("times new roman", 12, "bold"), bg="white", fg="black")
         dep_label.grid(row=0, column=0, padx=4, pady=10)
        
         dep_combo = ttk.Combobox(current_course_frame, textvariable=self.var_dep, font=("times new roman", 12, "bold"), state="readonly", width=17)
         dep_combo["values"] = ("Select Department", "Computer", "IT", "Civil", "Mechanical")
         dep_combo.current(0)
         dep_combo.grid(row=0, column=1, padx=9, pady=10)
         
         # Course
         cou_label = Label(current_course_frame, text="Course", font=("times new roman", 13, "bold"), bg="white", fg="black")
         cou_label.grid(row=0, column=2, padx=2, pady=10)
         
         cou_combo = ttk.Combobox(current_course_frame, textvariable=self.var_course, font=("times new roman", 12, "bold"), state="readonly", width=17)
         cou_combo["values"] = ("Select Course", "MCA", "MBA", "BCA", "BBA")
         cou_combo.current(0)
         cou_combo.grid(row=0, column=3, padx=2, pady=10)
         
         # Year
         year_label = Label(current_course_frame, text="Year", font=("times new roman", 13, "bold"), bg="white", fg="black")
         year_label.grid(row=1, column=0, padx=4, pady=10)
         
         year_combo = ttk.Combobox(current_course_frame, textvariable=self.var_year, font=("times new roman", 12, "bold"), state="readonly", width=17)
         year_combo["values"] = ("Select Year", "2020-21", "2021-22", "2022-23", "2023-24", "2024-25")
         year_combo.current(0)
         year_combo.grid(row=1, column=1, padx=10, pady=10, sticky=W)
         
         # Semester
         semester_label = Label(current_course_frame, text="Semester", font=("times new roman", 13, "bold"), bg="white", fg="black")
         semester_label.grid(row=1, column=2, padx=19, pady=13)
         
         semester_combo = ttk.Combobox(current_course_frame, textvariable=self.var_semester, font=("times new roman", 12, "bold"), state="readonly", width=17)
         semester_combo["values"] = ("Select Semester", "Semester-1", "Semester-2", "Semester-3", "Semester-4", "Semester-5", "Semester-6", "Semester-7", "Semester-8")
         semester_combo.current(0)
         semester_combo.grid(row=1, column=3, padx=9, pady=10)
         
         # Class Student Information
         class_student_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, text="Class Student Information", font=("times new roman", 12, "bold"), fg="black")
         class_student_frame.place(x=5, y=235, width=690, height=320)
         
        # Student ID
         studentId_label = Label(class_student_frame, text="Student ID:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         studentId_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)
         
         studentID_entry = ttk.Entry(class_student_frame, textvariable=self.var_std_id, width=19, font=("times new roman", 12, "bold"))
         studentID_entry.grid(row=0, column=1, padx=10, pady=5, sticky=W)
         
         # Student Name
         studentName_label = Label(class_student_frame, text="Student Name:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         studentName_label.grid(row=0, column=2, padx=10, pady=5, sticky=W)
         
         studentName_entry = ttk.Entry(class_student_frame, textvariable=self.var_std_name, width=19, font=("times new roman", 12, "bold"))
         studentName_entry.grid(row=0, column=3, padx=10, pady=5, sticky=W)
         
         # Class Division
         class_div_label = Label(class_student_frame, text="Class Division:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         class_div_label.grid(row=1, column=0, padx=10, pady=5, sticky=W)
         
         div_combo = ttk.Combobox(class_student_frame, textvariable=self.var_div, font=("times new roman", 12, "bold"), state="readonly", width=18)
         div_combo["values"] = ("A", "B", "C")
         div_combo.current(0)
         div_combo.grid(row=1, column=1, padx=10, pady=5, sticky=W)
         
         # Roll No
         roll_no_label = Label(class_student_frame, text="Roll No:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         roll_no_label.grid(row=1, column=2, padx=10, pady=5, sticky=W)
        
         roll_no_entry = ttk.Entry(class_student_frame, textvariable=self.var_roll, width=19, font=("times new roman", 12, "bold"))
         roll_no_entry.grid(row=1, column=3, padx=10, pady=5, sticky=W)
         
         # Gender
         gender_label = Label(class_student_frame, text="Gender:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         gender_label.grid(row=2, column=0, padx=10, pady=5, sticky=W)
         
         gender_combo = ttk.Combobox(class_student_frame, textvariable=self.var_gender, font=("times new roman", 12, "bold"), state="readonly", width=18)
         gender_combo["values"] = ("Male", "Female", "Other")
         gender_combo.current(0)
         gender_combo.grid(row=2, column=1, padx=10, pady=5, sticky=W)
         
         # DOB
         dob_label = Label(class_student_frame, text="DOB:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         dob_label.grid(row=2, column=2, padx=10, pady=5, sticky=W)
         
         dob_entry = ttk.Entry(class_student_frame, textvariable=self.var_dob, width=19, font=("times new roman", 12, "bold"))
         dob_entry.grid(row=2, column=3, padx=10, pady=5, sticky=W)
         
         # Email
         email_label = Label(class_student_frame, text="Email:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         email_label.grid(row=3, column=0, padx=10, pady=5, sticky=W)
         
         email_entry = ttk.Entry(class_student_frame, textvariable=self.var_email, width=19, font=("times new roman", 12, "bold"))
         email_entry.grid(row=3, column=1, padx=10, pady=5, sticky=W)
         
         # Phone No
         phone_label = Label(class_student_frame, text="Phone No:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         phone_label.grid(row=3, column=2, padx=10, pady=5, sticky=W)
         
         phone_entry = ttk.Entry(class_student_frame, textvariable=self.var_phone, width=19, font=("times new roman", 12, "bold"))
         phone_entry.grid(row=3, column=3, padx=10, pady=5, sticky=W)
         
         # Address
         address_label = Label(class_student_frame, text="Address:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         address_label.grid(row=4, column=0, padx=10, pady=5, sticky=W)
         
         address_entry = ttk.Entry(class_student_frame, textvariable=self.var_address, width=19, font=("times new roman", 12, "bold"))
         address_entry.grid(row=4, column=1, padx=10, pady=5, sticky=W)
         
         # Teacher Name
         teacher_label = Label(class_student_frame, text="Teacher Name:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         teacher_label.grid(row=4, column=2, padx=10, pady=5, sticky=W)
         
         teacher_entry = ttk.Entry(class_student_frame, textvariable=self.var_teacher, width=19, font=("times new roman", 12, "bold"))
         teacher_entry.grid(row=4, column=3, padx=10, pady=5, sticky=W)
         
         # Radio Buttons
         radiobtn1 = Radiobutton(class_student_frame, variable=self.var_radio1, text="Take Photo Sample", value="Yes", bg="white", fg="black", selectcolor="lightblue", font=("times new roman", 12, "bold"))
         radiobtn1.grid(row=6, column=0, padx=10, pady=5, sticky=W)
         
         radiobtn2 = Radiobutton(class_student_frame, variable=self.var_radio1, text="No Photo Sample", value="No", bg="white", fg="black", selectcolor="lightblue", font=("times new roman", 12, "bold"))
         radiobtn2.grid(row=6, column=1, padx=10, pady=5, sticky=W)
         
         # Buttons Frame
         btn_frame = Frame(class_student_frame, bd=2, relief=RIDGE, bg="white")
         btn_frame.place(x=0, y=210, width=684, height=60)
         
         save_btn = Button(btn_frame, bd=0,text="Save", command=self.add_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         save_btn.grid(row=0, column=0, padx=5, pady=5)
         
         update_btn = Button(btn_frame, bd=0, text="Update",command=self.update_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         update_btn.grid(row=0, column=1, padx=5, pady=5)
        
         delete_btn = Button(btn_frame, bd=0,text="Delete", command=self.delete_data,width=15, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         delete_btn.grid(row=0, column=2, padx=5, pady=5)
        
         reset_btn = Button(btn_frame, bd=0,text="Reset",command=self.reset_data, width=15, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         reset_btn.grid(row=0, column=3, padx=5, pady=5)
        
        # Second Buttons Frame
         btn_frame1 = Frame(class_student_frame, bd=2, relief=RIDGE, bg="white")
         btn_frame1.place(x=0, y=255, width=684, height=50)
        
         take_photo_btn = Button(btn_frame1, bd=0, command=self.generate_dataset,text="Take Photo Sample", width=33, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         take_photo_btn.grid(row=0, column=0, padx=10, pady=5)
        
         update_photo_btn = Button(btn_frame1,bd=0, text="Update Photo Sample", width=33, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         update_photo_btn.grid(row=0, column=3, padx=10, pady=5)

        
         Right_frame=LabelFrame(main_frame,bd=2,bg="white",relief=RIDGE,text="Student Details",font=("times new roman",12,"bold"),fg="black")
         Right_frame.place(x=710,y=10,width=690,height=580)
         
         img_right = Image.open("IMAGE/iStock-classroom-girls-students-school.jpg")
         img_right = img_right.resize((680, 100))
         self.photo_right = ImageTk.PhotoImage(img_right)
         f_lbl = Label(Right_frame, image=self.photo_right)
         f_lbl.place(x=5, y=0, width=680, height=100)
         
         search_frame = LabelFrame(Right_frame, bd=2, bg="white", relief=RIDGE, text="Search System", font=("times new roman", 12, "bold"),fg="black")
         search_frame.place(x=3, y=100, width=680, height=70)

         search_label = Label(search_frame, text="Search By:", font=("times new roman", 12, "bold"), bg="white", fg="black")
         search_label.grid(row=0, column=0, padx=10, pady=5, sticky=W)

         self.search_var = StringVar()
         search_combo = ttk.Combobox(search_frame, textvariable=self.search_var,font=("times new roman", 12, "bold"), state="readonly", width=15)
         search_combo["values"] = ("Select", "Roll No", "Phone No", "Student ID")
         search_combo.current(0)
         search_combo.grid(row=0, column=1, padx=2, pady=10, sticky=W)
         
         self.search_txt = StringVar()

         search_entry = ttk.Entry(search_frame,textvariable=self.search_txt, width=15, font=("times new roman", 12, "bold"))
         search_entry.grid(row=0, column=2, padx=10, pady=5, sticky=W)

         search_btn = Button(search_frame,command=self.search_data, text="Search",bd=1, width=12, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         search_btn.grid(row=0, column=3, padx=4)

         showAll_btn = Button(search_frame,command=self.fetch_data, text="Show All",bd=1, width=12, font=("times new roman", 12, "bold"), bg="blue", fg="black")
         showAll_btn.grid(row=0, column=4, padx=4)
         
         
         table_frame = Frame(Right_frame, bd=2, bg="white", relief=RIDGE)
         table_frame.place(x=5, y=180, width=680, height=380)

         scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
         scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

         self.student_table = ttk.Treeview(table_frame, columns=("dep", "course", "year", "sem", "id", "name", "div", "roll", "gender", "dob", "email", "phone", "address", "teacher"),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

         scroll_x.pack(side=BOTTOM, fill=X)
         scroll_y.pack(side=RIGHT, fill=Y)
         scroll_x.config(command=self.student_table.xview)
         scroll_y.config(command=self.student_table.yview)

         self.student_table.heading("dep", text="Department")
         self.student_table.heading("course", text="Course")
         self.student_table.heading("year", text="Year")
         self.student_table.heading("sem", text="Semester")
         self.student_table.heading("id", text="Student ID")
         self.student_table.heading("name", text="Name")
         self.student_table.heading("div", text="Division")
         self.student_table.heading("roll", text="Roll No")
         self.student_table.heading("gender", text="Gender")
         self.student_table.heading("dob", text="DOB")
         self.student_table.heading("email", text="Email")
         self.student_table.heading("phone", text="Phone")
         self.student_table.heading("address", text="Address")
         self.student_table.heading("teacher", text="Teacher")

         self.student_table["show"] = "headings"
         for col in self.student_table["columns"]:
             self.student_table.column(col, width=120)

         self.student_table.pack(fill=BOTH, expand=1)
         self.student_table.bind("<ButtonRelease>", self.get_cursor)
         self.fetch_data()
         
         
     def add_data(self):
            if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
               messagebox.showerror("Error", "All Fields are required", parent=self.root)
            else:
             conn = mysql.connector.connect(host="localhost", username="root", password="diya7067", database="face_recoginition")
             my_cursor = conn.cursor()
             my_cursor.execute("INSERT INTO student VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)", (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_id.get(),
                    self.var_std_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get()
                ))
             conn.commit()
             self.fetch_data()
             conn.close()
             messagebox.showinfo("Success", "Student details added successfully", parent=self.root)
          
     def fetch_data(self):
          try:
            conn = mysql.connector.connect(host="localhost", username="root", password="diya7067", database="face_recoginition")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM student")
            data = my_cursor.fetchall()
            
            if len(data) != 0:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    self.student_table.insert("", END, values=i)
                conn.commit()
            conn.close()
          except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    
               
     def get_cursor(self, event=""):
            cursor_focus = self.student_table.focus()
            content = self.student_table.item(cursor_focus)
            data = content["values"]
        
            if data:
              self.var_dep.set(data[0])
              self.var_course.set(data[1])
              self.var_year.set(data[2])
              self.var_semester.set(data[3])
              self.var_std_id.set(data[4])
              self.var_std_name.set(data[5])
              self.var_div.set(data[6])
              self.var_roll.set(data[7])
              self.var_gender.set(data[8])
              self.var_dob.set(data[9])
              self.var_email.set(data[10])
              self.var_phone.set(data[11])
              self.var_address.set(data[12])
              self.var_teacher.set(data[13])
              self.var_radio1.set(data[14])
              
     def update_data(self):
        print("Update button clicked!") 
        if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
            messagebox.showerror("Error", "All Fields are required", parent=self.root)
        else:
         try:
            Update = messagebox.askyesno("Update", "Do you want to update this student details?", parent=self.root)
            if Update:
                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="diya7067",
                    database="face_recoginition"
                )
                my_cursor = conn.cursor()
                query = """UPDATE student 
                           SET Dep=%s, course=%s, Year=%s, semeter=%s, Name=%s, Section=%s,
                               Roll_no=%s, gender=%s, dob=%s, email=%s, phone_no=%s, address=%s,
                               teacher_name=%s, photo_sample=%s
                           WHERE Student_id=%s"""
                data = (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get()
                )
                my_cursor.execute(query, data)
                conn.commit()

                if my_cursor.rowcount == 0:
                    messagebox.showwarning("No Match", "No record found with this Student ID.", parent=self.root)
                else:
                    messagebox.showinfo("Success", "Student details successfully updated.", parent=self.root)

                self.fetch_data()
                conn.close()
         except Exception as es:
              messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
              
              
     def delete_data(self):
          if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Student ID must be required", parent=self.root)
          else:
             try:
                delete = messagebox.askyesno("Delete", "Do you want to delete this student", parent=self.root)
                if delete > 0:
                    conn = mysql.connector.connect(host="localhost", username="root", password="diya7067", database="face_recoginition")
                    my_cursor = conn.cursor()
                    sql = "DELETE FROM student WHERE Student_id=%s"
                    val = (self.var_std_id.get(),)
                    my_cursor.execute(sql, val)
                    conn.commit()
                    self.fetch_data()
                    conn.close()
                    messagebox.showinfo("Delete", "Successfully deleted student details", parent=self.root)
                else:
                    return
             except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
                
     def reset_data(self):
            self.var_dep.set("Select Department")
            self.var_course.set("Select Course")
            self.var_year.set("Select Year")
            self.var_semester.set("Select Semester")
            self.var_std_id.set("")
            self.var_std_name.set("")
            self.var_div.set("A")
            self.var_roll.set("")
            self.var_gender.set("Male")
            self.var_dob.set("")
            self.var_email.set("")
            self.var_phone.set("")
            self.var_address.set("")
            self.var_teacher.set("")
            self.var_radio1.set("")
            
            
     def generate_dataset(self):
            if self.var_dep.get() == "Select Department" or self.var_std_name.get() == "" or self.var_std_id.get() == "":
             messagebox.showerror("Error", "All Fields are required", parent=self.root)
            else:
             try:
                conn = mysql.connector.connect(host="localhost", username="root", password="diya7067", database="face_recoginition")
                my_cursor = conn.cursor()
                my_cursor.execute("SELECT * FROM student")
                myresult = my_cursor.fetchall()
                id = self.var_std_id.get()

                
                # Update the student record before capturing photos
                my_cursor.execute("UPDATE student  SET Dep=%s, course=%s, Year=%s, semeter=%s, Name=%s, Section=%s, Roll_no=%s, gender=%s, dob=%s, email=%s, phone_no=%s, address=%s, teacher_name=%s, photo_sample=%s WHERE Student_id=%s", (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    self.var_radio1.get(),
                    self.var_std_id.get()
                ))
                conn.commit()
                self.fetch_data()
                self.reset_data()
                conn.close()
                
                # Load predefined data on face frontals from opencv
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
                
                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    
                    for (x, y, w, h) in faces:
                        face_cropped = img[y:y+h, x:x+w]
                        return face_cropped
                
                # Create data directory if not exists
                if not os.path.exists("data"):
                    os.makedirs("data")
                
                cap = cv2.VideoCapture(0)
                img_id = 0
                
                while True:
                    ret, my_frame = cap.read()
                    if face_cropped(my_frame) is not None:
                        img_id += 1
                        face = cv2.resize(face_cropped(my_frame), (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = "data/user." + str(id) + "." + str(img_id) + ".jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped Face", face)
                    
                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break
                
                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Generating data sets completed successfully!", parent=self.root)
                
             except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
                
     def search_data(self):
        if self.search_var.get() == "" or self.search_txt.get() == "":
             messagebox.showerror("Error", "Please select option and enter search term", parent=self.root)
        else:
            try:
                conn = mysql.connector.connect(host="localhost", username="root",password="diya7067", database="face_recoginition")
                my_cursor = conn.cursor()
                
                if self.search_var.get() == "Roll No":
                    my_cursor.execute("SELECT * FROM student WHERE Roll_no=%s", (self.search_txt.get(),))
                elif self.search_var.get() == "Phone No":
                    my_cursor.execute("SELECT * FROM student WHERE phone_no=%s", (self.search_txt.get(),))
                elif self.search_var.get() == "Student ID":
                    my_cursor.execute("SELECT * FROM student WHERE Student_id=%s", (self.search_txt.get(),))
                
                data = my_cursor.fetchall()
                if len(data) != 0:
                    self.student_table.delete(*self.student_table.get_children())
                    for i in data:
                        self.student_table.insert("", END, values=i)
                    conn.commit()
                else:
                    messagebox.showinfo("Info", "No record found", parent=self.root)
                conn.close()
            except Exception as es:
                messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)
    




    
if __name__ =="__main__":
    root=Tk()
    obj=Student(root)
    root.mainloop()
    

