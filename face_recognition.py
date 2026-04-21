from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from datetime import datetime
import cv2



class face:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition")

         #1st image
        img = Image.open(r"image\1.jpg")
        img = img.resize((500, 130), Image.Resampling.LANCZOS) 
        self.photoimg = ImageTk.PhotoImage(img)

        f_lab = Label(self.root, image = self.photoimg)
        f_lab.place(x=0,y=0,width = 500, height=130)

        #2nd image
        img1 = Image.open(r"image\2.jpg")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS) 
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lab1 = Label(self.root, image = self.photoimg1)
        f_lab1.place(x=500,y=0,width = 500, height=130)
         
         #3rd image
        img2 = Image.open(r"image\3.jpg")
        img2 = img2.resize((500, 130), Image.Resampling.LANCZOS) 
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lab2 = Label(self.root, image = self.photoimg2)
        f_lab2.place(x=1001,y=0,width = 500, height=130)
        
        #title
        title_lbl = Label(self.root, text="Face Recognizer", font=("Times New Roman", 50, "bold"))
        title_lbl.place(x=0, y=130, width=1530, height=100)

        # img4 = Image.open(r"C:\Users\manan\OneDrive\Desktop\fae\image\f1.jpeg")
        # img4 = img4.resize((700, 500), Image.Resampling.LANCZOS)
        # self.photoimg4 = ImageTk.PhotoImage(img4)

        # f_lab3 = Label(self.root, image=self.photoimg4)
        # f_lab3.place(x=0, y=300, width=700, height=450)

        img5 = Image.open(r"image\f2.jpeg")
        img5 = img5.resize((300, 200), Image.Resampling.LANCZOS)
        self.photoimg5 = ImageTk.PhotoImage(img5)

        f_lab3 = Label(self.root, image=self.photoimg5)
        f_lab3.place(x=610, y=300, width=300, height=200)

        # b1 = Button(image =self.photoimg5, cursor = "hand2")
        # b1.place(x=610,y=300, width=300, height= 200)

        # title_lbl = Label(self.root, text="DETECT👆", font=("Times New Roman", 20, "bold"))
        # title_lbl.place(x=650, y=500, width=200, height=20)
        
        b1_1 = Button(
            text="DETECT👆",
            cursor="hand2",
            font=("Times New Roman", 20, "bold"),
            command=self.face_recog   # 👈 IMPORTANT
)
        b1_1.place(x=610,y=500, width=300, height=30)

        # b1_1 = Button(f_lab3, text="Face Detector", cursor="hand2")

        # b1_1.place(x=900,y=490, width=100, height=30)
    
    # def face_recog(self):
    #     cap = cv2.VideoCapture(0)
    #     while True:
    #         ret, frame = cap.read()
    #         if not ret:
    #             break
    #         cv2.imshow("Face Recognition", frame)
    #         if cv2.waitKey(1) == 27:  # Press ESC to exit
    #             break
    #     cap.release()
    #     cv2.destroyAllWindows()
   
    def face_recog(self):
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

        cap = cv2.VideoCapture(0)

        while True:
            ret, img = cap.read()
            if not ret:
                break

            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            faces = faceCascade.detectMultiScale(gray, 1.3, 5)

            for (x, y, w, h) in faces:
                id, confidence = clf.predict(gray[y:y+h, x:x+w])
                confidence = int(100 * (1 - confidence / 300))

                if confidence < 70:
                    text = f"ID: {id}"
                else:
                    text = "Unknown"

                cv2.rectangle(img, (x,y), (x+w,y+h), (0,255,0), 2)
                cv2.putText(img, text, (x,y-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,255,255), 2)

            cv2.imshow("Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break

        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    root = Tk()
    obj = face(root)
    root.mainloop()

