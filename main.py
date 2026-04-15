# from tkinter import *
# from tkinter import ttk
# from tkinter import messagebox
# from PIL import Image,ImageTk
# from student import student
# from train import train 
# from face_recognition import face_Recognition 
# from attd_system import attandence
# from calculate_persentage import StudentAttendance
# from help import HelpChat 
# import os
# import subprocess

# class Face_Recognition_system:

#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1530x790+0+0")
#         self.root.title("Face Recognition System")

    
# #    first image 
     
        
#         img=Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
#         img=img. resize((1530, 200),Image.LANCZOS)
#         self. photoimg=ImageTk.PhotoImage (img)

#         f_lbl=Label(self.root,image=self.photoimg)
#         f_lbl.place(x=0,y=0,width=1530,height=200)

#  # second  image 
        
        
#         img2=Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
#         img2=img2. resize((1530, 590),Image.LANCZOS)
#         self. photoimg2=ImageTk.PhotoImage (img2)

#         bg_img=Label(self.root,image=self.photoimg2)
#         bg_img.place(x=0, y=200, width=1530, height=590)


#         title_lbl=Label(bg_img,text="FACE RECOGNITION & ATTENDANCE SYSTEM",font=("Segoe UI",35,"bold"),bg="light blue",fg="black")
#         title_lbl.place(x=0,y=0,width=1530,height=45)


#  # student detailes Button
#         img3=Image.open(r"D:\project-images F_R_S\college_images\std_button_pk.jpeg")
#         img3=img3. resize((190, 190),Image.LANCZOS)
#         self. photoimg3=ImageTk.PhotoImage (img3)

#         b1=Button(bg_img,image=self.photoimg3,cursor="hand2")
#         b1.place(x=190,y=80,width=190,height=190)
    
#         b1_1=Button(bg_img,text="Student Details",command=self.student_details,cursor="hand2",font=(("museo slab",15,"bold")),bg="light blue",fg="black")
#         b1_1.place(x=190,y=250,width=190,height=40)
    
#     # face detector Button
#         img4=Image.open(r"D:\project-images F_R_S\college_images\face-recognition_ch03.jpeg")
#         img4=img4. resize((190, 190),Image.LANCZOS)
#         self. photoimg4=ImageTk.PhotoImage (img4)

#         b1=Button(bg_img,image=self.photoimg4,cursor="hand2")
#         b1.place(x=450,y=80,width=190,height=190)
    
#         b1_1=Button(bg_img,text="Face Recogination",cursor="hand2",command=self.face_recognition,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_1.place(x=450,y=250,width=190,height=40)


# # Attendance  Button
#         img5=Image.open(r"D:\project-images F_R_S\college_images\attendance_ph b_01.webp")
#         img5=img5. resize((190, 190),Image.LANCZOS)
#         self. photoimg5=ImageTk.PhotoImage (img5)

#         b1=Button(bg_img,image=self.photoimg5,cursor="hand2")
#         b1.place(x=700,y=80,width=190,height=190)
    
#         b1_2=Button(bg_img,text="Attendance",cursor="hand2",command=self.attendance ,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=700,y=250,width=190,height=40)



# # Help & support   Button
#         img6=Image.open(r"D:\project-images F_R_S\college_images\Help-Button-br02.webp")
#         img6=img6. resize((190, 190),Image.LANCZOS)
#         self. photoimg6=ImageTk.PhotoImage (img6)

#         b1=Button(bg_img,image=self.photoimg6,cursor="hand2")
#         b1.place(x=950,y=80,width=190,height=190)
    
#         b1_2=Button(bg_img,text="Help & support ",cursor="hand2",command=self.HelpChat,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=950,y=250,width=190,height=40)

# #  Train Data   Button
#         img7=Image.open(r"D:\project-images F_R_S\college_images\facialrecognition (1).png")
#         img7=img7. resize((190, 190),Image.LANCZOS)
#         self. photoimg7=ImageTk.PhotoImage (img7)

#         b1=Button(bg_img,image=self.photoimg7,cursor="hand2")
#         b1.place(x=1200,y=80,width=190,height=190)
    
#         b1_2=Button(bg_img,text="Train Data",cursor="hand2",command=self.train_classifier,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=1200,y=250,width=190,height=40)


# #  photos   Button
#         img8=Image.open(r"D:\project-images F_R_S\college_images\photos button ch03.jpeg")
#         img8=img8. resize((190, 190),Image.LANCZOS) 
#         self. photoimg8=ImageTk.PhotoImage (img8)

#         b1=Button(bg_img,image=self.photoimg8,cursor="hand2")
#         b1.place(x=320,y=320,width=190,height=190)
    
#         b1_2=Button(bg_img,text="Photos",cursor="hand2",command=self.open_img,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=320,y=500,width=190,height=40)


# #   Attendance Persantage Button
#         img9=Image.open(r"D:\project-images F_R_S\college_images\dev img ch04.jpeg")
#         img9=img9. resize((190, 190),Image.LANCZOS)
#         self. photoimg9=ImageTk.PhotoImage (img9)

#         b1=Button(bg_img,image=self.photoimg9,cursor="hand2")
#         b1.place(x=620,y=320,width=230,height=190)
    
#         b1_2=Button(bg_img,text="Attendance Persantage",command=self. StudentAttendance,cursor="hand2",font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=620,y=500,width=230,height=40)


# #   Eaxit   Button
#         img10=Image.open(r"D:\project-images F_R_S\college_images\exit.jpg")
#         img10=img10. resize((190, 190),Image.LANCZOS)
#         self. photoimg10=ImageTk.PhotoImage (img10)

#         b1=Button(bg_img,image=self.photoimg10,cursor="hand2")
#         b1.place(x=930,y=320,width=190,height=190)
    
#         b1_2=Button(bg_img,text="Exit",cursor="hand2",command=self.iExit,font=("museo slab",15,"bold"),bg="light blue",fg="black")
#         b1_2.place(x=930,y=500,width=190,height=40)

#     def open_img(self):
#         os.startfile("data")


#     def iExit(self):
#         self.iExit = messagebox.askyesno(
#         "Face Recognition",
#         "Are you sure you want to exit?")

#         if self.iExit > 0:
#            self.root.destroy()
#         else:
#             return
        
# # =========function Button=========

#     def student_details(self):
#         self.new_window = Toplevel(self.root)
#         self.app = student(self.new_window)

#     def train_classifier(self):
#         self.new_window = Toplevel(self.root)
#         self.app = train(self.new_window) 
#     def face_recognition(self):
#         self.new_window = Toplevel(self.root)
#         self.app = face_Recognition(self.new_window)    
#     def attendance(self):
#         self.new_window = Toplevel(self.root)
#         self.app = attandence(self.new_window)  

#     def StudentAttendance(self):
#         self.new_window = Toplevel(self.root)
#         self.app = StudentAttendance(self.new_window)      

#     def HelpChat(self):
#         self.new_window = Toplevel(self.root)
#         self.app = HelpChat(self.new_window)
# def on_enter(e):
#     e.widget['bg'] = "#e5e7eb"

# def on_leave(e):
#     e.widget['bg'] = "white"

# if __name__ == "__main__":
#     root = Tk()
#     obj = Face_Recognition_system(root)
#     root.mainloop()

from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image,ImageTk
from student import student
from train import train 
from face_recognition import face_Recognition 
from attd_system import attandence
from calculate_persentage import StudentAttendance
from help import HelpChat 
import os
import subprocess

class Face_Recognition_system:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

# first image 
        
        img=Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
        img=img.resize((1530, 200),Image.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)

        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=1530,height=200)

# second image 
        
        img2=Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
        img2=img2.resize((1530, 590),Image.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)

        bg_img=Label(self.root,image=self.photoimg2)
        bg_img.place(x=0, y=200, width=1530, height=590)

        title_lbl=Label(bg_img,text="FACE RECOGNITION & ATTENDANCE SYSTEM",
                        font=("Segoe UI",35,"bold"),bg="light blue",fg="black")
        title_lbl.place(x=0,y=0,width=1530,height=45)

# ----------- Logout Button (Added) -----------
        logout_btn = Button(bg_img,
                            text="Logout",
                            command=self.logout,
                            font=("Segoe UI",12,"bold"),
                            bg="blue",
                            fg="white",
                            cursor="hand2")
        logout_btn.place(x=1400, y=5, width=100, height=35)

# student details Button
        img3=Image.open(r"D:\project-images F_R_S\college_images\std_button_pk.jpeg")
        img3=img3.resize((190, 190),Image.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)

        b1=Button(bg_img,image=self.photoimg3,cursor="hand2")
        b1.place(x=190,y=80,width=190,height=190)
    
        b1_1=Button(bg_img,text="Student Details",command=self.student_details,
                    cursor="hand2",font=(("museo slab",15,"bold")),
                    bg="light blue",fg="black")
        b1_1.place(x=190,y=250,width=190,height=40)
    
# face detector Button
        img4=Image.open(r"D:\project-images F_R_S\college_images\face-recognition_ch03.jpeg")
        img4=img4.resize((190, 190),Image.LANCZOS)
        self.photoimg4=ImageTk.PhotoImage(img4)

        b1=Button(bg_img,image=self.photoimg4,cursor="hand2")
        b1.place(x=450,y=80,width=190,height=190)
    
        b1_1=Button(bg_img,text="Face Recogination",cursor="hand2",
                    command=self.face_recognition,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_1.place(x=450,y=250,width=190,height=40)

# Attendance Button
        img5=Image.open(r"D:\project-images F_R_S\college_images\attendance_ph b_01.webp")
        img5=img5.resize((190, 190),Image.LANCZOS)
        self.photoimg5=ImageTk.PhotoImage(img5)

        b1=Button(bg_img,image=self.photoimg5,cursor="hand2")
        b1.place(x=700,y=80,width=190,height=190)
    
        b1_2=Button(bg_img,text="Attendance",cursor="hand2",
                    command=self.attendance,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=700,y=250,width=190,height=40)

# Help Button
        img6=Image.open(r"D:\project-images F_R_S\college_images\Help-Button-br02.webp")
        img6=img6.resize((190, 190),Image.LANCZOS)
        self.photoimg6=ImageTk.PhotoImage(img6)

        b1=Button(bg_img,image=self.photoimg6,cursor="hand2")
        b1.place(x=950,y=80,width=190,height=190)
    
        b1_2=Button(bg_img,text="Help & support",cursor="hand2",
                    command=self.HelpChat,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=950,y=250,width=190,height=40)

# Train Data Button
        img7=Image.open(r"D:\project-images F_R_S\college_images\facialrecognition (1).png")
        img7=img7.resize((190, 190),Image.LANCZOS)
        self.photoimg7=ImageTk.PhotoImage(img7)

        b1=Button(bg_img,image=self.photoimg7,cursor="hand2")
        b1.place(x=1200,y=80,width=190,height=190)
    
        b1_2=Button(bg_img,text="Train Data",cursor="hand2",
                    command=self.train_classifier,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=1200,y=250,width=190,height=40)

# Photos Button
        img8=Image.open(r"D:\project-images F_R_S\college_images\photos button ch03.jpeg")
        img8=img8.resize((190, 190),Image.LANCZOS)
        self.photoimg8=ImageTk.PhotoImage(img8)

        b1=Button(bg_img,image=self.photoimg8,cursor="hand2")
        b1.place(x=320,y=320,width=190,height=190)
    
        b1_2=Button(bg_img,text="Photos",cursor="hand2",
                    command=self.open_img,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=320,y=500,width=190,height=40)

# Attendance Percentage Button
        img9=Image.open(r"D:\project-images F_R_S\college_images\dev img ch04.jpeg")
        img9=img9.resize((190, 190),Image.LANCZOS)
        self.photoimg9=ImageTk.PhotoImage(img9)

        b1=Button(bg_img,image=self.photoimg9,cursor="hand2")
        b1.place(x=620,y=320,width=230,height=190)
    
        b1_2=Button(bg_img,text="Attendance Persantage",
                    command=self.StudentAttendance,
                    cursor="hand2",
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=620,y=500,width=230,height=40)

# Exit Button
        img10=Image.open(r"D:\project-images F_R_S\college_images\exit.jpg")
        img10=img10.resize((190, 190),Image.LANCZOS)
        self.photoimg10=ImageTk.PhotoImage(img10)

        b1=Button(bg_img,image=self.photoimg10,cursor="hand2")
        b1.place(x=930,y=320,width=190,height=190)
    
        b1_2=Button(bg_img,text="Exit",cursor="hand2",
                    command=self.iExit,
                    font=("museo slab",15,"bold"),
                    bg="light blue",fg="black")
        b1_2.place(x=930,y=500,width=190,height=40)

# -------- Logout Function --------
    def logout(self):
        self.root.destroy()
        subprocess.Popen(["python","login.py"])

    def open_img(self):
        os.startfile("data")

    def iExit(self):
        self.iExit = messagebox.askyesno(
        "Face Recognition",
        "Are you sure you want to exit?")

        if self.iExit > 0:
           self.root.destroy()
        else:
            return
        
# =========function Button=========

    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = student(self.new_window)

    def train_classifier(self):
        self.new_window = Toplevel(self.root)
        self.app = train(self.new_window) 

    def face_recognition(self):
        self.new_window = Toplevel(self.root)
        self.app = face_Recognition(self.new_window)    

    def attendance(self):
        self.new_window = Toplevel(self.root)
        self.app = attandence(self.new_window)  

    def StudentAttendance(self):
        self.new_window = Toplevel(self.root)
        self.app = StudentAttendance(self.new_window)      

    def HelpChat(self):
        self.new_window = Toplevel(self.root)
        self.app = HelpChat(self.new_window)

def on_enter(e):
    e.widget['bg'] = "#e5e7eb"

def on_leave(e):
    e.widget['bg'] = "white"

if __name__ == "__main__":
    root = Tk()
    obj = Face_Recognition_system(root)
    root.mainloop()