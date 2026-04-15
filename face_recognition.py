# from tkinter import *
# from tkinter import ttk
# from tkinter import messagebox
# from PIL import Image, ImageTk
# from time import strftime 
# from datetime import datetime 
# import cv2
# import numpy as np
# import os
# import mysql.connector 


# class face_Recognition:

#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1530x790+0+0")
#         self.root.title("Face Recognition System")

#         # ===== FIRST TOP IMAGE =====
#         img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
#         img = img.resize((1530, 200), Image.LANCZOS)
#         self.photoimg = ImageTk.PhotoImage(img)

#         Label(self.root, image=self.photoimg).place(x=0, y=0, width=1530, height=200)

#         # ===== SECOND BACKGROUND =====
#         img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
#         img2 = img2.resize((1530, 590), Image.LANCZOS)
#         self.photoimg2 = ImageTk.PhotoImage(img2)

#         Label(self.root, image=self.photoimg2).place(x=0, y=200, width=1530, height=590)

#         # ===== TITLE =====
#         Label(self.root,
#               text="FACE RECOGNITION SYSTEM",
#               font=("Segoe UI", 35, "bold"),
#               bg="light blue",
#               fg="black").place(x=0, y=200, width=1530, height=50)

#         # ===== LEFT IMAGE =====
#         img3 = Image.open(r"D:\project-images F_R_S\college_images\facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg")
#         img3 = img3.resize((530, 500), Image.LANCZOS)
#         self.photoimg3 = ImageTk.PhotoImage(img3)

#         Label(self.root, image=self.photoimg3).place(x=40, y=280, width=530, height=500)

#         # ===== RIGHT IMAGE =====
#         img4 = Image.open(r"D:\project-images F_R_S\college_images\face_detector1.jpg")
#         img4 = img4.resize((530, 500), Image.LANCZOS)
#         self.photoimg4 = ImageTk.PhotoImage(img4)

#         Label(self.root, image=self.photoimg4).place(x=960, y=280, width=530, height=500)

#         # ===== CENTER BUTTON =====
#         Button(self.root,
#                text="Face Recognition",
#                cursor="hand2",
#                font=("museo slab", 16, "bold"),
#                bg="light blue",
#                fg="black",
#                command=self.face_recog
#                ).place(x=670, y=470, width=200, height=60)
        
#     # ===========Attrndence Button===========
#     def mark_attendance(self, n, c, d):
#         with open("attendance.csv", "r+", newline="\n") as f:
#             data = f.readlines()
#             name_list = []
#             for line in data:
#                 entry = line.split(",")
#                 name_list.append(entry[0])
#             if ((n not in name_list) and (c not in name_list) and (d not in name_list)):
#                 now = datetime.now()
#                 d1 = now.strftime("%d/%m/%Y")
#                 dtString = now.strftime("%H:%M:%S")
#                 f.writelines(f"\n{n},{c},{d},{dtString},{d1},Present")


#     # ===== FACE RECOGNITION FUNCTION =====
#     def face_recog(self):
#         def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):
#             gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#             features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

#             coord = []

#             for (x, y, w, h) in features:
#                 cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
#                 id, predict = clf.predict(gray_image[y:y + h, x:x + w])
#                 confidence = int((100 * (1 - predict / 300)))

#                 conn = mysql.connector.connect(host="localhost", username="root", password="AbirAS2005AS@", database="face_recognozer")
#                 my_cursor = conn.cursor()
                


#                 # my_cursor.execute("select Name from student where id=%s", (id,))
#                 # n = my_cursor.fetchone()
#                 # n = "+".join(n)

#                 # my_cursor.execute("select Roll from student where Student_id=%s", (id,))
#                 # r = my_cursor.fetchone()
#                 # r = "+".join(r)

#                 # my_cursor.execute("select Dep from student where Student_id=%s", (id,))
#                 # d = my_cursor.fetchone()
#                 # d = "+".join(d)
                


#                 my_cursor = conn.cursor()

#                 my_cursor.execute("SELECT Name FROM student WHERE id=%s", (id,))
#                 n = my_cursor.fetchone()
#                 n = n[0] if n else "Unknown"

#                 my_cursor.execute("SELECT id FROM student WHERE id=%s", (id,))
#                 d = my_cursor.fetchone()
#                 d = d[0] if d else "Unknown"

#                 my_cursor.execute("SELECT course FROM student WHERE id=%s", (id,))
#                 c = my_cursor.fetchone()
#                 c = c[0] if c else "Unknown"
                
#             #     if confidence > 77:
#             #         cv2.putText(img, f"Name:{n}", (x, y - 55), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 3)
#             #         cv2.putText(img, f"Roll:{r}", (x, y - 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 3)
#             #         cv2.putText(img, f"Department:{d}", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX, 0.8, color, 3)            
#             #         self.mark_attendance(r, n, d)
#             #     else:
#             #         cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
#             #         cv2.putText(img, "Unknown Face", (x, y - 5), cv2.FONT_HERSHEY_COMPLEX,0.8,(0, 0, 255), 3)

#             #     coord.append((x, y, w, h))

#             # return coord 
#                 if confidence > 77:
#                     cv2.putText(img, f"Name: {n}", (x, y - 45),
#                     cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

#                     cv2.putText(img, f"Course: {c}", (x, y - 25),
#                     cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

#                     cv2.putText(img, f"id: {d}", (x, y - 5),
#                     cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)
#                     self.mark_attendance(n, c, d)
#                 else:
#                     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
#                     cv2.putText(img, "Unknown Face", (x, y - 10),
#                     cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)
                    
#         def recognize(img, clf, faceCascade):
#             coord = draw_boundary(img, faceCascade, 1.1, 10, (255, 255, 255), "Face", clf)
#             return img
#         faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
#         clf = cv2.face.LBPHFaceRecognizer_create()
#         clf.read("classifier.xml")
#         video_cap = cv2.VideoCapture(0) 
        
#         while True:
#             ret, img = video_cap.read()
#             img = recognize(img, clf, faceCascade)
#             cv2.imshow("Welcome to Face Recognition", img)

#             if cv2.waitKey(1) == 13:  # Press 'Enter' to exit
#                 break   
#         video_cap.release()
#         cv2.destroyAllWindows() 
   

        
        
   


# if __name__ == "__main__":
#     root = Tk()
#     obj = face_Recognition(root)
#     root.mainloop()

from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
from time import strftime 
from datetime import datetime 
import cv2
import numpy as np
import os
import mysql.connector 


class face_Recognition:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
        img = img.resize((1530, 200), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)
        Label(self.root, image=self.photoimg).place(x=0, y=0, width=1530, height=200)

        img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
        img2 = img2.resize((1530, 590), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)
        Label(self.root, image=self.photoimg2).place(x=0, y=200, width=1530, height=590)

        Label(self.root,text="FACE RECOGNITION SYSTEM",
              font=("Segoe UI", 35, "bold"),
              bg="light blue",
              fg="black").place(x=0, y=200, width=1530, height=50)

        img3 = Image.open(r"D:\project-images F_R_S\college_images\facial_recognition_system_identification_digital_id_security_scanning_thinkstock_858236252_3x3-100740902-large.jpg")
        img3 = img3.resize((530, 500), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)
        Label(self.root, image=self.photoimg3).place(x=40, y=280, width=530, height=500)

        img4 = Image.open(r"D:\project-images F_R_S\college_images\face_detector1.jpg")
        img4 = img4.resize((530, 500), Image.LANCZOS)
        self.photoimg4 = ImageTk.PhotoImage(img4)
        Label(self.root, image=self.photoimg4).place(x=960, y=280, width=530, height=500)

        Button(self.root,text="Face Recognition",
               cursor="hand2",
               font=("museo slab", 16, "bold"),
               bg="light blue",
               fg="black",
               command=self.face_recog).place(x=670, y=470, width=200, height=60)


    # ================= Attendance =================
    def mark_attendance(self, n, c, d):
        with open("attendance.csv", "a+", newline="\n") as f:
            f.seek(0)
            data = f.readlines()
            name_list = []

            for line in data:
                entry = line.split(",")
                name_list.append(entry[0])

            if n not in name_list:
                now = datetime.now()
                d1 = now.strftime("%d/%m/%Y")
                dtString = now.strftime("%H:%M:%S")

                f.writelines(f"\n{n},{c},{d},{dtString},{d1},Present")


    # ================= Face Recognition =================
    def face_recog(self):

        faceCascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        eyeCascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        video_cap = cv2.VideoCapture(0)

        blink_counter = 0
        blink_detected = False

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, color, text, clf):

            nonlocal blink_counter
            nonlocal blink_detected

            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            features = classifier.detectMultiScale(gray_image, scaleFactor, minNeighbors)

            for (x, y, w, h) in features:

                cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)

                face_gray = gray_image[y:y+h, x:x+w]

                # ===== Eye Detection =====
                eyes = eyeCascade.detectMultiScale(face_gray, 1.1, 5)

                if len(eyes) >= 2:
                    blink_counter += 1
                else:
                    if blink_counter > 2:
                        blink_detected = True
                    blink_counter = 0

                id, predict = clf.predict(face_gray)
                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="AbirAS2005AS@",
                    database="face_recognozer"
                )

                my_cursor = conn.cursor()

                my_cursor.execute("SELECT Name FROM student WHERE id=%s", (id,))
                n = my_cursor.fetchone()
                n = n[0] if n else "Unknown"

                my_cursor.execute("SELECT id FROM student WHERE id=%s", (id,))
                d = my_cursor.fetchone()
                d = d[0] if d else "Unknown"

                my_cursor.execute("SELECT course FROM student WHERE id=%s", (id,))
                c = my_cursor.fetchone()
                c = c[0] if c else "Unknown"

                if confidence > 77 and blink_detected:

                    cv2.putText(img, f"Name: {n}", (x, y - 45),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

                    cv2.putText(img, f"Course: {c}", (x, y - 25),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

                    cv2.putText(img, f"id: {d}", (x, y - 5),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0,255,0), 2)

                    self.mark_attendance(n, c, d)

                else:
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 3)
                    cv2.putText(img, "Blink to Verify", (x, y - 10),
                                cv2.FONT_HERSHEY_COMPLEX, 0.8, (0, 0, 255), 2)

        while True:

            ret, img = video_cap.read()

            draw_boundary(img, faceCascade, 1.1, 10, (255,255,255), "Face", clf)

            cv2.imshow("Welcome to Face Recognition", img)

            if cv2.waitKey(1) == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    root = Tk()
    obj = face_Recognition(root)
    root.mainloop()