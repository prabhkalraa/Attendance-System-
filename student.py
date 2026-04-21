from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
from datetime import datetime
import cv2
import os
import glob


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # Variables
        self.var_name = StringVar()
        self.var_id = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_DOB = StringVar()
        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_sem = StringVar()
        self.var_year = StringVar()
        self.var_phone = StringVar()
        self.var_mail = StringVar()

        # Images
        img_paths = [
    r"image\1.jpg",
    r"image\2.jpg",
    r"image\3.jpg"
]
        for i, path in enumerate(img_paths):
            img = Image.open(path).resize((500, 130), Image.Resampling.LANCZOS)
            setattr(self, f'photoimg{i}', ImageTk.PhotoImage(img))
            Label(self.root, image=getattr(self, f'photoimg{i}')).place(x=i * 500, y=0, width=500, height=130)

        title_lbl = Label(self.root, text="Student Management System", font=("Times new roman", 35))
        title_lbl.place(x=0, y=130, width=1530, height=50)

        main_frame = Frame(self.root, bg="black")
        main_frame.place(x=0, y=200, width=1550, height=650)

        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details")
        left_frame.place(x=40, y=20, width=660, height=500)

        currentcourse_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, text="Current Course Info")
        currentcourse_frame.place(x=10, y=10, width=270, height=300)

        # Department
        Label(currentcourse_frame, text="Department", font=("Times new roman", 10, "bold")).grid(row=1, column=0, padx=10)
        dep_combo = ttk.Combobox(currentcourse_frame, font=("Times new roman", 10, "bold"), textvariable=self.var_dep,
                                 width=17, state="readonly")
        dep_combo["values"] = ("Select Department", "CSE", "ECE", "MECH")
        dep_combo.current(0)
        dep_combo.grid(row=1, column=1, padx=2, pady=10)

        # Course
        Label(currentcourse_frame, text="Course", font=("Times new roman", 10, "bold")).grid(row=2, column=0, padx=10, sticky=W)
        course_combo = ttk.Combobox(currentcourse_frame, font=("Times new roman", 10, "bold"), textvariable=self.var_course,
                                    width=17, state="readonly")
        course_combo["values"] = ("Select Course", "B tech.", "M tech", "BCA", "MBA")
        course_combo.current(0)
        course_combo.grid(row=2, column=1, padx=2, pady=10, sticky=W)

        # Year
        Label(currentcourse_frame, text="Year", font=("Times new roman", 10, "bold")).grid(row=3, column=0, padx=10, sticky=W)
        year_combo = ttk.Combobox(currentcourse_frame, font=("Times new roman", 10, "bold"), textvariable=self.var_year,
                                  width=17, state="readonly")
        year_combo["values"] = ("Select Year", "2022-2023", "2023-2024", "2024-2025")
        year_combo.current(0)
        year_combo.grid(row=3, column=1, padx=2, pady=10, sticky=W)

        # Semester
        Label(currentcourse_frame, text="Semester", font=("Times new roman", 10, "bold")).grid(row=4, column=0, padx=10, sticky=W)
        sem_combo = ttk.Combobox(currentcourse_frame, font=("Times new roman", 10, "bold"), textvariable=self.var_sem,
                                 width=17, state="readonly")
        sem_combo["values"] = ("Select Semester", "1", "2", "3", "4")
        sem_combo.current(0)
        sem_combo.grid(row=4, column=1, padx=2, pady=10, sticky=W)

        # Student Details
        studentdetails_frame = LabelFrame(left_frame, bd=2, bg="white", relief=RIDGE, text="Student's Details")
        studentdetails_frame.place(x=330, y=10, width=290, height=300)

        fields = [
            ("Name", self.var_name),
            ("ID", self.var_id),
            ("Roll", self.var_roll),
            ("DOB (YYYY-MM-DD)", self.var_DOB),
            ("Mobile Number", self.var_phone),
            ("Gender", self.var_gender),
            ("E-Mail", self.var_mail),
        ]

        for i, (label, var) in enumerate(fields):
            Label(studentdetails_frame, text=label, font=("Times new roman", 10, "bold")).grid(row=i, column=0, padx=10, pady=5, sticky=W)
            if label == "Gender":
                gender_combo = ttk.Combobox(studentdetails_frame, width=15, font=("Times new roman", 10, "bold"),
                                            state="readonly", textvariable=var)
                gender_combo["values"] = ("Select Gender", "Male", "Female", "Transgender")
                gender_combo.current(0)
                gender_combo.grid(row=i, column=1, padx=2, pady=5, sticky=W)
            else:
                Entry(studentdetails_frame, width=20, font=("Times new roman", 10, "bold"), textvariable=var).grid(row=i, column=1, padx=2, pady=5, sticky=W)

        self.var_radio1 = StringVar()
        ttk.Radiobutton(studentdetails_frame, command=self.generate_dataset, text="Take Photo Sample",
                        value="Yes", variable=self.var_radio1).grid(row=7, column=0)
        ttk.Radiobutton(studentdetails_frame, text="Update Photo Sample", value="No",
                        variable=self.var_radio1).grid(row=8, column=0, padx=2, pady=4)

        # Buttons
        button_frame = Frame(left_frame, bd=2, bg="white", relief=RIDGE)
        button_frame.place(x=10, y=330, width=600, height=25)
        for i, (text, cmd) in enumerate([
            ("Save", self.add_data),
            ("Update", self.update_data),
            ("Delete", self.delete_data),
            ("Reset", self.reset_data)
        ]):
            Button(button_frame, text=text, font=("Times new roman", 10, "bold"),
                   bg="green", width=20, command=cmd).grid(row=0, column=i)

        button_frame1 = Frame(left_frame, bd=2, bg="white", relief=RIDGE)
        button_frame1.place(x=10, y=360, width=600, height=25)
        Button(button_frame1, text="Take Photo", font=("Times new roman", 10, "bold"),
               bg="blue", width=42).grid(row=2, column=0)
        Button(button_frame1, text="Update Photo", font=("Times new roman", 10, "bold"),
               bg="blue", width=42).grid(row=2, column=1)

        # Right frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Details")
        right_frame.place(x=800, y=20, width=660, height=500)

        Search_frame = LabelFrame(right_frame, bd=2, bg="white", relief=RIDGE, text="Search System")
        Search_frame.place(x=10, y=20, width=600, height=70)
        Label(Search_frame, text="Search By:", font=("Times new roman", 10, "bold")).grid(row=0, column=0)
        search_combo = ttk.Combobox(Search_frame, font=("Times new roman", 10, "bold"), width=17, state="readonly")
        search_combo["values"] = ("Select", "Phone no.", "Roll no.", "E-Mail")
        search_combo.current(0)
        search_combo.grid(row=0, column=1)
        Entry(Search_frame, width=20, font=("Times new roman", 10, "bold")).grid(row=0, column=3, padx=4)
        Button(Search_frame, text="Search", font=("Times new roman", 10, "bold"), width=10).grid(row=0, column=4, padx=3)
        Button(Search_frame, text="Show All", font=("Times new roman", 10, "bold"), width=10).grid(row=0, column=5)

        table_frame = Frame(right_frame, bd=2, bg="white", relief=RIDGE)
        table_frame.place(x=10, y=100, width=600, height=350)

        style = ttk.Style()
        style.configure("Treeview", rowheight=20)

        scroll_x = Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(table_frame, orient=VERTICAL)
        self.student_table = ttk.Treeview(
            table_frame,
            columns=("name", "id", "roll", "gender", "DOB", "dep", "course", "sem", "year", "phone", "email"),
            xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set
        )
        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        for col in ("name", "id", "roll", "gender", "DOB", "dep", "course", "sem", "year", "phone", "email"):
            self.student_table.heading(col, text=col.capitalize())
            self.student_table.column(col, width=100)

        self.student_table["show"] = "headings"
        self.student_table.pack(fill=BOTH, expand=1)
        self.student_table.bind("<ButtonRelease>", self.get_cursor)
        self.fetch_data()

    # ===================== Database Functions =======================

    def add_data(self):
        if self.var_dep.get() == "Select Department" or not self.var_DOB.get():
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return
        try:
            dob_formatted = datetime.strptime(self.var_DOB.get(), "%Y-%m-%d").strftime("%Y-%m-%d")
            conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="studentdb")
            my_cursor = conn.cursor()
            my_cursor.execute("""
                INSERT INTO students (name, student_id, roll, gender, dob, department, course, semester, year, phone, email)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                self.var_name.get(),
                self.var_id.get(),
                self.var_roll.get(),
                self.var_gender.get(),
                dob_formatted,
                self.var_dep.get(),
                self.var_course.get(),
                self.var_sem.get(),
                self.var_year.get(),
                self.var_phone.get(),
                self.var_mail.get()
            ))
            conn.commit()
            self.fetch_data()
            conn.close()
            messagebox.showinfo("Success", "Student details have been added", parent=self.root)
        except Exception as e:
            messagebox.showerror("Error", f"Due to: {str(e)}", parent=self.root)

    def fetch_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="studentdb")
            my_cursor = conn.cursor()
            my_cursor.execute("SELECT * FROM students")
            data = my_cursor.fetchall()
            if data:
                self.student_table.delete(*self.student_table.get_children())
                for row in data:
                    self.student_table.insert("", END, values=row)
            conn.close()
        except Exception as e:
            messagebox.showerror("Error", f"Fetch error: {str(e)}", parent=self.root)

    def get_cursor(self, event=""):
        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)
        data = content["values"]

        if not data:
            return

        self.var_name.set(data[0])
        self.var_id.set(data[1])
        self.var_roll.set(data[2])
        self.var_gender.set(data[3])
        self.var_DOB.set(data[4])
        self.var_dep.set(data[5])
        self.var_course.set(data[6])
        self.var_sem.set(data[7])
        self.var_year.set(data[8])
        self.var_phone.set(data[9])
        self.var_mail.set(data[10])

    def update_data(self):
        if self.var_dep.get() == "Select Department" or not self.var_DOB.get():
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return
        try:
            update = messagebox.askyesno("Update", "Do you want to update student details?", parent=self.root)
            if update:
                dob_formatted = datetime.strptime(self.var_DOB.get(), "%Y-%m-%d").strftime("%Y-%m-%d")
                conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="studentdb")
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE students SET 
                        name=%s,
                        roll=%s,
                        gender=%s,
                        dob=%s,
                        department=%s,
                        course=%s,
                        semester=%s,
                        year=%s,
                        phone=%s,
                        email=%s 
                    WHERE student_id=%s
                """, (
                    self.var_name.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    dob_formatted,
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_sem.get(),
                    self.var_year.get(),
                    self.var_phone.get(),
                    self.var_mail.get(),
                    self.var_id.get().strip()
                ))
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Success", "Student details updated successfully", parent=self.root)
        except Exception as es:
            messagebox.showerror("Error", f"Update failed: {str(es)}", parent=self.root)

    def delete_data(self):
        if self.var_id.get() == "":
            messagebox.showerror("Error", "Student ID is required for deletion", parent=self.root)
            return
        try:
            delete = messagebox.askyesno("Delete", "Are you sure you want to delete this student?", parent=self.root)
            if delete:
                student_id = self.var_id.get().strip()   # Remove spaces

                conn = mysql.connector.connect(
                    host="localhost", user="root", password="12345678", database="studentdb"
                )
                cursor = conn.cursor()

                # Try delete as string
                cursor.execute("DELETE FROM students WHERE student_id = %s", (student_id,))
                conn.commit()

                if cursor.rowcount == 0:  # If nothing deleted, try as int
                    try:
                        cursor.execute("DELETE FROM students WHERE student_id = %s", (int(student_id),))
                        conn.commit()
                    except:
                        pass

                conn.close()

                # Delete dataset images too
                import glob, os
                files = glob.glob(f"data/user.{student_id}.*.jpg")
                for f in files:
                    try:
                        os.remove(f)
                    except:
                        pass

                self.fetch_data()
                self.reset_data()

                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", "Student record and dataset deleted successfully", parent=self.root)
                else:
                    messagebox.showwarning("Not Found", "No matching student record found in database.", parent=self.root)

        except Exception as es:
            messagebox.showerror("Error", f"Deletion failed due to: {str(es)}", parent=self.root)

    def reset_data(self):
        self.var_name.set("")
        self.var_id.set("")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_DOB.set("")
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_sem.set("Select Semester")
        self.var_year.set("Select Year")
        self.var_phone.set("")
        self.var_mail.set("")

    def generate_dataset(self):
        if self.var_dep.get() == "Select Department" or not self.var_DOB.get():
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return
        try:
            update = messagebox.askyesno("Update", "Do you want to update student details?", parent=self.root)
            if update:
                dob_formatted = datetime.strptime(self.var_DOB.get(), "%Y-%m-%d").strftime("%Y-%m-%d")
                conn = mysql.connector.connect(host="localhost", user="root", password="12345678", database="studentdb")
                cursor = conn.cursor()
                cursor.execute("""
                    UPDATE students SET 
                        name=%s,
                        roll=%s,
                        gender=%s,
                        dob=%s,
                        department=%s,
                        course=%s,
                        semester=%s,
                        year=%s,
                        phone=%s,
                        email=%s 
                    WHERE student_id=%s
                """, (
                    self.var_name.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    dob_formatted,
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_sem.get(),
                    self.var_year.get(),
                    self.var_phone.get(),
                    self.var_mail.get(),
                    self.var_id.get().strip()
                ))
                conn.commit()
                conn.close()
                self.fetch_data()

                # Start face detection
                face_classifier = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

                def face_cropped(img):
                    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
                    faces = face_classifier.detectMultiScale(gray, 1.3, 5)
                    for (x, y, w, h) in faces:
                        return img[y:y + h, x:x + w]
                    return None

                cap = cv2.VideoCapture(0)
                img_id = 0
                student_id = self.var_id.get().strip()

                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break

                    face = face_cropped(frame)
                    if face is not None:
                        img_id += 1
                        face = cv2.resize(face, (450, 450))
                        face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)
                        file_name_path = f"data/user.{student_id}.{img_id}.jpg"
                        cv2.imwrite(file_name_path, face)
                        cv2.putText(face, str(img_id), (50, 50), cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)
                        cv2.imshow("Cropped Face", face)

                    if cv2.waitKey(1) == 13 or int(img_id) == 100:
                        break

                cap.release()
                cv2.destroyAllWindows()
                messagebox.showinfo("Result", "Dataset generation completed successfully", parent=self.root)

                self.reset_data()

        except Exception as es:
            messagebox.showerror("Error", f"Dataset generation failed: {str(es)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = Student(root)
    root.mainloop()
