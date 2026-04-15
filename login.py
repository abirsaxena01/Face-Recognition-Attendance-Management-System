

# from tkinter import *
# from tkinter import messagebox
# import mysql.connector
# import subprocess

# # ---------------- DATABASE CONNECTION ----------------
# conn = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="AbirAS2005AS@",  
#     database="face_recognozer_std_login"
# )

# cursor = conn.cursor()

# # ---------------- MAIN WINDOW ----------------
# window = Tk()
# window.title("Login")
# window.geometry('925x500+300+200')
# window.configure(bg="#fff")
# window.resizable(False, False)

# # ---------------- IMAGE ----------------
# img = PhotoImage(file=r"D:\project-images F_R_S\college_images\login.png")
# Label(window, image=img, bg="white").place(x=50, y=50)

# # ---------------- FRAME ----------------
# frame = Frame(window, width=350, height=350, bg="white")
# frame.place(x=480, y=70)

# heading = Label(frame, text="Login", fg="#57a1f8", bg="white",
#                 font=("Microsoft YaHei UI Light", 23, "bold"))
# heading.place(x=100, y=5)

# # ---------------- USERNAME ---------------- 
# def on_enter_user(e):
#     user.delete(0, 'end')

# def on_leave_user(e):
#     if user.get() == '':
#         user.insert(0, 'Username')

# user = Entry(frame, width=25, fg="black", border=0, bg="white",
#              font=("Microsoft YaHei UI Light", 11))
# user.place(x=30, y=80)
# user.insert(0, "Username")
# user.bind("<FocusIn>", on_enter_user)
# user.bind("<FocusOut>", on_leave_user)

# Frame(frame, width=295, height=2, bg="black").place(x=25, y=107)

# # ---------------- PASSWORD ----------------
# def on_enter_pass(e):
#     code.delete(0, 'end')
#     code.config(show="*")

# def on_leave_pass(e):
#     if code.get() == '':
#         code.insert(0, 'Password')
#         code.config(show="")

# code = Entry(frame, width=25, fg="black", border=0, bg="white",
#              font=("Microsoft YaHei UI Light", 11))
# code.place(x=30, y=150)
# code.insert(0, "Password")
# code.bind("<FocusIn>", on_enter_pass)
# code.bind("<FocusOut>", on_leave_pass)

# Frame(frame, width=295, height=2, bg="black").place(x=25, y=177)

# # ---------------- SHOW PASSWORD ----------------
# def toggle_password():
#     if code.cget("show") == "*":
#         code.config(show="")
#     else:
#         code.config(show="*")

# Checkbutton(frame, text="Show Password",
#             bg="white", command=toggle_password).place(x=30, y=190)

# # ---------------- LOGIN FUNCTION ----------------
# def login():

#     username = user.get()
#     password = code.get()

#     cursor.execute(
#         "SELECT * FROM student_login_id_pass WHERE username=%s AND password=%s",
#         (username, password)
#     )

#     result = cursor.fetchone()

#     if result:
#         messagebox.showinfo("Success", "Login Successful")

#         window.destroy()                     # close login window
#         subprocess.Popen(["python", "main.py"])  # open main.py

#     else:
#         messagebox.showerror("Error", "Invalid Username or Password")


# Button(frame, width=39, pady=7, text="Login", bg="#57a1f8",
#        fg="white", border=0, command=login).place(x=35, y=230)

# # ---------------- SIGNUP WINDOW ----------------
# def signup():

#     signup_window = Toplevel(window)
#     signup_window.title("Create Account")
#     signup_window.geometry("450x450")
#     signup_window.configure(bg="#f0f2f5")
#     signup_window.resizable(False, False)

#     card = Frame(signup_window, bg="white", width=350, height=380)
#     card.place(x=50, y=35)

#     title = Label(card, text="Create Account",
#                   font=("Segoe UI", 20, "bold"),
#                   bg="white")
#     title.place(x=80, y=20)

#     # Full Name
#     Label(card, text="Full Name", bg="white").place(x=40, y=80)

#     fullname = Entry(card, width=30, border=0)
#     fullname.place(x=40, y=105)

#     Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=130)

#     # Username
#     Label(card, text="Username", bg="white").place(x=40, y=150)

#     username = Entry(card, width=30, border=0)
#     username.place(x=40, y=175)

#     Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=200)

#     # Password
#     Label(card, text="Password", bg="white").place(x=40, y=220)

#     password = Entry(card, width=30, border=0, show="*")
#     password.place(x=40, y=245)

#     Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=270)

#     # Confirm Password
#     Label(card, text="Confirm Password", bg="white").place(x=40, y=290)

#     confirm = Entry(card, width=30, border=0, show="*")
#     confirm.place(x=40, y=315)

#     Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=340)

#     # Create Account
#     def create_account():

#         name = fullname.get().strip()
#         user = username.get().strip()
#         pwd = password.get().strip()
#         conf = confirm.get().strip()

#         if name == "" or user == "" or pwd == "":
#             messagebox.showerror("Error", "All fields required")
#             return

#         if pwd != conf:
#             messagebox.showerror("Error", "Passwords do not match")
#             return

#         cursor.execute(
#             "INSERT INTO student_login_id_pass (fullname,username,password) VALUES (%s,%s,%s)",
#             (name, user, pwd)
#         )

#         conn.commit()

#         messagebox.showinfo("Success", "Account Created Successfully")
#         signup_window.destroy()

#     Button(card, text="Create Account",
#            bg="#57a1f8", fg="white",
#            width=25, pady=7, border=0,
#            command=create_account).place(x=40, y=350)

# # ---------------- SIGNUP BUTTON ----------------
# label = Label(frame, text="Don't have an account?",
#               fg="black", bg="white")
# label.place(x=75, y=280)

# sign_up = Button(frame, width=6, text="Sign up", border=0,
#                  bg="white", cursor="hand2", fg="#57a1f8",
#                  command=signup)

# sign_up.place(x=215, y=280)

# window.mainloop()  
from tkinter import *
from tkinter import messagebox
import mysql.connector
import subprocess

# ---------------- DATABASE CONNECTION ----------------
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="AbirAS2005AS@",  
    database="face_recognozer_std_login"
)

cursor = conn.cursor()

# ---------------- MAIN WINDOW ----------------
window = Tk()
window.title("Login")
window.geometry('925x500+300+200')
window.configure(bg="#fff")
window.resizable(False, False)

# ---------------- IMAGE ----------------
img = PhotoImage(file=r"D:\project-images F_R_S\college_images\login.png")
Label(window, image=img, bg="white").place(x=50, y=50)

# ---------------- FRAME ----------------
frame = Frame(window, width=350, height=350, bg="white")
frame.place(x=480, y=70)

heading = Label(frame, text="Login", fg="#57a1f8", bg="white",
                font=("Microsoft YaHei UI Light", 23, "bold"))
heading.place(x=100, y=5)

# ---------------- USERNAME ----------------
def on_enter_user(e):
    user.delete(0, 'end')

def on_leave_user(e):
    if user.get() == '':
        user.insert(0, 'Username')

user = Entry(frame, width=25, fg="black", border=0, bg="white",
             font=("Microsoft YaHei UI Light", 11))
user.place(x=30, y=80)
user.insert(0, "Username")
user.bind("<FocusIn>", on_enter_user)
user.bind("<FocusOut>", on_leave_user)

Frame(frame, width=295, height=2, bg="black").place(x=25, y=107)

# ---------------- PASSWORD ----------------
def on_enter_pass(e):
    code.delete(0, 'end')
    code.config(show="*")

def on_leave_pass(e):
    if code.get() == '':
        code.insert(0, 'Password')
        code.config(show="")

code = Entry(frame, width=25, fg="black", border=0, bg="white",
             font=("Microsoft YaHei UI Light", 11))
code.place(x=30, y=150)
code.insert(0, "Password")
code.bind("<FocusIn>", on_enter_pass)
code.bind("<FocusOut>", on_leave_pass)

Frame(frame, width=295, height=2, bg="black").place(x=25, y=177)

# ---------------- SHOW PASSWORD ----------------
def toggle_password():
    if code.cget("show") == "*":
        code.config(show="")
    else:
        code.config(show="*")

Checkbutton(frame, text="Show Password",
            bg="white", command=toggle_password).place(x=30, y=190)

# ---------------- FORGOT PASSWORD WINDOW ----------------
def forgot_password():

    forgot_win = Toplevel(window)
    forgot_win.title("Reset Password")
    forgot_win.geometry("400x300")
    forgot_win.configure(bg="white")

    Label(forgot_win, text="Reset Password",
          font=("Segoe UI", 18, "bold"), bg="white").pack(pady=20)

    Label(forgot_win, text="Username", bg="white").pack()
    user_entry = Entry(forgot_win, width=30)
    user_entry.pack(pady=5)

    Label(forgot_win, text="New Password", bg="white").pack()
    new_pass = Entry(forgot_win, width=30, show="*")
    new_pass.pack(pady=5)

    def update_password():

        username = user_entry.get()
        password = new_pass.get()

        if username == "" or password == "":
            messagebox.showerror("Error", "All fields required")
            return

        cursor.execute(
            "UPDATE student_login_id_pass SET password=%s WHERE username=%s",
            (password, username)
        )

        conn.commit()

        if cursor.rowcount == 0:
            messagebox.showerror("Error", "Username not found")
        else:
            messagebox.showinfo("Success", "Password updated successfully")
            forgot_win.destroy()

    Button(forgot_win, text="Update Password",
           bg="#57a1f8", fg="white",
           width=20, command=update_password).pack(pady=20)

# Forgot password button
Button(frame, text="Forgot Password?",
       bg="white", fg="#57a1f8",
       border=0, cursor="hand2",
       command=forgot_password).place(x=150, y=190)

# ---------------- LOGIN FUNCTION ----------------
def login():

    username = user.get()
    password = code.get()

    cursor.execute(
        "SELECT * FROM student_login_id_pass WHERE username=%s AND password=%s",
        (username, password)
    )

    result = cursor.fetchone()

    if result:
        messagebox.showinfo("Success", "Login Successful")

        window.destroy()
        subprocess.Popen(["python", "main.py"])

    else:
        messagebox.showerror("Error", "Invalid Username or Password")

Button(frame, width=39, pady=7, text="Login", bg="#57a1f8",
       fg="white", border=0, command=login).place(x=35, y=230)

# ---------------- SIGNUP WINDOW ----------------
def signup():

    signup_window = Toplevel(window)
    signup_window.title("Create Account")
    signup_window.geometry("450x450")
    signup_window.configure(bg="#f0f2f5")
    signup_window.resizable(False, False)

    card = Frame(signup_window, bg="white", width=350, height=380)
    card.place(x=50, y=35)

    title = Label(card, text="Create Account",
                  font=("Segoe UI", 20, "bold"),
                  bg="white")
    title.place(x=80, y=20)

    Label(card, text="Full Name", bg="white").place(x=40, y=80)
    fullname = Entry(card, width=30, border=0)
    fullname.place(x=40, y=105)
    Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=130)

    Label(card, text="Username", bg="white").place(x=40, y=150)
    username = Entry(card, width=30, border=0)
    username.place(x=40, y=175)
    Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=200)

    Label(card, text="Password", bg="white").place(x=40, y=220)
    password = Entry(card, width=30, border=0, show="*")
    password.place(x=40, y=245)
    Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=270)

    Label(card, text="Confirm Password", bg="white").place(x=40, y=290)
    confirm = Entry(card, width=30, border=0, show="*")
    confirm.place(x=40, y=315)
    Frame(card, width=260, height=2, bg="#57a1f8").place(x=40, y=340)

    def create_account():

        name = fullname.get().strip()
        user = username.get().strip()
        pwd = password.get().strip()
        conf = confirm.get().strip()

        if name == "" or user == "" or pwd == "":
            messagebox.showerror("Error", "All fields required")
            return

        if pwd != conf:
            messagebox.showerror("Error", "Passwords do not match")
            return

        # 🔹 CHECK IF USERNAME ALREADY EXISTS
        cursor.execute(
            "SELECT * FROM student_login_id_pass WHERE username=%s",
            (user,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            messagebox.showerror("Error", "Username already exists")
            return

        # 🔹 INSERT NEW ACCOUNT
        cursor.execute(
            "INSERT INTO student_login_id_pass (fullname,username,password) VALUES (%s,%s,%s)",
            (name, user, pwd)
        )

        conn.commit()

        messagebox.showinfo("Success", "Account Created Successfully")
        signup_window.destroy()

    Button(card, text="Create Account",
           bg="#57a1f8", fg="white",
           width=25, pady=7, border=0,
           command=create_account).place(x=40, y=350)

# ---------------- SIGNUP BUTTON ----------------
label = Label(frame, text="Don't have an account?",
              fg="black", bg="white")
label.place(x=75, y=280)

sign_up = Button(frame, width=6, text="Sign up", border=0,
                 bg="white", cursor="hand2", fg="#57a1f8",
                 command=signup)

sign_up.place(x=215, y=280)

window.mainloop()