# student.py
from tkinter import *
from tkinter import ttk, messagebox
import mysql.connector
import cv2
import os

class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1270x650+0+0")
        self.root.title("Student Management")

        # ===== Variables =====
        self.var_roll = StringVar()
        self.var_name = StringVar()
        self.var_div = StringVar()

        # ===== Title =====
        title_lbl = Label(self.root, text="Student Details", font=("times new roman", 28, "bold"),
                          bg="white", fg="dark blue")
        title_lbl.place(x=0, y=0, width=1270, height=45)

        # ===== Left Frame =====
        Left_frame = LabelFrame(self.root, bd=5, relief=RIDGE, text="Student Information",
                                font=("times new roman", 12, "bold"))
        Left_frame.place(x=10, y=60, width=500, height=560)

        # Roll
        lbl_roll = Label(Left_frame, text="Roll No:", font=("times new roman", 14))
        lbl_roll.grid(row=1, column=0, padx=10, pady=10, sticky=W)
        entry_roll = Entry(Left_frame, textvariable=self.var_roll, font=("times new roman", 14), width=20)
        entry_roll.grid(row=1, column=1, padx=10, pady=10, sticky=W)

        # Name
        lbl_name = Label(Left_frame, text="Name:", font=("times new roman", 14))
        lbl_name.grid(row=2, column=0, padx=10, pady=10, sticky=W)
        entry_name = Entry(Left_frame, textvariable=self.var_name, font=("times new roman", 14), width=20)
        entry_name.grid(row=2, column=1, padx=10, pady=10, sticky=W)

        # Division
        lbl_div = Label(Left_frame, text="Division:", font=("times new roman", 14))
        lbl_div.grid(row=3, column=0, padx=10, pady=10, sticky=W)
        entry_div = Entry(Left_frame, textvariable=self.var_div, font=("times new roman", 14), width=20)
        entry_div.grid(row=3, column=1, padx=10, pady=10, sticky=W)

        # Buttons Frame
        btn_frame = Frame(Left_frame, bd=2, relief=RIDGE)
        btn_frame.place(x=10, y=300, width=470, height=120)

        save_btn = Button(btn_frame, text="Save", command=self.add_data, width=15,
                          font=("times new roman", 13, "bold"))
        save_btn.grid(row=0, column=0, padx=10, pady=10)

        update_btn = Button(btn_frame, text="Update", command=self.update_data, width=15,
                            font=("times new roman", 13, "bold"))
        update_btn.grid(row=0, column=1, padx=10, pady=10)

        delete_btn = Button(btn_frame, text="Delete", command=self.delete_data, width=15,
                            font=("times new roman", 13, "bold"))
        delete_btn.grid(row=1, column=0, padx=10, pady=10)
        
        exit_btn = Button(btn_frame, text="Exit", command=self.exit_data, width=15,
                            font=("times new roman", 13, "bold"))
        exit_btn.grid(row=1, column=1, padx=10, pady=10)


        photo_btn = Button(Left_frame, text="Take Photo Sample", command=self.generate_dataset, width=30,
                           font=("times new roman", 13, "bold"), bg="lightblue", fg="darkblue")
        photo_btn.place(x=10, y=430)

        # ===== Right Frame =====
        Right_frame = LabelFrame(self.root, bd=5, relief=RIDGE, text="Student Details Table",
                                 font=("times new roman", 12, "bold"))
        Right_frame.place(x=520, y=60, width=740, height=560)

        scroll_x = ttk.Scrollbar(Right_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(Right_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(Right_frame,
                                          columns=("roll", "name", "div"),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        # self.student_table.heading("id", text="Student ID")
        self.student_table.heading("roll", text="Roll No")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("div", text="Division")

        self.student_table["show"] = "headings"

        self.student_table.column("roll", width=120)
        self.student_table.column("name", width=200)
        self.student_table.column("div", width=100)

        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    # ================= Add Data =================
    def add_data(self):
        if self.var_roll.get().strip() == "" or self.var_name.get().strip() == "":
            messagebox.showerror("Error", "Roll and Name are required")
            return
        
        try: 
            roll_int = int(self.var_roll.get().strip()) 
        except ValueError: 
            messagebox.showerror("Error", "Roll number must be numeric") 
            return

        try:
            conn = mysql.connector.connect(host="localhost", user="root",
                                           password="1865@RSql", database="face_recog")
            cursor = conn.cursor()
            cursor.execute("INSERT INTO student (Roll, Name, Division) VALUES (%s, %s, %s)",
                           (roll_int,
                            self.var_name.get().strip(),
                            self.var_div.get().strip()))
            conn.commit()
            conn.close()

            self.fetch_data()
            messagebox.showinfo("Success", f"Student added successfully.")

        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {e}")

    # ================= Fetch Data =================
    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root",
                                           password="1865@RSql", database="face_recog")
            cursor = conn.cursor()
            cursor.execute("SELECT Roll, Name, Division FROM student")
            data = cursor.fetchall()
            conn.close()

            self.student_table.delete(*self.student_table.get_children())
            for row in data:
                self.student_table.insert("", END, values=row)
        except Exception as e:
            messagebox.showerror("Error", f"Database Error: {e}")

    # ================= Get Selected Row =================
    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        if not cursor_focus:
            return
        content = self.student_table.item(cursor_focus)
        row = content.get("values", [])
        if not row:
            return

        # self.var_student_id.set(row[0])
        self.var_roll.set(row[0])
        self.var_name.set(row[1])
        self.var_div.set(row[2])

    # ================= Update Data =================
    def update_data(self):
        if self.var_roll.get().strip() == "":
            messagebox.showerror("Error", "Select a student to update.")
            return
        
        try: 
            roll_int = int(self.var_roll.get().strip()) 
        except ValueError:
            messagebox.showerror("Error", "Roll number must be numeric") 
            return
        try:
            conn = mysql.connector.connect(host="localhost", user="root",
                                           password="1865@RSql", database="face_recog")
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE student SET  Name=%s, Division=%s WHERE Roll=%s
            """, ( self.var_name.get().strip(),
                  self.var_div.get().strip(),
                  roll_int
                  ))
            conn.commit()
            conn.close()
            self.fetch_data()
            messagebox.showinfo("Success", "Record updated successfully")

        except Exception as e:
            messagebox.showerror("Error", f"Update failed: {e}")

    # ================= Delete Data =================
    def delete_data(self):
        if self.var_roll.get().strip() == "":
            messagebox.showerror("Error", "Select a student to delete.")
            return
        
        try: 
            roll_int = int(self.var_roll.get().strip()) 
        except ValueError: 
            messagebox.showerror("Error", "Roll number must be numeric") 
            return
        try:
            ans = messagebox.askyesno("Confirm", "Do you really want to delete this record?")
            if not ans:
                return
            conn = mysql.connector.connect(host="localhost", user="root",
                                           password="1865@RSql", database="face_recog")
            cursor = conn.cursor()
            cursor.execute("DELETE FROM student WHERE Roll=%s", (roll_int,))
            conn.commit()
            conn.close()
            self.fetch_data()
            messagebox.showinfo("Success", "Record deleted successfully")

        except Exception as e:
            messagebox.showerror("Error", f"Delete failed: {e}")
            
    # =============== Exit Data ===========
    def exit_data(self):
        self.root.destroy()


    # ================= Generate Photo Samples =================
    def generate_dataset(self):
        # require a saved student (Student_ID present)
        if self.var_roll.get().strip() == "":
            messagebox.showerror("Error", "Please save the student first. Student Roll Number is required.")
            return

        student_roll = self.var_roll.get().strip()
        try:
            student_roll_int = int(student_roll)
        except ValueError:
            messagebox.showerror("Error", "Student Roll Number must be numeric.")
            return

        # Create data folder if missing
        data_dir = os.path.join(os.getcwd(), "data")
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)

        cam = cv2.VideoCapture(0)
        if not cam.isOpened():
            messagebox.showerror("Error", "Could not open webcam.")
            return

        img_id = 0
        face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

        try:
            while True:
                ret, frame = cam.read()
                if not ret:
                    break
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_detector.detectMultiScale(gray, 1.3, 5)

                for (x, y, w, h) in faces:
                    img_id += 1
                    face_img = gray[y:y + h, x:x + w]
                    filename = os.path.join(data_dir, f"User.{student_roll}.{img_id}.jpg")
                    cv2.imwrite(filename, face_img)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

                cv2.imshow("Capturing Photos", frame)
                if (cv2.waitKey(1) & 0xFF) == 13 or img_id >= 50:  # Enter or 50 images
                    break
        finally:
            cam.release()
            cv2.destroyAllWindows()

        messagebox.showinfo("Result", f"Captured images for Student Roll Number {student_roll_int}.")

# Run for debug
if __name__ == "__main__":
    root = Tk()
    app = Student(root)
    root.mainloop()
