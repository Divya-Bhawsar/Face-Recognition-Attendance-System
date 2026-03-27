from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import cv2
import os
import numpy as np
import mysql.connector
from datetime import datetime
from collections import deque, Counter
import csv
import time
import platform

last_mark_time = {}

class Face_Recognition :
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")
        # ---------- UI ----------
        title_lbl = Label(self.root, text="FACE RECOGNITION", font=("times new roman", 35, "bold"),
                          bg="white", fg="green")
        title_lbl.place(x=0, y=0, width=1530, height=45)

        back_btn = Button(title_lbl, text="Back", command=self.root.destroy,
                          font=("times new roman", 15, "bold"),
                          bg="white", fg="black", bd=2, relief=RIDGE, cursor="hand2")
        back_btn.place(x=1200, y=1, width=100, height=40)

        # left and right images (make sure files exist)
        try:
            img_left = Image.open("IMAGE/Working-of-Deep-Learning-in-Face-Recognition-jpg-webp.webp")
            img_left = img_left.resize((750, 750), Image.Resampling.LANCZOS)
            self.photoimg_left = ImageTk.PhotoImage(img_left)
            f_lbl = Label(self.root, image=self.photoimg_left)
            f_lbl.place(x=0, y=50, width=750, height=750)
        except Exception as e:
            print("Left image load error:", e)

        try:
            img_right = Image.open("IMAGE/facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-orig.webp")
            img_right = img_right.resize((950, 750), Image.Resampling.LANCZOS)
            self.photoimg_right = ImageTk.PhotoImage(img_right)
            f_lbl2 = Label(self.root, image=self.photoimg_right)
            f_lbl2.place(x=650, y=50, width=950, height=750)
        except Exception as e:
            print("Right image load error:", e)
            f_lbl2 = Label(self.root, text="", bg="white")
            f_lbl2.place(x=650, y=50, width=950, height=750)

        b1_1 = Button(f_lbl2, text="Face Recognition", cursor="hand2", command=self.face_recog,
                      font=("times new roman", 18, "bold"), bg="darkgreen", fg="black")
        b1_1.place(x=370, y=660, width=200, height=40)

        # ---------- CONFIG (change as needed) ----------
        self.CLASSIFIER_PATH = "classifier/classifier.xml"
        self.HAAR_PATH = "haarcascade_frontalface_default.xml"
        self.ATTENDANCE_CSV = "attendance.csv"

        # LBPH: predict -> distance. Lower = better.
        # Set threshold by testing (smaller -> stricter)
        self.DISTANCE_THRESHOLD = 50.0   # tune this (lower = stricter)
        self.SMOOTHING_FRAMES = 12       # smoothing buffer (not used for locking, but kept)
        self.ATTENDANCE_DEBOUNCE_SEC = 3 # seconds before re-marking same id

        # LOCK system tuning
        self.LOCK_FRAMES = 12            # how many consecutive frames to confirm & lock an id
        self.UNLOCK_TIMEOUT = 2.0        # seconds of not-seen (or bad confidence) to unlock

        # DB config
        self.DB_CONFIG = {
            "host": "localhost",
            "user": "root",
            "password": "diya7067",   # change as per your setup
            "database": "face_recoginition"  # check spelling matches your DB
        }

        # cache student info to avoid DB hits each frame
        self.student_cache = {}  # id -> (Name, Roll_no, Dep)

        # Lock system state
        self.locked_id = None
        self.lock_counter = 0
        self.last_candidate = None
        self.locked_at = 0.0  # last time we confirmed locked id as seen

    # ---------------- Helper: DB ----------------
    def connect_db(self):
        try:
            conn = mysql.connector.connect(**self.DB_CONFIG)
            return conn
        except mysql.connector.Error as err:
            print("DB connection error:", err)
            return None

    def load_student_from_db(self, sid):
        # Check cache first
        if sid in self.student_cache:
            return self.student_cache[sid]

        conn = self.connect_db()
        if conn is None:
            return None
        try:
            cursor = conn.cursor()
            # adapt queries to your actual table/column names
            cursor.execute("SELECT Name, Roll_no, Dep FROM student WHERE Student_id=%s", (sid,))
            row = cursor.fetchone()
            if row:
                name, roll, dep = row
                self.student_cache[sid] = (name, roll, dep)
                return (name, roll, dep)
            else:
                return None
        except Exception as e:
            print("DB query error:", e)
            return None
        finally:
            try:
                cursor.close()
                conn.close()
            except:
                pass

    def save_attendance_db(self, sid, name):
        conn = self.connect_db()
        if conn is None:
            return False
        try:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO attendance (id, name, date_time) VALUES (%s, %s, %s)",
                           (sid, name, datetime.now()))
            conn.commit()
            return True
        except Exception as e:
            print("DB insert error:", e)
            return False
        finally:
            try:
                cursor.close()
                conn.close()
            except:
                pass

    # -------------- Attendance CSV / Mark --------------
    def ensure_csv_header(self):
        # create file with header if not exists
        if not os.path.exists(self.ATTENDANCE_CSV):
            with open(self.ATTENDANCE_CSV, "w", newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["Roll", "Name", "Department", "Time", "Date", "Status"])
    def save_attendance_db(self, sid, name):
        """Insert attendance into MySQL database."""
        try:
             conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="diya7067",
            database="face_recoginition"
           )
             cursor = conn.cursor()

             now = datetime.now()
             att_time = now.strftime("%H:%M:%S")
             att_date = now.strftime("%d/%m/%Y")

             query = "INSERT INTO attendance (student_id, name, time, date, status) VALUES (%s, %s, %s, %s, %s)"
             values = (sid, name, att_time, att_date, "Present")

             cursor.execute(query, values)
             conn.commit()
             conn.close()
             return True

        except Exception as e:
           print("DB insert error:", e)
           return False

    def mark_attendance(self, sid, roll, name, dep, img=None, x=0, y=0, w=0, h=0):
        """
        Marks attendance if not already marked today (with short debounce)
        Draws a rectangle and status text on img if provided.
        """
        self.ensure_csv_header()
        now = datetime.now()
        today_date = now.strftime("%d/%m/%Y")
        current_time = now.strftime("%H:%M:%S")

        # read existing attendance lines (only small file assumed)
        attendance_today = False
        try:
            with open(self.ATTENDANCE_CSV, "r", newline='', encoding='utf-8') as f:
                reader = csv.reader(f)
                next(reader, None)  # skip header
                for row in reader:
                    if len(row) >= 5:
                        r_roll, r_name, r_dep, r_time, r_date = row[:5]
                        if r_roll == str(roll) and r_date == today_date:
                            attendance_today = True
                            break
        except Exception as e:
            print("CSV read error:", e)

        # stamp duration debounce (seconds)
        STAMP_DURATION = self.ATTENDANCE_DEBOUNCE_SEC

        if not attendance_today:
            # append new attendance
            try:
                with open(self.ATTENDANCE_CSV, "a", newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow([roll, name, dep, current_time, today_date, "Present"])
                # optional DB save (best-effort)
                saved = self.save_attendance_db(sid, name)
                if not saved:
                    print("Attendance saved to CSV but DB insert failed (or DB not available).")

                last_mark_time[str(sid)] = datetime.now()
                # beep if available
                
                # draw 'Attendance Marked' on img under face if image provided
                if img is not None and w > 0:
                    try:
                        cv2.rectangle(img, (x, y + h + 5), (x + w, y + h + 35), (0, 255, 0), -1)
                        cv2.putText(img, "| Attendance Marked: PRESENT", (x + 5, y + h + 27),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 0, 0), 2)
                    except Exception:
                        pass

            except Exception as e:
                print("CSV write error:", e)
        else:
            # If already marked today, show a short notice (but allow stamp-duration recent message)
            prev = last_mark_time.get(str(sid))
            if prev:
                elapsed = (datetime.now() - prev).total_seconds()
                if elapsed < STAMP_DURATION:
                    if img is not None and w > 0:
                      # Background rectangle (GREEN – Present)
                         cv2.rectangle(
    img,
    (x, y + h + 5),
    (x + w, y + h + 40),
    (0, 200, 0),   # Dark green
    -1
)

# Text on rectangle
                         cv2.putText(
    img,
    "PRESENT",
    (x + 8, y + h + 32),
    cv2.FONT_HERSHEY_DUPLEX,
    0.8,           # Font size
    (255, 255, 255),  # White text
    2,
    cv2.LINE_AA    # Smooth text
)

                         return
            if img is not None and w > 0:
                cv2.rectangle(img, (x, y + h + 5), (x + w, y + h + 35), (255, 255, 0), -1)
                cv2.putText(img, "| Already Marked Today", (x + 5, y + h + 27),
                            cv2.FONT_HERSHEY_COMPLEX, 0.6, (0, 0, 0), 2)

    # -------------- Face Recognition --------------
    def face_recog(self):
        # checks
        if not os.path.exists(self.CLASSIFIER_PATH):
            messagebox.showerror("Error", f"{self.CLASSIFIER_PATH} not found! Train data first.", parent=self.root)
            return
        if not os.path.exists(self.HAAR_PATH):
            messagebox.showerror("Error", f"{self.HAAR_PATH} not found!", parent=self.root)
            return

        # load cascade and recognizer
        faceCascade = cv2.CascadeClassifier(self.HAAR_PATH)
        try:
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.read(self.CLASSIFIER_PATH)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load classifier: {e}", parent=self.root)
            return

        video_cap = cv2.VideoCapture(0)
        if not video_cap.isOpened():
            messagebox.showerror("Error", "Could not open camera!", parent=self.root)
            return

        # set some camera properties (optional)
        video_cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        video_cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

        print("Starting recognition... press 'q' or Enter to stop")
        frame_count = 0

        while True:
            ret, img = video_cap.read()
            if not ret:
                print("Camera frame grab failed")
                break
            frame_count += 1
            now_time = time.time()

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(50,50))
            now_time_str = datetime.now().strftime("%I:%M:%S %p")
            date_str = datetime.now().strftime("%d/%m/%Y")
            cv2.putText(img, f"{now_time_str}", (20, 460), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,255), 2, cv2.LINE_AA)
            cv2.putText(img, f"{date_str}", (450, 460), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,200,255), 2, cv2.LINE_AA)

# ... rest of your recognition + drawing code

            if len(faces) > 0:
                # pick largest face (most likely primary)
                faces_sorted = sorted(faces, key=lambda r: r[2]*r[3], reverse=True)
                (x, y, w, h) = faces_sorted[0]
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

                # predict
                try:
                    sid, distance = clf.predict(gray[y:y+h, x:x+w])
                except Exception as e:
                    print("Predict error:", e)
                    sid, distance = None, None

                # convert distance -> "goodness" (lower distance is better)
                # decide if this detection is acceptable
                is_good = (distance is not None and distance <= self.DISTANCE_THRESHOLD)

                # LOCK LOGIC
                if self.locked_id is None:
                    # we don't have a locked id yet; try to lock when same candidate repeats
                    if is_good and sid is not None:
                        if self.last_candidate == sid:
                            self.lock_counter += 1
                        else:
                            self.last_candidate = sid
                            self.lock_counter = 1

                        # when seen consistently across LOCK_FRAMES, lock it
                        if self.lock_counter >= self.LOCK_FRAMES:
                            self.locked_id = sid
                            self.locked_at = now_time
                            print(f"[LOCK] ID locked: {self.locked_id}")
                    else:
                        # bad detection: reset candidate count
                        self.last_candidate = None
                        self.lock_counter = 0
                else:
                    # we have a locked id; update its last seen time if detection matches & is good
                    if is_good and sid == self.locked_id:
                        self.locked_at = now_time
                    else:
                        # if locked_id not seen recently, unlock
                        if (now_time - self.locked_at) > self.UNLOCK_TIMEOUT:
                            print(f"[UNLOCK] ID unlocked (timeout): {self.locked_id}")
                            self.locked_id = None
                            self.lock_counter = 0
                            self.last_candidate = None

                # decide display_id: only show when locked (to avoid flicker)
                display_id = self.locked_id

                if display_id is not None:
                    # fetch cached student info
                    student = self.load_student_from_db(display_id)
                    if student:
                        name, roll, dep = student
                        # put text
                        cv2.putText(img, f"ID: {display_id}", (x, y - 80),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255,255,255), 2)
                        cv2.putText(img, f"Roll: {roll}", (x, y - 55),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255,255,255), 2)
                        cv2.putText(img, f"Name: {name}", (x, y - 30),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255,255,255), 2)
                        cv2.putText(img, f"Dept: {dep}", (x, y - 5),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255,255,255), 2)

                        # Attendance: mark once (mark_attendance handles per-day check)
                        # Only mark when just locked (so we avoid repeated marks while locked)
                        # Use locked_at to check if we just locked in last 1 second
                        if abs(now_time - self.locked_at) < 1.5:
                            # mark attendance and show confirmation on image
                            self.mark_attendance(display_id, roll, name, dep, img, x, y, w, h)
                    else:
                        cv2.putText(img, f"Unknown ID {display_id}", (x, y - 10),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (0,0,255), 2)
                else:
                    # not locked yet -> show inviting text or partial candidate (optional)
                    if is_good and sid is not None:
                        cv2.putText(img, f"Identifying...", (x, y - 10),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (200,200,0), 2)
                    else:
                        cv2.putText(img, "Unknown Face", (x, y - 10),
                                    cv2.FONT_HERSHEY_COMPLEX, 0.7, (255,255,255), 2)

            else:
                # no face detected: if locked id exists, check timeout -> unlock if expired
                if self.locked_id is not None:
                    now_time = time.time()
                    if (now_time - self.locked_at) > self.UNLOCK_TIMEOUT:
                        print(f"[UNLOCK] ID unlocked (no face): {self.locked_id}")
                        self.locked_id = None
                        self.lock_counter = 0
                        self.last_candidate = None

            # draw frame count (optional)
            cv2.putText(img, f"Frames: {frame_count}", (10, 30),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

            cv2.imshow("Welcome To Face Recognition", img)
            key = cv2.waitKey(1) & 0xFF
            if key == 13 or key == ord('q'):  # Enter or 'q'
                break

        video_cap.release()
        cv2.destroyAllWindows()
        print("Recognition stopped.")

# ---------- run if main ----------
if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop() 