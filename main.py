from tkinter import *
from tkinter import ttk
from PIL import Image,ImageTk
from student import Student
from train import Train
from db_config import Face_Recognition
import os
import cv2
import time
from dash import Student_Dashboard
from datetime import datetime
from teacher_profile import TeacherProfile
from attendance import AttendanceCSVTool

class Face_Recognition_system:
     def update_time(self):
        now = datetime.now()
        self.date_lbl.config(text=now.strftime("%d/%m/%Y"))
        self.time_lbl.config(text=now.strftime("%I:%M:%S %p"))

        self.time_lbl.after(1000, self.update_time)
     def open_img(self):
               os.system('/usr/bin/open "data"')

     def student_details(self):
                self.new_window=Toplevel(self.root)
                self.app=Student(self.new_window)
                
     def train_data(self):
                self.new_window=Toplevel(self.root)
                self.app=Train(self.new_window)
     def face_find(self):
                self.new_window=Toplevel(self.root)
                self.app=Face_Recognition(self.new_window)
     def attend(self):
                self.new_window=Toplevel(self.root)
                self.app=Student_Dashboard(self.new_window)
     def open_profile(self):
                self.new_window=Toplevel(self.root)
                self.app=TeacherProfile(self.new_window,self.teacher_email)
     def at(self):
                self.new_window=Toplevel(self.root)
                self.app=AttendanceCSVTool(self.new_window)
                
     def __init__(self, root,teacher_email):
         self.root=root
         self.teacher_email = teacher_email
         self.root.geometry("1530x890+0+0")
         self.root.title("Face_Recognition_system")
         self.root.configure(bg="white") 
         self.root.update_idletasks() 
         self.now_time_str = datetime.now().strftime("%H:%M:%S")
         date_str = datetime.now().strftime("%d/%m/%Y")
         img1=Image.open("IMAGE/1507720231phpbhjnB5.jpeg")
         img1=img1.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg1=ImageTk.PhotoImage(img1)
         f_lbl=Label(self.root,image=self.photoImg1)
         f_lbl.place(x=0,y=0,width=500,height=130)
         
         
         img2=Image.open("IMAGE/1_UTKLZLG80ly3_yvM_NwoGg.jpg")
         img2=img2.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg2=ImageTk.PhotoImage(img2)
         f_lbl=Label(self.root,image=self.photoImg2)
         f_lbl.place(x=500,y=0,width=500,height=130)
         
         
         img3=Image.open("IMAGE/web_img_0_16_10_2023_15_9_8.gif")
         img3=img3.resize((500,130),Image.Resampling.LANCZOS)
         self.photoImg3=ImageTk.PhotoImage(img3)
         f_lbl=Label(self.root,image=self.photoImg3)
         f_lbl.place(x=1000,y=0,width=500,height=130)
         
         img4=Image.open("IMAGE/istockphoto-1124560262-1024x1024 (3).jpg")
         img4=img4.resize((1500,900),Image.Resampling.LANCZOS)
         self.photoImg4=ImageTk.PhotoImage(img4)
         bg_img=Label(self.root,image=self.photoImg4)
         bg_img.place(x=0,y=130,width=1500,height=900)
         
         title_frame = Frame(bg_img, bg="white")
         title_frame.place(x=0, y=0, width=1530, height=45)
         
         self.time_lbl = Label(
    title_frame,
    font=("times new roman", 25, "bold"),
    bg="white",
    fg="green"
)
         self.time_lbl.place(x=0, y=5, width=250, height=35)
         
         
         
         self.title_lbl = Label(
    title_frame,
    text="FACE RECOGNITION ATTENDANCE SYSTEM",
    font=("times new roman", 30, "bold"),
    bg="white",
    fg="red"
)
         self.title_lbl.place(x=350, y=0, width=830, height=45)
         
         
         self.date_lbl = Label(
    title_frame,
    font=("times new roman", 25, "bold"),
    bg="white",
    fg="blue"
)
         self.date_lbl.place(x=1250, y=5, width=200, height=35)
         
         
       
         #student button
         img5=Image.open("IMAGE/concentrated-teen-students-casual-outfits-260nw-2250970323.webp.jpeg")
         img5=img5.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg5=ImageTk.PhotoImage(img5)
         
         b1=Button(bg_img,image=self.photoImg5,command=self.student_details,cursor="hand2")
         b1.place(x=160,y=100,width=220,height=220)
         
         b1_1=Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=160,y=300,width=220,height=40)

         img6=Image.open("IMAGE/face-recognition.jpg")
         img6=img6.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg6=ImageTk.PhotoImage(img6)
         b1=Button(bg_img,image=self.photoImg6,cursor="hand2",command=self.face_find)
         b1.place(x=460,y=100,width=220,height=220)
         b1_1=Button(bg_img,text="Face Detector",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=460,y=300,width=220,height=40)
         
         img7=Image.open("IMAGE/Isometric-businessman-use-face-scaning-to-unlock-smartphone-2048x2048.jpg")
         img7=img7.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg7=ImageTk.PhotoImage(img7)
         b1=Button(bg_img,image=self.photoImg7,cursor="hand2",command=self.attend)
         b1.place(x=760,y=100,width=220,height=220)
         b1_1=Button(bg_img,text="Student_dashboard",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=760,y=300,width=220,height=40)
     
         img8=Image.open("IMAGE/8cb81c61-4748-48d7-9d46-9d6d4b49ab0a.png")
         img8=img8.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg8=ImageTk.PhotoImage(img8)
         b1=Button(bg_img,image=self.photoImg8,cursor="hand2",command=self.at)
         b1.place(x=1060,y=100,width=220,height=220)
         b1_1=Button(bg_img,text="Attendance Report",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=1060,y=300,width=220,height=40)
         
         
         img9=Image.open("IMAGE/WhatsApp Image 2025-09-02 at 15.15.06.jpeg")
         img9=img9.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg9=ImageTk.PhotoImage(img9)
         b1=Button(bg_img,image=self.photoImg9,cursor="hand2",command=self.train_data)
         b1.place(x=160,y=400,width=220,height=220)
         b1_1=Button(bg_img,text="Train Data",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=160,y=600,width=220,height=40)

         img10=Image.open("IMAGE/WhatsApp Image 2025-09-02 at 15.17.51.jpeg")
         img10=img10.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg10=ImageTk.PhotoImage(img10)
         b1=Button(bg_img,image=self.photoImg10,cursor="hand2" ,command=self.open_img)
         b1.place(x=460,y=400,width=220,height=220)
         b1_1=Button(bg_img,text="Photos",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=460,y=600,width=220,height=40)
         
         img11=Image.open("IMAGE/hire-software-developer-services.png")
         img11=img11.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg11=ImageTk.PhotoImage(img11)
         b1=Button(bg_img,image=self.photoImg11,cursor="hand2",command=self.open_profile)
         b1.place(x=760,y=400,width=220,height=220)
         b1_1=Button(bg_img,text="Teacher_profile",cursor="hand2",command=self.open_profile,font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=760,y=600,width=220,height=40)

         img12=Image.open("IMAGE/WhatsApp Image 2025-09-02 at 15.27.10.jpeg")
         img12=img12.resize((220,220),Image.Resampling.LANCZOS)
         self.photoImg12=ImageTk.PhotoImage(img12)
         b1=Button(bg_img,image=self.photoImg12,cursor="hand2",command=self.root.destroy)
         b1.place(x=1060,y=400,width=220,height=220)
         b1_1=Button(bg_img,text="Exit",cursor="hand2",font=("times new roman",15,"bold"),bg="white",fg="red")
         b1_1.place(x=1060,y=600,width=220,height=40)
         
         self.update_time()

         #===============function button=============
        

"""
if __name__ =="__main__":
    root=Tk()
    obj=Face_Recognition_system(root,teacher_email="email")
    root.mainloop()
    

"""

def start_main_page(email):
    # Create a new window attached to existing root
    root = Tk()
    app = Face_Recognition_system(root, teacher_email=email)
    root.mainloop()
