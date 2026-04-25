# face_recognition.py
import cv2
import numpy as np
from tkinter import *
from tkinter import messagebox
import mysql.connector
import os
from openpyxl import Workbook, load_workbook
from datetime import datetime

class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("700x500")
        self.root.title("Face Recognition")
        
        
        title = Label(self.root, text="FACE RECOGNITION",
                      font=("times new roman", 20, "bold"),
                      bg="darkblue", fg="white")
        title.pack(side=TOP, fill=X)

        btn = Button(
            self.root, text="Start Recognition",
            command=self.start_recognition,
            font=("times new roman", 15, "bold"),
            bg="dark blue", fg="white"
        )
        btn.pack(pady=190)

        self.att_dir = os.path.join(os.getcwd(), "attendance")
        if not os.path.exists(self.att_dir):
            os.makedirs(self.att_dir)

    # ---------------- Attendance File Path ----------------
    def _attendance_file_path(self):
        now = datetime.now()
        month = now.strftime("%B")
        year = now.strftime("%Y")
        return os.path.join(self.att_dir, f"Attendance_{month}_{year}.xlsx")

    # ---------------- Check if already marked -------------
    def attendance_already_marked(self, roll):
        file_path = self._attendance_file_path()
        if not os.path.exists(file_path):
            return False

        wb = load_workbook(file_path)
        ws = wb.active
        today = datetime.now().day
        col = 3 + today

        for r in range(2, ws.max_row + 1):
            if str(ws.cell(row=r, column=2).value) == str(roll):
                return ws.cell(row=r, column=col).value == "P"
        return False

    # ---------------- Save Attendance ----------------------
    def save_attendance_excel(self, roll, name):
        file_path = self._attendance_file_path()
        today = datetime.now().day
        col = 3 + today

        if not os.path.exists(file_path):
            wb = Workbook()
            ws = wb.active
            ws.title = "Attendance"

            headers = ["SR No", "Roll", "Name"] + [str(i) for i in range(1, 32)]
            ws.append(headers)
            wb.save(file_path)

        wb = load_workbook(file_path)
        ws = wb.active

        row = None
        for r in range(2, ws.max_row + 1):
            if str(ws.cell(row=r, column=2).value) == str(roll):
                row = r
                break

        if row is None:
            row = ws.max_row + 1
            ws.cell(row=row, column=1).value = row - 1
            ws.cell(row=row, column=2).value = roll
            ws.cell(row=row, column=3).value = name

        ws.cell(row=row, column=col).value = "P"
        wb.save(file_path)

    # ===================== START RECOGNITION ======================
    def start_recognition(self):

        model_path = "classifier.xml"
        if not os.path.exists(model_path):
            messagebox.showerror("Error", "Please train first!.")
            return

        # Haar Cascade
        faceCascade = cv2.CascadeClassifier(cv2.data.haarcascades +
                                            "haarcascade_frontalface_default.xml")

        # LBPH recognizer
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read(model_path)

        cap = cv2.VideoCapture(0)
        marked_this_run = set()

        try:
            while True:
                ret, img = cap.read()
                if not ret:
                    break

                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

                faces = faceCascade.detectMultiScale(
                    gray,
                    scaleFactor=1.1,
                    minNeighbors=8,
                    minSize=(120, 120)
                )

                # ----- Detect only the LARGEST face -------
                if len(faces) > 0:
                    faces = sorted(faces, key=lambda f: f[2] * f[3], reverse=True)
                    faces = [faces[0]]

                for (x, y, w, h) in faces:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 0), 2)

                    try:
                        id_pred, confidence = clf.predict(gray[y:y + h, x:x + w])
                    except:
                        id_pred, confidence = None, 999

                    roll = "Unknown"
                    name = "Unknown"

                    # STRICT threshold (prevents wrong recognition)
                    if id_pred is not None and confidence < 50:
                        try:
                            connection = mysql.connector.connect(
                                host="localhost",
                                user="root",
                                password="1865@RSql",   # Your password
                                database="face_recog"
                            )
                            cursor = connection.cursor()
                            cursor.execute("SELECT Roll, Name FROM student WHERE Roll=%s", (id_pred,))
                            result = cursor.fetchone()
                            if result:
                                roll, name = result
                            connection.close()
                        except Exception as e:
                            print("DB error:", e)

                    # Attendance marking
                    if confidence < 50 and roll != "Unknown":
                        if roll not in marked_this_run and not self.attendance_already_marked(roll):
                            self.save_attendance_excel(roll, name)
                            marked_this_run.add(roll)
                            cv2.putText(img, f"{name} - {roll}", (x, y - 10),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
                        else:
                            cv2.putText(img, f"{name} - {roll}", (x, y - 10),
                                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
                    else:
                        cv2.putText(img, "Unknown", (x, y - 10),
                                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

                cv2.imshow("Face Recognition", img)

                if cv2.waitKey(1) & 0xFF == 13:  # Press Enter to exit
                    break

        finally:
            cap.release()
            cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    Face_Recognition(root)
    root.mainloop()
