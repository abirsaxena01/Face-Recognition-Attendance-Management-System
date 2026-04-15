from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import mysql.connector
import cv2

class student:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # ================= VARIABLES =================
        self.var_dep = StringVar(value="Select Department")
        self.var_course = StringVar(value="Select Course")
        self.var_year = StringVar(value="Select Year")
        self.var_semester = StringVar(value="Select Semester")

        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_std_gender = StringVar(value="Select Gender")
        self.var_std_dob = StringVar()
        self.var_std_email = StringVar()
        self.var_std_phone = StringVar()
        self.var_std_address = StringVar()
        self.var_std_teacher = StringVar()
        self.var_radio1 = StringVar()

        # ================= TOP IMAGE =================
        img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
        img = img.resize((1530, 200))
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=1530, height=150)

        # ================= BACKGROUND =================
        img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
        img2 = img2.resize((1530, 590))
        self.photoimg2 = ImageTk.PhotoImage(img2)
        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=150, width=1530, height=670)

        # ================= TITLE =================
        Label(bg_img, text="STUDENT MANAGEMENT SYSTEM",
              font=("Segoe UI", 30, "bold"),
              bg="light blue").place(x=0, y=0, width=1530, height=50)

        main_frame = Frame(bg_img, bd=2, bg="black")
        main_frame.place(x=10, y=55, width=1500, height=560)

        # ================= LEFT FRAME =================
        left_frame = LabelFrame(main_frame, text="student details",
                                font=("Segoe UI", 12, "bold"),
                                bg="white")
        left_frame.place(x=10, y=10, width=760, height=540)

        # ===== CURRENT COURSE =====
        course_frame = LabelFrame(left_frame, text="Current Course Details",
                                  font=("Segoe UI", 12, "bold"),
                                  bg="white")
        course_frame.place(x=260, y=0, width=450, height=125)

        ttk.Combobox(course_frame, textvariable=self.var_dep,
                     values=("Select Department", "Computer Science", "IT", "Mechanical", "Civil", "Electrical"),
                     state="readonly").grid(row=0, column=0, padx=10, pady=10)

        ttk.Combobox(course_frame, textvariable=self.var_course,
                     values=("Select Course", "B.Tech", "M.Tech", "BCA", "MCA"),
                     state="readonly").grid(row=0, column=1, padx=10, pady=10)

        ttk.Combobox(course_frame, textvariable=self.var_year,
                     values=("Select Year", "1", "2", "3", "4"),
                     state="readonly").grid(row=1, column=0, padx=10, pady=10)

        ttk.Combobox(course_frame, textvariable=self.var_semester,
                     values=("Select Semester", "1", "2", "3", "4", "5", "6", "7", "8"),
                     state="readonly").grid(row=1, column=1, padx=10, pady=10)

        # ===== STUDENT INFO =====
        info_frame = LabelFrame(left_frame, text="student information",font=("Segoe UI", 12, "bold"),bg="white")
        info_frame.place(x=5, y=130, width=750, height=400)

        Label(info_frame, text="Enrollment no:", bg="white").grid(row=0, column=0, padx=10, pady=8)
        Entry(info_frame, textvariable=self.var_std_id).grid(row=0, column=1)

        Label(info_frame, text="Student Name:", bg="white").grid(row=0, column=2)
        Entry(info_frame, textvariable=self.var_std_name).grid(row=0, column=3)

        Label(info_frame, text="Email ID:", bg="white").grid(row=1, column=0, padx=10, pady=8)
        Entry(info_frame, textvariable=self.var_std_email).grid(row=1, column=1)

        Label(info_frame, text="Phone No:", bg="white").grid(row=1, column=2)
        Entry(info_frame, textvariable=self.var_std_phone).grid(row=1, column=3)

        Label(info_frame, text="Date of Birth:", bg="white").grid(row=2, column=0, padx=10, pady=8)
        Entry(info_frame, textvariable=self.var_std_dob).grid(row=2, column=1)

        Label(info_frame, text="Gender:", bg="white").grid(row=2, column=2)
        ttk.Combobox(info_frame, textvariable=self.var_std_gender,
                     values=("Select Gender", "Male", "Female", "Other"),
                     state="readonly").grid(row=2, column=3)

        Label(info_frame, text="Address:", bg="white").grid(row=3, column=0, padx=10, pady=8)
        Entry(info_frame, textvariable=self.var_std_address).grid(row=3, column=1)

        Label(info_frame, text="Teacher Name:", bg="white").grid(row=3, column=2)
        Entry(info_frame, textvariable=self.var_std_teacher).grid(row=3, column=3)

        ttk.Radiobutton(info_frame, text="Take Photo Sample",
                        variable=self.var_radio1, value="Yes").grid(row=6, column=0 , padx=10, pady=8)

        ttk.Radiobutton(info_frame, text="No Photo Sample",
                        variable=self.var_radio1, value="No").grid(row=6, column=1, padx=10, pady=8)

        # ===== BUTTONS =====
        btn_frame = Frame(info_frame, bg="white")
        btn_frame.place(x=0, y=210, width=740, height=120)

        Button(btn_frame, text="Save", width=20, bg="black", fg="white",
               command=self.add_data).grid(row=0, column=0, padx=10, pady=10)

        Button(btn_frame, text="Update", width=20, bg="black", fg="white",
               command=self.update_data).grid(row=0, column=1, padx=10, pady=10)

        Button(btn_frame, text="Delete", width=20, bg="black", fg="white",
               command=self.delete_data).grid(row=0, column=2,padx=15, pady=10)

        Button(btn_frame, text="Reset", width=20, bg="black", fg="white",
               command=self.reset_data).grid(row=0, column=3, padx=10, pady=10)

         
        # Button(btn_frame, text="Take Photo Sample", width=20,bg="black", fg="white",command=self.take_photo_sample).grid(row=1, column=1, padx=10,pady=10)
        #     #    command=self.take_photo_sample).grid(row=1, column=1, padx=10,pady=10)
        Button(btn_frame, text="Take Photo Sample", width=20,bg="black", fg="white",
                command=self.genrate_dataset).grid(row=1, column=1, padx=10,pady=10)
        
        Button(btn_frame, text="Update Photo Sample", width=20,bg="black", fg="white",
               command=self.update_photo_sample).grid(row=1, column=2, padx=10, pady=10)



#         # ================= RIGHT FRAME  =================
#         right_frame = LabelFrame(main_frame, text="student details",
#                                  font=("Segoe UI", 12, "bold"),
#                                  bg="white")
#         right_frame.place(x=780, y=10, width=710, height=540)


# # ===========seacrh system table frame=================
#         seach_frame = LabelFrame(right_frame, text="Search System",
#                                  font=("Segoe UI", 12, "bold"),
#                                         bg="white")
#         seach_frame.place(x=5, y=0, width=700, height=70)       
#         self.var_com_search = StringVar(value="Select")
#         self.var_search = StringVar()
#         ttk.Combobox(seach_frame, textvariable=self.var_com_search,values=("Select", "Enrollment No", "Phone No"),
#                          state="readonly").grid(row=0, column=0, padx=10, pady=10)
#         Entry(seach_frame, textvariable=self.var_search).grid(row=0, column=1, padx=10, pady=10)
#         Button(seach_frame, text="Search", width=15, bg="black", fg="white").grid(row=0, column=2, padx=10, pady=10)
#         Button(seach_frame, text="Show All", width=15, bg="black",
#                  fg="white", command=self.fetch_data).grid(row=0, column=3, padx=10, pady=10)
        
#         table_frame = Frame(right_frame)
#         table_frame.place(x=5, y=5, width=700, height=450)

#         scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)

#         self.student_table = ttk.Treeview(
#             table_frame,
#             columns=("dep","course","year","sem","id",
#                      "name","gender","dob","email",
#                      "phone","address","teacher","photo"),
#             xscrollcommand=scroll_x.set
#         )

#         scroll_x.pack(side=BOTTOM, fill=X)
#         scroll_x.config(command=self.student_table.xview)

#         for col in self.student_table["columns"]:
#             self.student_table.heading(col, text=col.upper())
#             self.student_table.column(col, width=130)

#         self.student_table["show"] = "headings"
#         self.student_table.pack(fill=BOTH, expand=1)

#         self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

#         self.fetch_data()
        # ================= RIGHT FRAME =================
        right_frame = LabelFrame(main_frame, text="student details",font=("Segoe UI", 12, "bold"),bg="white")
        right_frame.place(x=780, y=10, width=710, height=540)

        # ================= SEARCH SYSTEM =================
        search_frame = LabelFrame(right_frame, text="Search System",font=("Segoe UI", 12, "bold"),bg="white")
        search_frame.place(x=5, y=5, width=700, height=70)

        self.var_com_search = StringVar(value="Select")
        self.var_search = StringVar()

        ttk.Combobox(search_frame,
                textvariable=self.var_com_search,
                values=("Select", "Enrollment No", "Phone No"),state="readonly",width=15).grid(row=0, column=0, padx=10, pady=10)

        Entry(search_frame,textvariable=self.var_search,width=20).grid(row=0, column=1, padx=10, pady=10)

        Button(search_frame, text="Search",width=15, bg="black", fg="white").grid(row=0, column=2, padx=10)

        Button(search_frame, text="Show All",width=15, bg="black", fg="white",command=self.fetch_data).grid(row=0, column=3, padx=10)

        # ================= TABLE FRAME =================
        table_frame = Frame(right_frame, bd=2, relief=RIDGE)
        table_frame.place(x=5, y=80, width=700, height=350)
      

        # ===== HORIZONTAL SCROLLBAR ONLY =====
        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)

        self.student_table = ttk.Treeview(
        table_frame,
        columns=("dep","course","year","sem","id",
                "name","gender","dob","email",
                "phone","address","teacher","photo"),
        xscrollcommand=scroll_x.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_x.config(command=self.student_table.xview)

        # ===== HEADINGS =====
        for col in self.student_table["columns"]:
         self.student_table.heading(col, text=col.upper())
        self.student_table.column(col, width=130)

        self.student_table["show"] = "headings"
        self.student_table.pack(fill=BOTH, expand=1)

        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

        self.fetch_data()

    # ================= PHOTO BUTTON FUNCTIONS =================
    def take_photo_sample(self):
        messagebox.showinfo("Photo Sample", "Take Photo Sample clicked")

    def update_photo_sample(self):
        messagebox.showinfo("Photo Sample", "Update Photo Sample clicked")

    # ================= DATABASE FUNCTIONS =================

    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="AbirAS2005AS@",
            database="face_recognozer"
        )

    def add_data(self):
        conn = self.connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO student VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (
            self.var_dep.get(),
            self.var_course.get(),
            self.var_year.get(),
            self.var_semester.get(),
            self.var_std_id.get(),
            self.var_std_name.get(),
            self.var_std_gender.get(),
            self.var_std_dob.get(),
            self.var_std_email.get(),
            self.var_std_phone.get(),
            self.var_std_address.get(),
            self.var_std_teacher.get(),
            self.var_radio1.get()
        ))

        conn.commit()
        conn.close()
        self.fetch_data()

    def fetch_data(self):
        conn = self.connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM student")
        rows = cursor.fetchall()

        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert("", END, values=row)

        conn.close()

    def get_cursor(self, event=""):
        row = self.student_table.focus()
        data = self.student_table.item(row)["values"]

        if data:
            self.var_dep.set(data[0])
            self.var_course.set(data[1])
            self.var_year.set(data[2])
            self.var_semester.set(data[3])
            self.var_std_id.set(data[4])
            self.var_std_name.set(data[5])
            self.var_std_gender.set(data[6])
            self.var_std_dob.set(data[7])
            self.var_std_email.set(data[8])
            self.var_std_phone.set(data[9])
            self.var_std_address.set(data[10])
            self.var_std_teacher.set(data[11])
            self.var_radio1.set(data[12])

# ===============update button==========
    def update_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Please select a student to update", parent=self.root)
            return

        try:
            update = messagebox.askyesno("Update", "Do you want to update this student data?", parent=self.root)
            if not update:
                return

            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute("""
                UPDATE student SET
                dep=%s,
                course=%s,
                year=%s,
                sem=%s,
                name=%s,
                gender=%s,
                dob=%s,
                email=%s,
                phone=%s,
                address=%s,
                teacher=%s,
                photo=%s
                WHERE id=%s
            """, (
                self.var_dep.get(),
                self.var_course.get(),
                self.var_year.get(),
                self.var_semester.get(),
                self.var_std_name.get(),
                self.var_std_gender.get(),
                self.var_std_dob.get(),
                self.var_std_email.get(),
                self.var_std_phone.get(),
                self.var_std_address.get(),
                self.var_std_teacher.get(),
                self.var_radio1.get(),
                self.var_std_id.get()
            ))

            conn.commit()
            conn.close()

            self.fetch_data()

            messagebox.showinfo("Success", "Student data updated successfully", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Error updating student data: {e}", parent=self.root)

# ================== delete button==========    
    def delete_data(self):
        if self.var_std_id.get() == "":
            messagebox.showerror("Error", "Please select a student to delete", parent=self.root)
            

        try:
            delete = messagebox.askyesno("Delete", "Do you want to delete this student data?", parent=self.root)
            if not delete:
                return

            conn = self.connect_db()
            cursor = conn.cursor()

            cursor.execute("DELETE FROM student WHERE id=%s", (self.var_std_id.get(),))

            conn.commit()
            conn.close()

            self.fetch_data()

            messagebox.showinfo("Success", "Student data deleted successfully", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Error deleting student data: {e}", parent=self.root)

# =========reset===========
    def reset_data(self):
        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_std_gender.set("Select Gender")
        self.var_std_dob.set("")
        self.var_std_email.set("")
        self.var_std_phone.set("")
        self.var_std_address.set("")
        self.var_std_teacher.set("")
        self.var_radio1.set("")

    # ==========generate data set or take photo sample==========
    def genrate_dataset(self):

        # ===== CHECK REQUIRED FIELDS =====
        if self.var_std_id.get() == "" or self.var_std_name.get() == "":
            messagebox.showerror("Error", "Enter Student ID and Name first", parent=self.root)
            return

        try:
            import os
            os.makedirs("data", exist_ok=True)

            # ===== USE OPENCV BUILT-IN CASCADE (NO XML FILE NEEDED) =====
            face_classifier = cv2.CascadeClassifier(
                cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            )

            # ===== OPEN CAMERA =====
            cap = cv2.VideoCapture(0)

            img_id = 0

            while True:
                ret, frame = cap.read()
                if not ret:
                    break

                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_classifier.detectMultiScale(gray, 1.3, 5)

                for (x, y, w, h) in faces:
                    img_id += 1

                    face = gray[y:y+h, x:x+w]
                    face = cv2.resize(face, (450, 450))

                    # ===== SAVE IMAGE =====
                    file_name = f"data/user.{self.var_std_id.get()}.{img_id}.jpg"
                    cv2.imwrite(file_name, face)

                    # ===== SHOW FACE WINDOW =====
                    cv2.putText(face, str(img_id), (50, 50),
                                cv2.FONT_HERSHEY_COMPLEX, 2, (0, 255, 0), 2)

                    cv2.imshow("Face Capture", face)

                # ENTER key OR 100 images → stop
                if cv2.waitKey(1) == 13 or img_id == 100:
                    break

            cap.release()
            cv2.destroyAllWindows()

            messagebox.showinfo("Success", "Photo samples collected successfully", parent=self.root)

        except Exception as e:
            messagebox.showerror("Error", f"Camera error:\n{str(e)}", parent=self.root)

            
    # def genrate_dataset(self):
    #     if self.var_std_id.get() == "select department" or self.var_std_name.get() == "":
    #         messagebox.showerror("Error", "Enter Student ID and Name first", parent=self.root)
    #     else:
    #         try:
    #             conn=mysql.connector.connect(host="localhost",user="root",password="AbirAS2005AS@",database="face_recognozer")
    #             cursor=conn.cursor()
    #             cursor.execute("SELECT * FROM student")
    #             myresult=cursor.fetchall()
    #             id=0
    #             for x in myresult:
    #                 id+=1
    #             cursor.execute("UPDATE student SET dep=%s,course=%s,year=%s,sem=%s,name=%s,gender=%s,dob=%s,email=%s,phone=%s,address=%s,teacher=%s,photo=%s WHERE id=%s",(
    #                 self.var_dep.get(),
    #                 self.var_course.get(),
    #                 self.var_year.get(),
    #                 self.var_semester.get(),
    #                 self.var_std_name.get(),
    #                 self.var_std_gender.get(),  
    #                 self.var_std_dob.get(),
    #                 self.var_std_email.get(),
    #                 self.var_std_phone.get(),
    #                 self.var_std_address.get(),
    #                 self.var_std_teacher.get(),
    #                 self.var_radio1.get(),
    #                 self.var_std_id.get()==id+1
    #             ))

    #             conn.commit()
    #             self.fetch_data()
    #             self.reset_data()
    #             conn.close()
    #             # messagebox.showinfo("Success", "Generate Dataset clicked", parent=self.root)

    #             # ===========load predefined data on face frontals from opencv===========
    #             face_classifier=cv2.CascadeClassifier(cv2.data.haarcascades+"haarcascade_frontalface_default.xml")
    #         except Exception as e:
    #             messagebox.showerror("Error", f"Error generating dataset: {e}", parent=self.root)
    #             return

    #         def face_cropped(img):
    #             gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    #             faces=face_classifier.detectMultiScale(gray,1.3,5)

    #             # scaling_factor=1.3
    #             # minimum_neighbors=5

    #             for (x,y,w,h) in faces:
    #                 face_cropped=img[y:y+h,x:x+w]
    #                 return face_cropped
                
    #         cap=cv2.VideoCapture(0)
    #         img_id=0
    #         while True:
    #             ret,frame=cap.read()
    #             if face_cropped(frame) is not None:
    #                 img_id+=1
    #                 face=cv2.resize(face_cropped(frame),(450,450))
    #                 face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
    #                 file_name_path="data/user."+str(self.var_std_id.get())+"."+str(img_id)+".jpg"
    #                 cv2.imwrite(file_name_path,face)
    #                 cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
    #                 cv2.imshow("Cropped Face",face)

    #             if cv2.waitKey(1)==13 or int(img_id)==100:
    #                 break
    #         cap.release()
    #         cv2.destroyAllWindows()
    #         messagebox.showinfo("Result", "Generating data sets completed!", parent=self.root)

if __name__ == "__main__":
    root = Tk()
    obj = student(root)
    root.mainloop()
     