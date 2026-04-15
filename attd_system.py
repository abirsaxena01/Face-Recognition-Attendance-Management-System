from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
import csv
from tkinter import filedialog
from tkinter import messagebox

mydata = []

class attandence:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Student Attendance Management System")
# ===========variable=============
        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()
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
        Label(bg_img, text=" ATTENDANCE MANAGEMENT SYSTEM",
              font=("times new roman", 30, "bold"),
              bg="white", fg="darkgreen").place(x=0, y=0, width=1530, height=50)

# ================= MAIN FRAME =================
        main_frame = Frame(bg_img, bd=2, bg="white")
        main_frame.place(x=10, y=55, width=1500, height=560)

# ================= LEFT FRAME =================
        left_frame = LabelFrame(main_frame, text="Student Information",
                                font=("Segoe UI", 12, "bold"),
                                bg="white")
        left_frame.place(x=10, y=10, width=730, height=540)

# ================= LEFT IMAGE =================
        img_left = Image.open(r"D:\project-images F_R_S\college_images\face_detector1.jpg")
        img_left = img_left.resize((720, 120))
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        Label(left_frame, image=self.photoimg_left).place(x=5, y=0, width=720, height=120)

# ================= FORM FRAME =================
        # form_frame = Frame(left_frame, bg="white")
        # form_frame.place(x=5, y=130, width=720, height=500)

        # Label(form_frame, text="Attendance ID:",font=("Segoe UI", 12,"bold"), textvariable=self.var_atten_id,bg="white").grid(row=0, column=0, padx=10, pady=10)
        # Entry(form_frame).grid(row=0, column=1)

        # Label(form_frame, text="Student Name:",font=("Segoe UI", 12,"bold"), textvariable=self.var_atten_name,bg="white").grid(row=0, column=2, padx=10, pady=10)
        # Entry(form_frame).grid(row=0, column=3)

        # Label(form_frame, text="Roll No.:", font=("Segoe UI", 12,"bold"),textvariable=self.var_atten_roll,bg="white").grid(row=1, column=0, padx=10, pady=10)
        # Entry(form_frame).grid(row=1, column=1)

        # Label(form_frame, text="Department:",font=("Segoe UI", 12,"bold"),textvariable=self.var_atten_dep,bg="white").grid(row=1, column=2,padx=10, pady=10)
        # Entry(form_frame).grid(row=1, column=3)

        # Label(form_frame, text="Time:",font=("Segoe UI", 12,"bold"),textvariable=self.var_atten_time,bg="white").grid(row=2, column=0,padx=10, pady=10)
        # Entry(form_frame).grid(row=2, column=1)

        # Label(form_frame, text="Date:",font=("Segoe UI", 12,"bold"),textvariable=self.var_atten_date,bg="white").grid(row=2, column=2,padx=10, pady=10)
        # Entry(form_frame).grid(row=2, column=3)

        # Label(form_frame, text="Attendance Status:", font=("Segoe UI", 12, "bold"),textvariable=self.var_atten_attendance, bg="white").grid(row=3, column=0, padx=10, pady=10)

        # status_combo = ttk.Combobox(form_frame, width=18, state="readonly")
        # status_combo["values"] = ("Status", "Present", "Absent")
        # status_combo.current(0)
        # status_combo.grid(row=3, column=1)
        # ================= FORM FRAME =================
        form_frame = Frame(left_frame, bg="white")
        form_frame.place(x=5, y=130, width=720, height=500)

        # Attendance ID
        Label(form_frame, text="Attendance ID:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=0, column=0, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_id).grid(row=0, column=1)

        # Student Name
        Label(form_frame, text="Student Name:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=0, column=2, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_name).grid(row=0, column=3)

        # Roll No
        Label(form_frame, text="Roll No.:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=1, column=0, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_roll).grid(row=1, column=1)

        # Department
        Label(form_frame, text="Department:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=1, column=2, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_dep).grid(row=1, column=3)

        # Time
        Label(form_frame, text="Time:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=2, column=0, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_time).grid(row=2, column=1)

        # Date
        Label(form_frame, text="Date:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=2, column=2, padx=10, pady=10)
        Entry(form_frame, textvariable=self.var_atten_date).grid(row=2, column=3)

        # Attendance Status
        Label(form_frame, text="Attendance Status:", font=("Segoe UI", 12, "bold"), bg="white").grid(row=3, column=0, padx=10, pady=10)

        status_combo = ttk.Combobox(
            form_frame,
            textvariable=self.var_atten_attendance,
            width=18,
            state="readonly"
        )
        status_combo["values"] = ("Status", "Present", "Absent")
        status_combo.current(0)
        status_combo.grid(row=3, column=1)

# ================= BUTTON FRAME =================
        btn_frame = Frame(left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=5, y=390, width=720, height=30)

        Button(btn_frame, text="Import CSV",command=self.importCsv, width=20,bg="black", fg="white").grid(row=0, column=0, padx=20)
        Button(btn_frame, text="Export CSV", command=self.exportCsv, width=20 ,bg="black", fg="white").grid(row=0, column=1, padx=20)
        Button(btn_frame, text="Update", width=20,bg="black", fg="white").grid(row=0, column=2, padx=20)
        Button(btn_frame, text="Reset", width=20 ,command=self.reset_data ,bg="black", fg="white").grid(row=0, column=3, padx=20)

# ================= RIGHT FRAME =================
        right_frame = LabelFrame(main_frame, text="Student Details",
                                 font=("times new roman", 12, "bold"),
                                 bg="white")
        right_frame.place(x=750, y=10, width=730, height=540)

# ================= TABLE =================
        table_frame = Frame(right_frame, bd=2, relief=RIDGE)
        table_frame.place(x=5, y=10, width=710, height=500)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table = ttk.Treeview(
            table_frame,
            column=("id", "roll", "name", "department", "time", "date", "attendance"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        self.attendance_table.heading("id", text="Attendance ID")
        self.attendance_table.heading("roll", text="Roll")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("department", text="Department")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("attendance", text="Attendance")

        self.attendance_table["show"] = "headings"

        self.attendance_table.pack(fill=BOTH, expand=1)

        self.attendance_table.bind("<ButtonRelease>", self.get_cursor)

# ================= Fetch Data =================
    def fetchData(self, rows):
        self.attendance_table.delete(*self.attendance_table.get_children())
        for i in rows:
            self.attendance_table.insert("", END, values=i)

# ================= Import CSV =================
    def importCsv(self):
        global mydata
        mydata.clear()

        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
            parent=self.root
        )

        if not fln:
            return

        with open(fln) as myfile:
            csvread = csv.reader(myfile, delimiter=",")

            for i in csvread:
                if len(i) == 6:
                    name = i[0]
                    roll = i[1]
                    sid = i[2]
                    time = i[3]
                    date = i[4]
                    status = i[5]

                    new_row = [sid, roll, name, "B.Tech", time, date, status]
                    mydata.append(new_row)

        self.fetchData(mydata)

# ================= Export CSV =================
    def exportCsv(self):
        try:
            if len(mydata) < 1:
                messagebox.showerror("No Data", "No data available to export", parent=self.root)
                return

            fln = filedialog.asksaveasfilename(
                initialdir=os.getcwd(),
                title="Save CSV",
                defaultextension=".csv",
                filetypes=(("CSV File", "*.csv"), ("All Files", "*.*")),
                parent=self.root
            )

            if not fln:
                return

            with open(fln, mode="w", newline="") as myfile:
                exp_write = csv.writer(myfile, delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)

            messagebox.showinfo("Export", "Data exported successfully")

        except Exception as es:
            messagebox.showerror("Error", f"Due To: {str(es)}", parent=self.root)

# ================= Table Row Click =================
    # def get_cursor(self, event=""):
    #     cursor_row = self.attendance_table.focus()x``
    #     content = self.attendance_table.item(cursor_row)
    #     row = content['values']
    #     self.var_atten_id.set(row[0])
    #     self.var_atten_roll.set(row[1])
    #     self.var_atten_name.set(row[2])
    #     self.var_atten_dep.set(row[3])
    #     self.var_atten_time.set(row[4])
    #     self.var_atten_date.set(row[5])
    #     self.var_atten_attendance.set(row[6])
    #     print(row)

    def get_cursor(self, event=""):
        cursor_row = self.attendance_table.focus()
        content = self.attendance_table.item(cursor_row)
        row = content["values"]

        if row:
            self.var_atten_id.set(row[0])
            self.var_atten_roll.set(row[1])
            self.var_atten_name.set(row[2])
            self.var_atten_dep.set(row[3])
            self.var_atten_time.set(row[4])
            self.var_atten_date.set(row[5])
            self.var_atten_attendance.set(row[6])

    def reset_data(self):
        self.var_atten_id.set(" ")
        self.var_atten_roll.set(" ")
        self.var_atten_name.set(" ")
        self.var_atten_dep.set(" ")
        self.var_atten_time.set(" ")
        self.var_atten_date.set(" ")
        self.var_atten_attendance.set(" ")
                
if __name__ == "__main__":
    root = Tk()
    obj = attandence(root)
    root.mainloop()
