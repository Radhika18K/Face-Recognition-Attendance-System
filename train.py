# train.py
import cv2
import numpy as np
import os
from tkinter import *
from tkinter import messagebox
from PIL import Image

class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("700x500")
        self.root.title("Training Dataset")

        title = Label(self.root, text="TRAIN FACE DATA",
                      font=("times new roman", 20, "bold"),
                      bg="darkblue", fg="white")
        title.pack(side=TOP, fill=X)

        btn = Button(self.root, text="Start Training", command=self.train_classifier,
                     font=("times new roman", 15, "bold"), bg="dark blue", fg="white")
        btn.place(x=250, y=200, width=200, height=40)

    # ================= TRAIN CLASSIFIER ======================
    def train_classifier(self):

        data_dir = "data"
        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Data folder not found!")
            return

        image_files = [os.path.join(data_dir, f)
                       for f in os.listdir(data_dir)
                       if f.lower().endswith((".jpg", ".jpeg", ".png"))]

        if len(image_files) == 0:
            messagebox.showerror("Error", "No images found in data folder!")
            return

        faces = []
        ids = []

        for image_path in image_files:
            try:
                img = Image.open(image_path).convert('L')      # grayscale
                img = img.resize((200, 200))                   
                img_np = np.array(img, "uint8")

                # Filename format: User.<roll>.<count>.jpg
                filename = os.path.split(image_path)[1]
                parts = filename.split('.')

                # Extract roll number 
                roll_id = int(parts[1])

                faces.append(img_np)
                ids.append(roll_id)

            except Exception as e:
                print(f"Skipping {image_path}: {e}")
                continue

        if len(faces) == 0:
            messagebox.showerror("Error", "No valid face images found!")
            return

        ids = np.array(ids)

        # Train model
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)

        clf.write("classifier.xml")
        messagebox.showinfo("Result", "Training Completed Successfully!")


if __name__ == "__main__":
    root = Tk()
    Train(root)
    root.mainloop()
