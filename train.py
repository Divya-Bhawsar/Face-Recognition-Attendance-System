from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import os
import numpy as np

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x890+0+0")
        self.root.title("Face Recognition Attendance System - Train Model")
        self.root.configure(bg="white")
        
        # Top title with back button
        title_frame = Frame(self.root, bg="white", bd=0)
        title_frame.place(x=0, y=0, width=1530, height=80)
        
        title_lbl = Label(title_frame, text="Photo Sample Training", 
                         font=("Arial Black", 35, "bold"), 
                            bg="#0f3460", fg="white")
        title_lbl.place(x=0, y=0,width=1530, height=70)
         
        # Back button
        back_btn = Button(title_frame, text="Back", command=self.root.destroy,
                         font=("times new roman", 15, "bold"), 
                         bg="white", fg="black", bd=2, relief=RIDGE, cursor="hand2")
        back_btn.place(x=1200, y=20, width=100, height=40)
        
        # Main content area
        main_frame = Frame(self.root, bg="#1a1a2e")
        main_frame.place(x=0, y=70, width=1530, height=810)
        
        # Top section with 3 face recognition images
        top_frame = Frame(main_frame)
        top_frame.place(x=0, y=0, width=1530, height=200)
        
        # Face 1 - Orange frame
        img_face1 = Image.open("IMAGE/images (1).jpeg")
        img_face1 = img_face1.resize((490, 200), Image.Resampling.LANCZOS)
        self.photoImg_face1 = ImageTk.PhotoImage(img_face1)
        face1_lbl = Label(top_frame, image=self.photoImg_face1, bd=3, relief=SOLID)
        face1_lbl.place(x=0, y=0, width=490, height=200)
        # Face 2 - Yellow fram
        img_face2 = Image.open("IMAGE/training data.png")
        img_face2 = img_face2.resize((500, 200), Image.Resampling.LANCZOS)
        self.photoImg_face2 = ImageTk.PhotoImage(img_face2)
        face2_lbl = Label(top_frame, image=self.photoImg_face2, bd=3, relief=SOLID,
                       )
        face2_lbl.place(x=480, y=0, width=490, height=200)

        img_face3 = Image.open("IMAGE/how-to-become-a-data-scientist.jpg")
        img_face3 = img_face3.resize((500, 200), Image.Resampling.LANCZOS)
        self.photoImg_face3 = ImageTk.PhotoImage(img_face3)
        face3_lbl = Label(top_frame, image=self.photoImg_face3, bd=3, relief=SOLID,
                       )
        face3_lbl.place(x=960, y=0, width=490, height=200)
       
       
        
        # Bottom section with photo collage
        bottom_frame = Frame(main_frame, bg="white")
        bottom_frame.place(x=0, y=200, width=1530, height=600)
        
        # Photo collage background
        img_collage = Image.open("IMAGE/what-makes-training-data-ideal-for-robust-ai-development.webp")
        img_collage = img_collage.resize((1530, 600), Image.Resampling.LANCZOS)
        self.photoImg_collage = ImageTk.PhotoImage(img_collage)
        collage_lbl = Label(bottom_frame, image=self.photoImg_collage)
        collage_lbl.place(x=0, y=0, width=1530, height=600)
        # Overlay frame for buttons and status
        
        overlay_frame = Frame(bottom_frame, bg="white", bd=3, relief=RIDGE)
        overlay_frame.place(x=400, y=80, width=700, height=400)
        
        # Status label
        self.status_label = Label(overlay_frame, text="Ready to Train Model", 
                                 font=("times new roman", 19, "bold"), 
                                 bg="white", fg="green")
        self.status_label.pack(pady=20)
        
        # Progress label
        self.progress_label = Label(overlay_frame, text="", 
                                   font=("times new roman", 12), 
                                   bg="white", fg="blue", wraplength=650)
        self.progress_label.pack(pady=10)
        
        # Info text
        info_label = Label(overlay_frame, 
                          text="Click the button below to train the face recognition model\nwith all captured photo samples from students",
                          font=("times new roman", 16), bg="white", fg="black",
                          justify=CENTER)
        info_label.pack(pady=7)
        
        # Train button
        train_btn = Button(overlay_frame, text="🚀 TRAIN DATA", 
                          command=self.train_classifier,
                          font=("Arial Black", 17, "bold"), 
                          bg="#0f3460", fg="black", 
                          cursor="hand2", bd=0, 
                          height=2, width=25)
        train_btn.pack(pady=15)
        
        # Stats frame
        self.stats_frame = Frame(overlay_frame, bg="white")
        self.stats_frame.pack(pady=5)
        
        self.stats_label = Label(self.stats_frame, text="", 
                                font=("times new roman", 10, "bold"), 
                                bg="white", fg="#0f3460")
        self.stats_label.pack()
    
    def train_classifier(self):
        """Train the face recognition classifier"""
        data_dir = "data"
        # Check if data directory exists
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", 
                               "Data directory not found!\n\nPlease capture face samples first using Student Management.", 
                               parent=self.root)
            return
        
        # Check if there are any images
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) 
                if file.endswith('.jpg') or file.endswith('.png')]
        
        if len(path) == 0:
            messagebox.showerror("Error", 
                               "No training images found!\n\nPlease capture face samples first.", 
                               parent=self.root)
            return
        
        try:
            self.status_label.config(text="⏳ Training in Progress...", fg="orange")
            self.progress_label.config(text="Loading face samples from data folder...")
            self.root.update()
            
            faces = []
            ids = []
            processed_count = 0
            
            # Load all face images and extract IDs
            for image_path in path:
                try:
                    # Read image in grayscale
                    img = Image.open(image_path).convert('L')  # Convert to grayscale
                    imageNp = np.array(img, 'uint8')
                    
                    # Extract ID from filename (format: user.ID.number.jpg)
                    filename = os.path.split(image_path)[1]
                    id = int(filename.split('.')[1])
                    
                    faces.append(imageNp)
                    ids.append(id)
                    processed_count += 1
                    
                    # Show progress every 10 images
                    if processed_count % 10 == 0:
                        self.progress_label.config(
                            text=f"Processing images... {processed_count}/{len(path)} completed"
                        )
                        self.root.update()
                        
                except Exception as img_error:
                    print(f"Error processing {image_path}: {img_error}")
                    continue
            
            if len(faces) == 0:
                messagebox.showerror("Error", "No valid face images found!", parent=self.root)
                self.status_label.config(text="Ready to Train Model", fg="green")
                self.progress_label.config(text="")
                return
            
            ids = np.array(ids)
            unique_students = len(set(ids))
            
            # Train the classifier
            self.progress_label.config(text="Training LBPH Face Recognizer... This may take a moment...")
            self.root.update()
            
            # Create LBPH Face Recognizer
            clf = cv2.face.LBPHFaceRecognizer_create()
            clf.train(faces, ids)
            
            # Create classifier directory if not exists
            if not os.path.exists("classifier"):
                os.makedirs("classifier")
            
            # Save the trained classifier
            clf.write("classifier/classifier.xml")
            
            # Update status
            self.status_label.config(text="✅ Training Completed Successfully!", fg="green")
            self.progress_label.config(text="Face recognition model trained and saved successfully!")
            self.stats_label.config(
                text=f"📊 Statistics: {len(faces)} images trained | {unique_students} unique students | Model: LBPH"
            )
            
            messagebox.showinfo("Training Complete", 
                              f"Face Recognition Model Trained Successfully!\n\n"
                              f"📊 Training Statistics:\n"
                              f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
                              f"✓ Total Images Processed: {len(faces)}\n"
                              f"✓ Unique Students: {unique_students}\n"
                              f"✓ Algorithm: LBPH Face Recognizer\n"
                              f"✓ Model Saved: classifier/classifier.xml\n\n"
                              f"The system is now ready for face recognition attendance!", 
                              parent=self.root)
            
        except Exception as es:
            self.status_label.config(text="❌ Training Failed!", fg="red")
            self.progress_label.config(text="An error occurred during training")
            self.stats_label.config(text="")
            messagebox.showerror("Training Error", 
                               f"Training failed due to an error:\n\n{str(es)}\n\n"
                               f"Please check:\n"
                               f"• OpenCV is properly installed\n"
                               f"• Face samples are valid images\n"
                               f"• Sufficient permissions to write files", 
                               parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()