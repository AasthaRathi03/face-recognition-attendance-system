from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
from student import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance
import os


class Face_Recognition_System:

    def __init__(self, root):

        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.state("zoomed")
        self.root.title("Face Recognition Attendance System")
        self.root.config(bg="#0b1120")

        # ===================== HEADER =====================

        header = Frame(self.root, bg="#111827", height=110)
        header.pack(fill=X)

        title = Label(
            header,
            text="FACE RECOGNITION ATTENDANCE SYSTEM",
            font=("Montserrat", 30, "bold"),
            fg="white",
            bg="#111827"
        )
        title.pack(pady=(20, 0))

        subtitle = Label(
            header,
            text="AI Powered Smart Attendance Management",
            font=("Segoe UI", 12),
            fg="#9ca3af",
            bg="#111827"
        )
        subtitle.pack(pady=(5, 0))

        # ===================== MAIN BODY =====================

        body = Frame(self.root, bg="#0b1120")
        body.pack(fill=BOTH, expand=True)

        # Center container
        container = Frame(body, bg="#0b1120")
        container.place(relx=0.5, rely=0.48, anchor=CENTER)

        # ===================== BUTTON DATA =====================

        buttons = [

            ("Student Details", "students.jpg", self.student_details),
            ("Face Detector", "detector.jpg", self.face_detector),
            ("Attendance", "attendance.jpg", self.attendance_data),
            ("Help Desk", "help.jpg", self.help_data),

            ("Train Data", "Modeltrain.jpg", self.train_data),
            ("Photos", "photos.jpg", self.open_img),
            ("Attendance Report", "developer.jpg", self.attendance_report),
            ("Exit", "exit.jpg", self.iExit)

        ]

        self.images = []

        row = 0
        col = 0

        for text, img_name, command in buttons:

            # ===== CARD =====

            card = Frame(
                container,
                bg="#1e293b",
                bd=0,
                relief=RIDGE
            )

            card.grid(row=row, column=col, padx=28, pady=24)

            # ===== IMAGE =====

            try:

                img_path = rf"C:\Users\Aastha Rathi\Downloads\{img_name}"

                img = Image.open(img_path)

                # Slightly smaller images
                img = img.resize((140, 140), Image.LANCZOS)

                photo = ImageTk.PhotoImage(img)

                self.images.append(photo)

                img_btn = Button(
                    card,
                    image=photo,
                    command=command,
                    cursor="hand2",
                    bd=0,
                    bg="#1e293b",
                    activebackground="#1e293b"
                )

                img_btn.pack(padx=12, pady=(12, 8))

            except:
                pass

            # ===== BUTTON =====

            btn = Button(
                card,
                text=text,
                command=command,
                cursor="hand2",
                font=("Segoe UI", 12, "bold"),
                bg="#2563eb",
                fg="white",
                activebackground="#1d4ed8",
                activeforeground="white",
                bd=0,
                pady=8,
                padx=8
            )

            btn.pack(fill=X)

            # Hover Effect

            btn.bind(
                "<Enter>",
                lambda e, b=btn: b.config(bg="#1d4ed8")
            )

            btn.bind(
                "<Leave>",
                lambda e, b=btn: b.config(bg="#2563eb")
            )

            col += 1

            if col > 3:
                col = 0
                row += 1

        # ===================== FOOTER =====================

        footer = Frame(self.root, bg="#111827", height=38)
        footer.pack(fill=X, side=BOTTOM)

        footer_text = Label(
            footer,
            text="Developed for MCA Project | Face Recognition Based Attendance System",
            font=("Segoe UI", 10),
            fg="#9ca3af",
            bg="#111827"
        )

        footer_text.pack(pady=7)

    # ===================== FUNCTIONS =====================

    def student_details(self):

        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):

        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def open_img(self):

        if os.path.exists("data"):
            os.startfile("data")

        else:
            messagebox.showerror(
                "Error",
                "Data folder not found"
            )

    def face_detector(self):

        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):

        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)
        
    def attendance_report(self):
        
        file_path = "attendance.csv"

        if os.path.exists(file_path):

            os.startfile(file_path)

        else:

            messagebox.showerror(
            "Error",
            "Attendance file not found"
        )
        
        
    

    def iExit(self):

        iExit = messagebox.askyesno(
            "Face Recognition",
            "Are you sure you want to exit?"
        )

        if iExit:
            self.root.destroy()

    def help_data(self):

        messagebox.showinfo(
            "Help Desk",

            "Face Recognition Attendance System\n\n"
            "1. Add Student Details\n"
            "2. Capture Face Samples\n"
            "3. Train Dataset\n"
            "4. Train the Model\n"
            "5. Start Face Detection\n"
            "6. Attendance will be marked automatically\n\n"
            "Developed for MCA Project"
        )


# ===================== MAIN =====================

if __name__ == "__main__":

    root = Tk()

    obj = Face_Recognition_System(root)

    root.mainloop()