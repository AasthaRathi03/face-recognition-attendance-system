from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import os
import numpy as np


class Train:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#e9edf5")

        # ================= HEADER =================

        header = Frame(self.root, bg="#0f172a")
        header.place(x=0, y=0, width=1366, height=110)

        title_lbl = Label(
            header,
            text="TRAIN DATA SET",
            font=("times new roman", 32, "bold"),
            bg="#0f172a",
            fg="white"
        )

        title_lbl.pack(pady=(15, 0))

        subtitle = Label(
            header,
            text="Face Recognition Training Module",
            font=("times new roman", 15, "bold"),
            bg="#0f172a",
            fg="#cbd5e1"
        )

        subtitle.pack()

        # ================= MAIN FRAME =================

        main_frame = Frame(
            self.root,
            bg="white",
            bd=2,
            relief=RIDGE
        )

        main_frame.place(x=25, y=130, width=1315, height=600)

        # ================= TOP IMAGE SECTION =================

        img_frame = Frame(main_frame, bg="white")
        img_frame.place(x=20, y=20, width=1270, height=240)

        # ===== IMAGE 1 =====

        img1 = Image.open(r"C:\Users\Aastha Rathi\Downloads\train1.jpg")
        img1 = img1.resize((400, 220), Image.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        lbl1 = Label(
            img_frame,
            image=self.photoimg1,
            bd=3,
            relief=RIDGE
        )

        lbl1.place(x=0, y=0, width=400, height=220)

        # ===== IMAGE 2 =====

        img2 = Image.open(r"C:\Users\Aastha Rathi\Downloads\train2.jpg")
        img2 = img2.resize((400, 220), Image.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        lbl2 = Label(
            img_frame,
            image=self.photoimg2,
            bd=3,
            relief=RIDGE
        )

        lbl2.place(x=435, y=0, width=400, height=220)

        # ===== IMAGE 3 =====

        img3 = Image.open(r"C:\Users\Aastha Rathi\Downloads\train3.jpg")
        img3 = img3.resize((400, 220), Image.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        lbl3 = Label(
            img_frame,
            image=self.photoimg3,
            bd=3,
            relief=RIDGE
        )

        lbl3.place(x=870, y=0, width=400, height=220)

        # ================= CENTER CONTENT =================

        center_frame = Frame(
            main_frame,
            bg="#f8fafc",
            bd=2,
            relief=RIDGE
        )

        center_frame.place(x=180, y=290, width=950, height=230)

        info_lbl = Label(
            center_frame,
            text="Train the dataset to recognize and identify student faces accurately.",
            font=("times new roman", 18, "bold"),
            bg="#f8fafc",
            fg="#0f172a"
        )

        info_lbl.pack(pady=(35, 10))

        info2_lbl = Label(
            center_frame,
            text="Click the button below to start training the face recognition model.",
            font=("times new roman", 14),
            bg="#f8fafc",
            fg="#475569"
        )

        info2_lbl.pack()

        # ================= TRAIN BUTTON =================

        train_btn = Button(
            center_frame,
            text="TRAIN DATA",
            command=self.train_classifier,
            font=("times new roman", 20, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            cursor="hand2",
            bd=0
        )

        train_btn.place(x=300, y=130, width=350, height=55)

        # ================= FOOTER =================

        footer = Label(
            self.root,
            text="Face Recognition Attendance System",
            font=("times new roman", 11, "bold"),
            bg="#0f172a",
            fg="lightgray"
        )

        footer.place(x=0, y=740, width=1366, height=28)

    # ================= TRAIN CLASSIFIER =================

    def train_classifier(self):

        if not os.path.exists("data") or len(os.listdir("data")) == 0:

            messagebox.showerror(
                "Error",
                "No images found in data folder"
            )

            return

        data_dir = "data"

        path = [
            os.path.join(data_dir, file)
            for file in os.listdir(data_dir)
            if file.endswith(".jpg")
        ]

        faces = []
        ids = []

        for image in path:

            img = Image.open(image).convert('L')

            img = img.resize((450, 450))

            imageNp = np.array(img, 'uint8')

            id = int(os.path.split(image)[1].split('.')[1])

            faces.append(imageNp)

            ids.append(id)

            cv2.imshow("Training", imageNp)

            cv2.waitKey(1)

        ids = np.array(ids)

        # ================= TRAIN MODEL =================

        clf = cv2.face.LBPHFaceRecognizer_create()

        clf.train(faces, ids)

        clf.write("classifier.xml")

        cv2.destroyAllWindows()

        messagebox.showinfo(
            "Result",
            "Training datasets completed successfully!"
        )


if __name__ == "__main__":

    root = Tk()

    obj = Train(root)

    root.mainloop()