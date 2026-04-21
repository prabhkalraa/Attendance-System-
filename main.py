from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from student import Student
from train import Train 
from face_recognition import face

class FaceRecognitionSystem:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")  # Fixed geometry
        self.root.title("Face Recognition System")
        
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
        title_lbl = Label(self.root, text = "Face Recognition Attendance System Software", font = (65))
        title_lbl.place(x=0,y=130,width=1530,height=50)
         
         # student details
        img3 = Image.open(r"image\4.jpg")
        img3 = img3.resize((200, 130), Image.Resampling.LANCZOS) 
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b1 = Button(image =self.photoimg3,command=self.student_details, cursor = "hand2")
        b1.place(x=200,y=200, width=200, height= 130)

        b1_1 = Button(text = "Student Details",command=self.student_details, cursor = "hand2")
        b1_1.place(x=200,y=310, width=200, height=40)
        
        # title_lbl1 = Label(self.root, text = "Student Login", font = (30))
        # title_lbl1.place(x=290,y=400,width=200,height=50)
        
        #Face Detector
        img4 = Image.open(r"image\6.jpg")
        img4 = img4.resize((200, 130), Image.Resampling.LANCZOS) 
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b2 = Button(image =self.photoimg4,cursor = "hand2",command=self.face_data)
        b2.place(x=500,y=200, width=200, height= 130)

        b2_1 = Button(text = "Face Detector",cursor = "hand2",command=self.face_data)
        b2_1.place(x=500,y=310, width=200, height=40)
 
    #Attendance
        img5 = Image.open(r"image\7.png")
        img5 = img5.resize((200, 130), Image.Resampling.LANCZOS) 
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b2 = Button(image =self.photoimg5,cursor = "hand2")
        b2.place(x=800,y=200, width=200, height= 130)

        b2_1 = Button(text = "Attendance",cursor = "hand2")
        b2_1.place(x=800,y=310, width=200, height=40)

    #Train Data
        img6 = Image.open(r"image\8.png")
        img6 = img6.resize((200, 130), Image.Resampling.LANCZOS) 
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b2 = Button(image =self.photoimg6,cursor = "hand2",command = self.train_data)
        b2.place(x=1100,y=200, width=200, height= 130)

        b2_1 = Button(text = "Train Data",cursor = "hand2",command = self.train_data)
        b2_1.place(x=1100,y=310, width=200, height=40)

    "#################### function button ################"
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Student(self.new_window) 

    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window) 
        
    def face_data(self):
        self.new_window=Toplevel(self.root)
        self.app=face(self.new_window) 

       
if __name__ == "__main__":
    root = Tk()
    obj = FaceRecognitionSystem(root)
    root.mainloop()


