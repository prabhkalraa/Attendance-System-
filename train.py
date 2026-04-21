from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from datetime import datetime
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("TRAIN DATA")

        # 1st image
        img = Image.open(r"image\1.jpg")
        img = img.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lab = Label(self.root, image=self.photoimg)
        f_lab.place(x=0, y=0, width=500, height=130)

        # 2nd image
        img1 = Image.open(r"image\2.jpg")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lab1 = Label(self.root, image=self.photoimg1)
        f_lab1.place(x=500, y=0, width=500, height=130)

        # 3rd image
        img2 = Image.open(r"image\3.jpg")
        img2 = img2.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lab2 = Label(self.root, image=self.photoimg2)
        f_lab2.place(x=1000, y=0, width=500, height=130)

        # Banner image
        img3 = Image.open(r"image\cam.jpeg")
        img3 = img3.resize((1120, 200), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        f_lab3 = Label(self.root, image=self.photoimg3)
        f_lab3.place(x=200, y=400, width=1120, height=200)

        # Title
        title_lbl = Label(self.root, text="TRAIN DATA", font=("Times New Roman", 35, "bold"))
        title_lbl.place(x=0, y=130, width=1530, height=50)

        # Train Button
        b2_1 = Button(self.root, text="Train Data", command=self.train_class, cursor="hand2",
              bg="black", fg="white", font=("Arial", 22, "bold"))
        b2_1.place(x=250, y=310, width=1000, height=60)

    def train_class(self):
        data_dir = "data"
        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir) if file.endswith((".jpg", ".png"))]

        faces = []
        ids = []

        for image_path in path:
            filename = os.path.basename(image_path)
            try:
                # handle filenames like 'user..1.jpg'
                parts = filename.split('.')
                if len(parts) >= 3 and parts[2].isdigit():
                    id = int(parts[2])  # get the 3rd part
                    img = Image.open(image_path).convert('L')
                    image_np = np.array(img, 'uint8')

                    faces.append(image_np)
                    ids.append(id)

                    cv2.imshow("Training", image_np)
                    cv2.waitKey(1)
                else:
                    print(f"Skipping invalid file: {filename}")
            except Exception as e:
                print(f"Error processing {filename}: {e}")

        if not faces:
            messagebox.showerror("Error", "No valid training images found.")
            return

        ids = np.array(ids)
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training complete and model saved as classifier.xml")


if __name__ == "__main__":
    root = Tk()
    obj = Train(root)
    root.mainloop()
