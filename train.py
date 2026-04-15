from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
import os


class train:

    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

        # ===== FIRST IMAGE =====
        img = Image.open(r"D:\project-images F_R_S\college_images\bg.jpg")
        img = img.resize((1530, 200), Image.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=1530, height=200)

        # ===== SECOND IMAGE =====
        img2 = Image.open(r"D:\project-images F_R_S\college_images\bg_ch02.jpeg")
        img2 = img2.resize((1530, 590), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        bg_img = Label(self.root, image=self.photoimg2)
        bg_img.place(x=0, y=200, width=1530, height=590)

        title_lbl = Label(
            bg_img,
            text="TRAIN DATA SET",
            font=("Segoe UI", 35, "bold"),
            bg="light blue",
            fg="black"
        )
        title_lbl.place(x=0, y=0, width=1530, height=45)

        # ===== BUTTON =====
        b1 = Button(
            bg_img,
            text="Train Data",
            cursor="hand2",
            command=self.train_classifier,
            font=("museo slab", 15, "bold"),
            bg="black",
            fg="white"
        )
        b1.place(x=540, y=250, width=450, height=80)

    # ================= TRAIN FUNCTION =================
    def train_classifier(self):

        data_dir = "data"

        if not os.path.exists(data_dir):
            messagebox.showerror("Error", "Data folder not found!")
            return

        path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

        faces = []
        ids = []

        for image in path:

            file_name = os.path.basename(image)

            if not file_name.endswith(".jpg"):
                continue

            parts = file_name.split(".")

            if len(parts) < 3:
                continue

            try:
                id = int(parts[1])
            except:
                continue

            img = Image.open(image).convert('L')
            imageNp = np.array(img, 'uint8')

            faces.append(imageNp)
            ids.append(id)

            cv2.imshow("Training", imageNp)
            cv2.waitKey(1)

        if len(faces) == 0:
            messagebox.showerror("Error", "No valid images found in data folder!")
            return

        ids = np.array(ids)

        # ✅ MUST use contrib version
        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces, ids)
        clf.write("classifier.xml")

        cv2.destroyAllWindows()
        messagebox.showinfo("Result", "Training datasets completed!!")


if __name__ == "__main__":
    root = Tk()
    obj = train(root)
    root.mainloop()
# from tkinter import *
# from tkinter import ttk
# from tkinter import messagebox
# from PIL import Image,ImageTk
# import cv2
# import numpy as np
# import mysql.connector
# import os

# class train:

#     def __init__(self, root):
#         self.root = root
#         self.root.geometry("1530x790+0+0")
#         self.root.title("Face Recognition System")

# #  first image 
     
        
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


#         title_lbl=Label(bg_img,text="TRAIN DATA SET",font=("Segoe UI",35,"bold"),bg="light blue",fg="black")
#         title_lbl.place(x=0,y=0,width=1530,height=45)

# # button=========
#         b1=Button(bg_img,text="Train Data",cursor="hand2",command=self.train_classifier,font=("museo slab",15,"bold"),bg="black",fg="white")
#         b1.place(x=540,y=250,width=450,height=80) 


#     # def train_classifier(self):
#     #     data_dir=("data")
#     #     path=[os.path.join(data_dir,file) for file in os.listdir(data_dir)]
        
#     #     faces=[]
#     #     ids=[]

#     #     for image in path:
#     #         img=Image.open(image).convert('L') # gray scale image
#     #         imageNp=np.array(img,'uint8')
#     #         id=int(os.path.split(image)[1].split('.')[1])

#     #         faces.append(imageNp)
#     #         ids.append(id)
#     #         cv2.imshow("Training",imageNp)
#     #         cv2.waitKey(1)==13
#     #     ids=np.array(ids)
         
#     #     # train the classifier and save
#     #     clf=cv2.face.LBPHFaceRecognizer_create()
#     #     clf.train(faces,ids)
#     #     clf.write("classifier.xml")
#     #     cv2.destroyAllWindows()
#     #     messagebox.showinfo("Result","Training datasets completed!!")

# def train_classifier(self):

#     data_dir = "data"

#     if not os.path.exists(data_dir):
#         messagebox.showerror("Error", "Data folder not found")
#         return

#     path = [os.path.join(data_dir, file) for file in os.listdir(data_dir)]

#     faces = []
#     ids = []

#     for image in path:

#         file_name = os.path.basename(image)

#         # ✅ Skip non-jpg files
#         if not file_name.endswith(".jpg"):
#             continue

#         parts = file_name.split(".")

#         # ✅ Ensure correct filename format
#         if len(parts) < 3:
#             continue

#         try:
#             id = int(parts[1])
#         except:
#             continue

#         img = Image.open(image).convert('L')
#         imageNp = np.array(img, 'uint8')

#         faces.append(imageNp)
#         ids.append(id)

#         cv2.imshow("Training", imageNp)
#         cv2.waitKey(1)

#     if len(faces) == 0:
#         messagebox.showerror("Error", "No valid training images found")
#         return

#     ids = np.array(ids)

#     clf = cv2.face.LBPHFaceRecognizer_create()
#     clf.train(faces, ids)
#     clf.write("classifier.xml")

#     cv2.destroyAllWindows()
#     messagebox.showinfo("Result", "Training datasets completed successfully!")
# if __name__ == "__main__":
#     root = Tk()
#     obj = train(root)
#     root.mainloop()
     