# from tkinter import *
# from tkinter import scrolledtext


# class HelpChat:

#     def __init__(self, root):

#         self.root = root
#         self.root.title("Attendance Assistant")
#         self.root.geometry("420x550")
#         self.root.configure(bg="#f1f3f6")

# # ================= HEADER =================

#         header = Frame(root, bg="#1a73e8", height=60)
#         header.pack(fill=X)

#         Label(header,
#               text="Attendance Assistant",
#               font=("Segoe UI",14,"bold"),
#               bg="#1a73e8",
#               fg="white").pack(pady=15)

# # ================= CHAT DISPLAY =================

#         chat_frame = Frame(root)
#         chat_frame.pack(fill=BOTH, expand=True)

#         self.chat_area = scrolledtext.ScrolledText(
#             chat_frame,
#             wrap=WORD,
#             font=("Segoe UI",11),
#             bg="white",
#             bd=0
#         )

#         self.chat_area.pack(fill=BOTH, expand=True, padx=10, pady=10)

#         self.chat_area.insert(END,
#             "Bot: Hello 👋\n"
#             "I am your Attendance Assistant.\n"
#             "Ask me anything about the system.\n\n")

#         self.chat_area.config(state=DISABLED)

# # ================= INPUT AREA =================

#         input_frame = Frame(root, bg="#f1f3f6")
#         input_frame.pack(fill=X)

#         self.entry = Entry(input_frame,
#                            font=("Segoe UI",11))

#         self.entry.pack(side=LEFT,
#                         fill=X,
#                         expand=True,
#                         padx=10,
#                         pady=10)

#         self.entry.bind("<Return>", self.send_message)

#         send_btn = Button(input_frame,
#                           text="Send",
#                           command=self.send_message,
#                           bg="#1a73e8",
#                           fg="white",
#                           font=("Segoe UI",10,"bold"),
#                           width=8)

#         send_btn.pack(side=RIGHT, padx=10)

# # ================= SEND MESSAGE =================

#     def send_message(self, event=None):

#         user_msg = self.entry.get().strip()

#         if user_msg == "":
#             return

#         self.chat_area.config(state=NORMAL)

#         self.chat_area.insert(END, f"You: {user_msg}\n")

#         bot_reply = self.get_bot_response(user_msg.lower())

#         self.chat_area.insert(END, f"Bot: {bot_reply}\n\n")

#         self.chat_area.config(state=DISABLED)

#         self.chat_area.yview(END)

#         self.entry.delete(0, END)

# # ================= BOT LOGIC =================

#     def get_bot_response(self, msg):

#         if "hello" in msg:
#             return "Hello! How can I help you today?"

#         elif "attendance" in msg:
#             return "Enter your Student ID and click 'Check Attendance'."

#         elif "75" in msg:
#             return "Students must maintain at least 75% attendance."

#         elif "file" in msg:
#             return "Attendance data is stored in attendance.csv."

#         elif "graph" in msg:
#             return "Attendance graphs show presence history."

#         else:
#             return "Sorry, I didn't understand that. Try asking about attendance."


# if __name__ == "__main__":

#     root = Tk()
#     app = HelpChat(root)
#     root.mainloop()

from tkinter import *


class HelpChat:

    def __init__(self, root):

        self.root = root
        self.root.title("Attendance Assistant")
        self.root.geometry("420x550")
        self.root.configure(bg="#f1f3f6")

# ===== HEADER =====

        header = Frame(root, bg="#1a73e8", height=60)
        header.pack(fill=X)

        Label(header,
              text="Attendance Assistant",
              font=("Segoe UI",14,"bold"),
              bg="#1a73e8",
              fg="white").pack(pady=15)

# ===== CHAT AREA =====

        self.canvas = Canvas(root, bg="#f1f3f6")
        self.canvas.pack(fill=BOTH, expand=True)

        self.chat_frame = Frame(self.canvas, bg="#f1f3f6")
        self.canvas.create_window((0,0), window=self.chat_frame, anchor="nw")

# ===== INPUT AREA =====

        input_frame = Frame(root, bg="#f1f3f6")
        input_frame.pack(fill=X)

        self.entry = Entry(input_frame, font=("Segoe UI",11))
        self.entry.pack(side=LEFT, fill=X, expand=True, padx=10, pady=10)

        self.entry.bind("<Return>", self.send_message)

        Button(input_frame,
               text="Send",
               command=self.send_message,
               bg="#1a73e8",
               fg="white",
               font=("Segoe UI",10,"bold")).pack(side=RIGHT, padx=10)

# ===== FIRST MESSAGE =====

        self.add_bot_message("Hello 👋\nI am your Attendance Assistant.\nAsk me anything about the system.")

# ===== ADD USER MESSAGE =====

    def add_user_message(self, message):

        bubble = Label(self.chat_frame,
                       text=message,
                       bg="#1a73e8",
                       fg="white",
                       font=("Segoe UI",10),
                       wraplength=250,
                       justify=LEFT,
                       padx=10,
                       pady=5)

        bubble.pack(anchor="e", pady=5, padx=10)

# ===== ADD BOT MESSAGE =====

    def add_bot_message(self, message):

        bubble = Label(self.chat_frame,
                       text=message,
                       bg="white",
                       fg="black",
                       font=("Segoe UI",10),
                       wraplength=250,
                       justify=LEFT,
                       padx=10,
                       pady=5)

        bubble.pack(anchor="w", pady=5, padx=10)

# ===== SEND MESSAGE =====

    def send_message(self, event=None):

        msg = self.entry.get().strip()

        if msg == "":
            return

        self.add_user_message(msg)

        response = self.get_bot_response(msg.lower())

        self.add_bot_message(response)

        self.entry.delete(0, END)

# ===== BOT LOGIC =====

    def get_bot_response(self, msg):

        if "hello" in msg:
            return "Hello! How can I help you today?"

        elif "attendance" in msg:
            return "Enter your Student ID and click 'Check Attendance'."

        elif "75" in msg:
            return "Students must maintain at least 75% attendance."

        elif "file" in msg:
            return "Attendance data is stored in attendance.csv."

        elif "graph" in msg:
            return "Attendance graphs show your presence history."

        else:
            return "Sorry, I didn't understand that."


if __name__ == "__main__":

    root = Tk()
    app = HelpChat(root)
    root.mainloop()