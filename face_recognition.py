from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import cv2
import mysql.connector
from datetime import datetime
import os
import csv


class Face_Recognition:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#f1f5f9")

        # ================= TITLE =================

        title_lbl = Label(
            self.root,
            text="FACE RECOGNITION ATTENDANCE SYSTEM",
            font=("times new roman", 28, "bold"),
            bg="#0f172a",
            fg="white",
            pady=12
        )
        title_lbl.place(x=0, y=0, width=1366, height=70)

        subtitle = Label(
            self.root,
            text="AI Based Face Detection & Automatic Attendance Management",
            font=("times new roman", 13, "bold"),
            bg="#1e293b",
            fg="lightgray"
        )
        subtitle.place(x=0, y=70, width=1366, height=30)

        # ================= MAIN FRAME =================

        main_frame = Frame(self.root, bg="#f1f5f9")
        main_frame.place(x=15, y=115, width=1335, height=620)

        # ================= LEFT IMAGE =================

        img_left = Image.open(r"C:\Users\Aastha Rathi\Downloads\face.jpg")
        img_left = img_left.resize((430, 250), Image.LANCZOS)
        self.photoimg_left = ImageTk.PhotoImage(img_left)

        left_lbl = Label(
            main_frame,
            image=self.photoimg_left,
            bd=3,
            relief=RIDGE
        )
        left_lbl.place(x=0, y=0, width=430, height=250)

        # ================= CENTER IMAGE =================

        img_center = Image.open(r"C:\Users\Aastha Rathi\Downloads\main.jpg")
        img_center = img_center.resize((430, 250), Image.LANCZOS)
        self.photoimg_center = ImageTk.PhotoImage(img_center)

        center_lbl = Label(
            main_frame,
            image=self.photoimg_center,
            bd=3,
            relief=RIDGE
        )
        center_lbl.place(x=450, y=0, width=430, height=250)

        # ================= RIGHT IMAGE =================

        img_right = Image.open(r"C:\Users\Aastha Rathi\Downloads\next.jpg")
        img_right = img_right.resize((430, 250), Image.LANCZOS)
        self.photoimg_right = ImageTk.PhotoImage(img_right)

        right_lbl = Label(
            main_frame,
            image=self.photoimg_right,
            bd=3,
            relief=RIDGE
        )
        right_lbl.place(x=900, y=0, width=430, height=250)

        # ================= BOTTOM BACKGROUND IMAGE =================

        bg_img = Image.open(r"C:\Users\Aastha Rathi\Downloads\bg.jpg")
        bg_img = bg_img.resize((1330, 320), Image.LANCZOS)
        self.photobg = ImageTk.PhotoImage(bg_img)

        bg_lbl = Label(
            main_frame,
            image=self.photobg,
            bd=3,
            relief=RIDGE
        )
        bg_lbl.place(x=0, y=280, width=1330, height=320)

        # ================= OVERLAY FRAME =================

        overlay = Frame(
            bg_lbl,
            bg="#000000"
        )
        overlay.place(x=0, y=0, width=1330, height=320)

        # ================= TEXT =================

        heading = Label(
            overlay,
            text="SMART FACE DETECTION",
            font=("times new roman", 30, "bold"),
            bg="#000000",
            fg="white"
        )
        heading.place(x=400, y=40)

        subheading = Label(
            overlay,
            text="Click Below To Start Live Face Recognition",
            font=("times new roman", 16, "bold"),
            bg="#000000",
            fg="lightgray"
        )
        subheading.place(x=430, y=95)

        # ================= BUTTON =================

        detect_btn = Button(
            overlay,
            text="START FACE DETECTOR",
            command=self.face_recog,
            font=("times new roman", 20, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            cursor="hand2",
            bd=0
        )

        detect_btn.place(x=470, y=170, width=380, height=60)

    # ================= ATTENDANCE =================

    def mark_attendance(self, i, r, n):

        file_name = "attendance.csv"

        # create file if not exists
        if not os.path.exists(file_name):
            with open(file_name, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(
                    ["ID", "Name", "Roll", "Time", "Date", "Status"]
                )

        # ===== CURRENT DATE & TIME =====

        now = datetime.now()

        current_time = now.strftime("%H:%M:%S")

        current_date = now.strftime("%d/%m/%Y")

        rows = []

        student_found = False

    # ===== READ CSV =====

        with open(file_name, "r", newline="") as f:

            reader = csv.reader(f)

            rows = list(reader)

    # ===== CHECK EXISTING ENTRY =====

        for row in rows[1:]:

        # row[0] = ID
        # row[4] = OUT Time
        # row[5] = Date

            if (
            len(row) >= 7
            and row[0] == str(i)
            and row[5] == current_date
        ):

                student_found = True

            
                if row[4] == "":

                    in_time = row[3]

                    in_hour, in_min, in_sec = map(int, in_time.split(":"))

                    current_hour, current_min, current_sec = map(
                        int,
                        current_time.split(":")
    )

                    in_total = in_hour * 3600 + in_min * 60 + in_sec

                    current_total = (
                        current_hour * 3600
                        + current_min * 60
                        + current_sec
    )

    # 60 seconds difference required

                    if current_total - in_total > 60:

                        row[4] = current_time

    # ===== IF NOT FOUND → ADD NEW ENTRY =====

        if not student_found:

            rows.append([
            i,
            n,
            r,
            current_time,
            "",
            current_date,
            "Present"
        ])

    # ===== WRITE UPDATED DATA =====

        with open(file_name, "w", newline="") as f:

            writer = csv.writer(f)

            writer.writerows(rows)

    # ================= FACE RECOGNITION =================

    def face_recog(self):
        
        recognized_ids = set()

        def draw_boundary(img, classifier, scaleFactor, minNeighbors, clf):

            gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

            features = classifier.detectMultiScale(
                gray_image,
                scaleFactor,
                minNeighbors
            )

            for (x, y, w, h) in features:

                id, predict = clf.predict(
                    gray_image[y:y+h, x:x+w]
                )

                confidence = int((100 * (1 - predict / 300)))

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Aastha123@@",
                    database="face_recognizer"
                )

                my_cursor = conn.cursor()

                my_cursor.execute(
                    "select name from student where student_id=%s",
                    (id,)
                )
                n = my_cursor.fetchone()

                my_cursor.execute(
                    "select roll from student where student_id=%s",
                    (id,)
                )
                r = my_cursor.fetchone()

                my_cursor.execute(
                    "select student_id from student where student_id=%s",
                    (id,)
                )
                i = my_cursor.fetchone()

                conn.close()

                i = str(i[0]) if i else "Unknown"
                n = str(n[0]) if n else "Unknown"
                r = str(r[0]) if r else "Unknown"

                if confidence > 77 and n!="Unknown":
                    
                    if i not in recognized_ids:

                        self.mark_attendance(i, r, n)
                        recognized_ids.add(i)

                    cv2.rectangle(
                        img,
                        (x, y),
                        (x+w, y+h),
                        (0, 255, 0),
                        3
                    )

                    cv2.putText(
                        img,
                        f"ID : {i}",
                        (x, y-65),
                        cv2.FONT_HERSHEY_COMPLEX,
                        0.8,
                        (255, 255, 255),
                        2
                    )

                    cv2.putText(
                        img,
                        f"Name : {n}",
                        (x, y-40),
                        cv2.FONT_HERSHEY_COMPLEX,
                        0.8,
                        (255, 255, 255),
                        2
                    )

                    cv2.putText(
                        img,
                        f"Roll : {r}",
                        (x, y-15),
                        cv2.FONT_HERSHEY_COMPLEX,
                        0.8,
                        (255, 255, 255),
                        2
                    )

                else:

                    cv2.rectangle(
                        img,
                        (x, y),
                        (x+w, y+h),
                        (0, 0, 255),
                        3
                    )

                    cv2.putText(
                        img,
                        "Unknown Face",
                        (x, y-10),
                        cv2.FONT_HERSHEY_COMPLEX,
                        0.8,
                        (255, 255, 255),
                        2
                    )

            return img

        # ================= CASCADE =================

        faceCascade = cv2.CascadeClassifier(
            cv2.data.haarcascades +
            "haarcascade_frontalface_default.xml"
        )

        # ================= TRAINED FILE =================

        if not os.path.exists("classifier.xml"):

            messagebox.showerror(
                "Error",
                "classifier.xml file not found.\nPlease train data first."
            )
            return

        clf = cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")

        # ================= CAMERA =================

        video_cap = cv2.VideoCapture(1)

        if not video_cap.isOpened():
            video_cap = cv2.VideoCapture(0)

        while True:

            ret, img = video_cap.read()

            if not ret:
                break

            img = draw_boundary(
                img,
                faceCascade,
                1.1,
                10,
                clf
            )

            cv2.putText(
                img,
                "Press Q To Exit",
                (20, 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0),
                2
            )

            cv2.imshow(
                "Face Recognition",
                img
            )
            key = cv2.waitKey(1) & 0xFF
 
            if key == ord("q") or key == 27 or key == 13:
                break

        video_cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":

    root = Tk()
    obj = Face_Recognition(root)
    root.mainloop()