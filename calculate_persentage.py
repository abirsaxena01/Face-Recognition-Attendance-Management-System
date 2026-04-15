
from tkinter import *
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import csv
import os


class StudentAttendance:

    def __init__(self, root):

        self.root = root
        self.root.title("Student Attendance Dashboard")
        self.root.state("zoomed")

        # get screen size
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()

# ================= TOP IMAGE =================

        img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
        img = img.resize((screen_width, 200), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=screen_width, height=200)

# ================= BACKGROUND IMAGE =================

        img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
        img2 = img2.resize((screen_width, screen_height - 200), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=200, width=screen_width, height=screen_height - 200)

# ================= TITLE =================

        title_lbl = Label(bg_img,
                          text="STUDENT ATTENDANCE DASHBOARD",
                          font=("Segoe UI", 30, "bold"),
                          bg="white",
                          fg="darkgreen")

        title_lbl.place(x=0, y=0, width=screen_width, height=60)

# ================= MAIN PANEL =================

        main_frame =Frame(bg_img, bd=4, relief=RIDGE, bg="white") 
        main_frame.place(relx=0.5, rely=0.55, anchor=CENTER,
                         width=600, height=350)

        Label(main_frame,
              text="Attendance Checker",
              font=("Segoe UI", 20, "bold"),
              bg="white",
              fg="#1a73e8").pack(pady=20)

        Label(main_frame,
              text="Enter Student ID",
              font=("Segoe UI", 14),
              bg="white").pack()

        self.id_entry = Entry(main_frame,
                              font=("Segoe UI", 16),
                              justify="center",
                              bd=2)

        self.id_entry.pack(pady=15, ipadx=80, ipady=5)

# ================= BUTTON =================

        Button(main_frame,
               text="Check Attendance",
               command=self.calculate_percentage,
               font=("Segoe UI", 13, "bold"),
               bg="#1a73e8",
               fg="white",
               width=18, height=2).pack(pady=10)

# ================= RESULT LABEL =================

        self.result_label = Label(main_frame,
                                  text="",
                                  font=("Segoe UI", 16, "bold"),
                                  bg="white")

        self.result_label.pack(pady=20)

        self.status_label = Label(main_frame,
                                  text="",
                                  font=("Segoe UI", 14, "bold"),
                                  bg="white")

        self.status_label.pack()

# ================= PROGRESS BAR =================

        style = ttk.Style()
        style.theme_use('default')
        style.configure("TProgressbar", thickness=25)

        self.progress = ttk.Progressbar(main_frame,
                                        orient=HORIZONTAL,
                                        length=450,
                                        mode="determinate")

        self.progress.pack(pady=30)

# ================= FUNCTION =================

    def calculate_percentage(self):

        student_id = self.id_entry.get().strip()

        total = 0
        present = 0
        student_name = ""

        if student_id == "":
            messagebox.showerror("Error", "Please enter Student ID")
            return

        try:

            if not os.path.exists("attendance.csv"):
                messagebox.showerror("Error", "attendance.csv file not found")
                return

            with open("attendance.csv") as f:

                reader = csv.reader(f)

                for row in reader:

                    # your csv format
                    # Name, Roll, ID, Time, Date, Status

                    if len(row) >= 6 and row[2].strip() == student_id:

                        student_name = row[0]
                        total += 1

                        if row[5].strip().lower() == "present":
                            present += 1

        except Exception as e:
            messagebox.showerror("Error", str(e))
            return

        if total == 0:
            messagebox.showinfo("Result", "Student not found")
            self.progress["value"] = 0
            return

        percentage = (present / total) * 100

        self.result_label.config(
            text=f"Student: {student_name}   |   Attendance: {percentage:.2f}%"
        )

        self.progress["value"] = percentage

        if percentage >= 75:
            self.status_label.config(text="Status: GOOD STANDING", fg="green")
        else:
            self.status_label.config(text="Status: WARNING (Below 75%)", fg="red")


# ================= MAIN =================

if __name__ == "__main__":

    root = Tk()
    obj = StudentAttendance(root)
    root.mainloop()

# from tkinter import *
# from tkinter import ttk, messagebox
# from PIL import Image, ImageTk
# import csv
# import os
# import matplotlib.pyplot as plt


# class StudentAttendance:

#     def __init__(self, root):

#         self.root = root
#         self.root.title("Student Attendance Dashboard")
#         self.root.state("zoomed")

#         screen_width = self.root.winfo_screenwidth()
#         screen_height = self.root.winfo_screenheight()

# # ================= TOP IMAGE =================

#         img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
#         img = img.resize((screen_width, 200), Image.LANCZOS)
#         self.photoimg = ImageTk.PhotoImage(img)

#         Label(self.root, image=self.photoimg).place(x=0, y=0,
#                                                     width=screen_width,
#                                                     height=200)

# # ================= BACKGROUND =================

#         img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
#         img2 = img2.resize((screen_width, screen_height-200), Image.LANCZOS)
#         self.photoimg2 = ImageTk.PhotoImage(img2)

#         bg_img = Label(self.root, image=self.photoimg2)
#         bg_img.place(x=0, y=200, width=screen_width, height=screen_height-200)

# # ================= TITLE =================

#         Label(bg_img,
#               text="STUDENT ATTENDANCE DASHBOARD",
#               font=("Segoe UI", 30, "bold"),
#               bg="white",
#               fg="darkgreen").place(x=0, y=0,
#                                     width=screen_width,
#                                     height=60)

# # ================= MAIN PANEL =================

#         main_frame = Frame(bg_img, bd=3, bg="white", relief=RIDGE)
#         main_frame.place(relx=0.5, rely=0.55, anchor=CENTER,
#                          width=800, height=420)

#         Label(main_frame,
#               text="Attendance Checker",
#               font=("Segoe UI", 20, "bold"),
#               bg="white",
#               fg="#1a73e8").pack(pady=10)

#         Label(main_frame,
#               text="Enter Student ID",
#               font=("Segoe UI", 14),
#               bg="white").pack()

#         self.id_entry = Entry(main_frame,
#                               font=("Segoe UI", 16),
#                               justify="center")

#         self.id_entry.pack(pady=10, ipadx=70)

#         Button(main_frame,
#                text="Check Attendance",
#                command=self.calculate_percentage,
#                font=("Segoe UI", 13, "bold"),
#                bg="#1a73e8",
#                fg="white").pack(pady=10)

# # ================= STUDENT PHOTO =================

#         self.photo_label = Label(main_frame, bg="white")
#         self.photo_label.pack(pady=5)

# # ================= RESULT =================

#         self.result_label = Label(main_frame,
#                                   text="",
#                                   font=("Segoe UI", 16, "bold"),
#                                   bg="white")

#         self.result_label.pack(pady=10)

# # ================= CIRCULAR METER =================

#         self.canvas = Canvas(main_frame, width=150,
#                              height=150, bg="white",
#                              highlightthickness=0)

#         self.canvas.pack()

# # ================= GRAPH BUTTON =================

#         Button(main_frame,
#                text="Show Attendance Graph",
#                command=self.show_graph,
#                font=("Segoe UI", 11),
#                bg="green",
#                fg="white").pack(pady=10)

# # ================= CALCULATE =================

#     def calculate_percentage(self):

#         student_id = self.id_entry.get().strip()

#         total = 0
#         present = 0
#         student_name = ""

#         if student_id == "":
#             messagebox.showerror("Error", "Please enter Student ID")
#             return

#         if not os.path.exists("attendance.csv"):
#             messagebox.showerror("Error", "attendance.csv not found")
#             return

#         with open("attendance.csv") as f:

#             reader = csv.reader(f)

#             for row in reader:

#                 if len(row) >= 6 and row[2].strip() == student_id:

#                     student_name = row[0]
#                     total += 1

#                     if row[5].lower() == "present":
#                         present += 1

#         if total == 0:
#             messagebox.showinfo("Result", "Student not found")
#             return

#         percentage = (present/total)*100

#         self.result_label.config(
#             text=f"Student: {student_name}   |   Attendance: {percentage:.2f}%"
#         )

# # ================= SHOW PHOTO =================

#         photo_path = f"dataset/{student_id}.jpg"

#         if os.path.exists(photo_path):

#             img = Image.open(photo_path)
#             img = img.resize((120,120))

#             photo = ImageTk.PhotoImage(img)

#             self.photo_label.config(image=photo)
#             self.photo_label.image = photo

# # ================= DRAW CIRCLE =================

#         self.canvas.delete("all")

#         extent = percentage * 3.6

#         self.canvas.create_oval(10,10,140,140,
#                                 outline="#ddd",
#                                 width=10)

#         self.canvas.create_arc(10,10,140,140,
#                                start=90,
#                                extent=-extent,
#                                style=ARC,
#                                outline="green",
#                                width=10)

#         self.canvas.create_text(75,75,
#                                 text=f"{int(percentage)}%",
#                                 font=("Segoe UI",14,"bold"))

# # ================= GRAPH =================

#     def show_graph(self):

#         dates = []
#         status = []

#         with open("attendance.csv") as f:

#             reader = csv.reader(f)

#             for row in reader:

#                 dates.append(row[4])
#                 status.append(1 if row[5].lower()=="present" else 0)

#         plt.figure(figsize=(6,4))

#         plt.plot(dates, status, marker="o")

#         plt.title("Attendance History")
#         plt.ylabel("Present = 1 , Absent = 0")
#         plt.xlabel("Date")

#         plt.show()


# # ================= MAIN =================

# if __name__ == "__main__":

#     root = Tk()
#     obj = StudentAttendance(root)
#     root.mainloop()