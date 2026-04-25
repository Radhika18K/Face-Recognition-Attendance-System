# main.py
from tkinter import *
from PIL import Image, ImageTk
import os
from student import Student
from train import Train
from face_recognition_module import Face_Recognition
from attendance_module import AttendanceViewer

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.state('zoomed')
        self.root.title("Face Recognition System")

        # top image (use fallback if not found)
        top_img_path = r"F:\vs\Face Recognition\images\top_nav.png"
        
        img = Image.open(top_img_path)
        img = img.resize((1290, 160), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=1290, height=160)

       # background image 
        bg_img_path = r"F:\vs\Face Recognition\images\whiteBG.jpg"

        img2 = Image.open(bg_img_path)
        img2 = img2.resize((1290, 710), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=130, width=1290, height=520)
        
        # Load icons 
        self.icon1 = ImageTk.PhotoImage(Image.open(r"F:\vs\Face Recognition\images\student_details.jpg").resize((200, 200)))
        self.icon2 = ImageTk.PhotoImage(Image.open(r"F:\vs\Face Recognition\images\face_rec.jpg").resize((200, 200)))
        self.icon3 = ImageTk.PhotoImage(Image.open(r"F:\vs\Face Recognition\images\tarin_data.jpg").resize((200, 200)))
        self.icon4 = ImageTk.PhotoImage(Image.open(r"F:\vs\Face Recognition\images\attendance.jpg").resize((200, 200)))

        # title
        title_lbl = Label(self.root, text="FACE  RECOGNITION  ATTENDENCE  SYSTEM  SYSTEM",
                          font=("times new roman", 28, "bold"), bg="white", fg="dark blue")
        title_lbl.place(x=0, y=130, width=1290, height=35)

        # helper to load icon 
        def load_icon(name):
            p = os.path.join(os.getcwd(), "images", name)
            try:
                im = Image.open(p).resize((220, 220), Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(im)
            except Exception:
                return None

        # Student Details
        b1 = Button(bg_img, image=self.icon1, command=self.student_details, cursor="hand2")
        b1.image =self.icon1
        b1.place(x=350, y=60, width=200, height=200)

        b1_1 = Button(bg_img, text="Student Details", command=self.student_details, cursor="hand2",
              font=("times new roman", 15, "bold"), fg="darkblue")
        b1_1.place(x=350, y=50, width=200, height=35)

        #Face Recognition
        b2 = Button(bg_img, image=self.icon2,cursor="hand2", command=self.face_recognition)
        b2.image =self.icon2
        b2.place(x=725, y=60, width=200, height=200)

        b2_1 = Button(bg_img, text="Face Recognition", cursor="hand2",
                    font=("times new roman", 15, "bold"), fg="darkblue",
                    command=self.face_recognition)
        b2_1.place(x=725, y=50, width=200, height=35)


        # Train Data
        b3 = Button(bg_img,image=self.icon3, cursor="hand2", command=self.train_data)
        b3.image = self.icon3
        b3.place(x=350, y=300, width=200, height=200)

        b3_1 = Button(bg_img, text="Train Data", cursor="hand2",
                    font=("times new roman", 15, "bold"),fg="darkblue",
                    command=self.train_data)
        b3_1.place(x=350, y=290, width=200, height=35)

        # Attendance (placeholder)
        b4 = Button(bg_img, image=self.icon4, cursor="hand2",command=self.attendance )#command=self.attendance_page
        b4.image = self.icon4
        b4.place(x=725, y=300, width=200, height=200)

        b4_1 = Button(bg_img,text="Attendance", cursor="hand2",
                    font=("times new roman", 15, "bold"), fg="darkblue",command=self.attendance)#command=self.attendance_page
        b4_1.place(x=725, y=290, width=200, height=35)
        
        exit_img_path =r"F:\\vs\\Face Recognition\\images\\exit.png"

        exit_img = Image.open(exit_img_path)
        exit_img = exit_img.resize((60, 60), Image.Resampling.LANCZOS)
        self.exit_photo = ImageTk.PhotoImage(exit_img)

        exit_btn = Button(
            bg_img,
            image=self.exit_photo,
            cursor="hand2",
            bd=0,
            highlightthickness=0,
            bg="white",
            activebackground="white",
            command=self.root.quit
        )

        exit_btn.place(x=1150, y=450, width=60, height=60)

            
        
    #*************Function Buttons**********
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)
        
    def attendance(self):
        self.new_window = Toplevel(self.root)
        self.app = AttendanceViewer(self.new_window)

    def exit_app(self):
        self.root.destroy()


if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
