from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
import cv2
import os


class Student:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Face Recognition System")
        self.root.configure(bg="#f0f2f5")

        # ================= VARIABLES =================

        self.var_dep = StringVar()
        self.var_course = StringVar()
        self.var_year = StringVar()
        self.var_semester = StringVar()
        self.var_std_id = StringVar()
        self.var_std_name = StringVar()
        self.var_div = StringVar()
        self.var_roll = StringVar()
        self.var_gender = StringVar()
        self.var_dob = StringVar()
        self.var_email = StringVar()
        self.var_phone = StringVar()
        self.var_address = StringVar()
        self.var_teacher = StringVar()

        # ================= TITLE =================

        title_lbl = Label(
            self.root,
            text="STUDENT MANAGEMENT SYSTEM SOFTWARE",
            font=("times new roman", 30, "bold"),
            bg="#0f172a",
            fg="white",
            pady=15,
        )
        title_lbl.place(x=0, y=0, width=1366, height=80)

        subtitle = Label(
            self.root,
            text="Face Recognition Based Attendance & Student Management System",
            font=("times new roman", 14, "bold"),
            bg="#1e293b",
            fg="lightgray",
        )
        subtitle.place(x=0, y=80, width=1366, height=35)

        # ================= MAIN FRAME =================

        main_frame = Frame(self.root, bd=0, bg="#f0f2f5")
        main_frame.place(x=10, y=125, width=1345, height=620)

        # ================= LEFT FRAME =================

        Left_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Details",
            font=("times new roman", 14, "bold"),
            fg="#0f172a",
        )
        Left_frame.place(x=0, y=0, width=700, height=610)

        # ================= CURRENT COURSE =================

        current_course_frame = LabelFrame(
            Left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Current Course Information",
            font=("times new roman", 12, "bold"),
            fg="#2563eb",
        )
        current_course_frame.place(x=10, y=10, width=675, height=110)

        # Department

        dep_label = Label(
            current_course_frame,
            text="Department",
            font=("times new roman", 12, "bold"),
            bg="white",
        )
        dep_label.grid(row=0, column=0, padx=10, pady=10, sticky=W)

        dep_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_dep,
            font=("times new roman", 11, "bold"),
            width=18,
            state="readonly",
        )

        dep_combo["values"] = (
            "Select Department",
            "Computer Science",
            "IT",
            "Maths",
            "Physics",
        )

        dep_combo.current(0)
        dep_combo.grid(row=0, column=1, padx=5, pady=10)

        # Course

        course_label = Label(
            current_course_frame,
            text="Course",
            font=("times new roman", 12, "bold"),
            bg="white",
        )
        course_label.grid(row=0, column=2, padx=10, pady=10, sticky=W)

        course_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_course,
            font=("times new roman", 11, "bold"),
            width=18,
            state="readonly",
        )

        course_combo["values"] = (
            "Select Course",
            "MCA",
            "BTech",
            "Maths",
            "Physics",
        )

        course_combo.current(0)
        course_combo.grid(row=0, column=3, padx=5, pady=10)

        # Year

        year_label = Label(
            current_course_frame,
            text="Year",
            font=("times new roman", 12, "bold"),
            bg="white",
        )
        year_label.grid(row=1, column=0, padx=10, pady=10, sticky=W)

        year_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_year,
            font=("times new roman", 11, "bold"),
            width=18,
            state="readonly",
        )

        year_combo["values"] = (
            "Select Year",
            "2022-23",
            "2023-24",
            "2024-25",
            "2025-26",
        )

        year_combo.current(0)
        year_combo.grid(row=1, column=1, padx=5, pady=10)

        # Semester

        semester_label = Label(
            current_course_frame,
            text="Semester",
            font=("times new roman", 12, "bold"),
            bg="white",
        )
        semester_label.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        semester_combo = ttk.Combobox(
            current_course_frame,
            textvariable=self.var_semester,
            font=("times new roman", 11, "bold"),
            width=18,
            state="readonly",
        )

        semester_combo["values"] = (
            "Select Semester",
            "Semester 1",
            "Semester 2",
            "Semester 3",
            "Semester 4",
        )

        semester_combo.current(0)
        semester_combo.grid(row=1, column=3, padx=5, pady=10)

        # ================= CLASS STUDENT INFO =================

        class_Student_frame = LabelFrame(
            Left_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Class Student Information",
            font=("times new roman", 12, "bold"),
            fg="#dc2626",
        )
        class_Student_frame.place(x=3, y=150, width=700, height=430)

        # Student ID

        StudentId_label = Label(
            class_Student_frame,
            text="Student ID:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        StudentId_label.grid(row=0, column=0, padx=10, pady=10, sticky=W)

        studentID_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_std_id,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        studentID_entry.grid(row=0, column=1, padx=10, pady=10)

        # Student Name

        StudentName_label = Label(
            class_Student_frame,
            text="Student Name:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        StudentName_label.grid(row=0, column=2, padx=10, pady=10, sticky=W)

        studentName_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_std_name,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        studentName_entry.grid(row=0, column=3, padx=10, pady=10)

        # Division

        div_label = Label(
            class_Student_frame,
            text="Class Division:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        div_label.grid(row=1, column=0, padx=10, pady=10, sticky=W)

        div_combo = ttk.Combobox(
            class_Student_frame,
            textvariable=self.var_div,
            font=("times new roman", 11, "bold"),
            width=20,
            state="readonly",
        )

        div_combo["values"] = ("Select Division", "A", "B", "C")
        div_combo.current(0)
        div_combo.grid(row=1, column=1, padx=10, pady=10)

        # Roll Number

        roll_no_label = Label(
            class_Student_frame,
            text="Roll Number:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        roll_no_label.grid(row=1, column=2, padx=10, pady=10, sticky=W)

        roll_no_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_roll,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        roll_no_entry.grid(row=1, column=3, padx=10, pady=10)

        # Gender

        gender_label = Label(
            class_Student_frame,
            text="Gender:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        gender_label.grid(row=2, column=0, padx=10, pady=10, sticky=W)

        gender_combo = ttk.Combobox(
            class_Student_frame,
            textvariable=self.var_gender,
            font=("times new roman", 11, "bold"),
            width=20,
            state="readonly",
        )

        gender_combo["values"] = ("Select Gender", "Male", "Female", "Other")
        gender_combo.current(0)
        gender_combo.grid(row=2, column=1, padx=10, pady=10)

        # DOB

        dob_label = Label(
            class_Student_frame,
            text="DOB:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        dob_label.grid(row=2, column=2, padx=10, pady=10, sticky=W)

        dob_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_dob,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        dob_entry.grid(row=2, column=3, padx=10, pady=10)

        # Email

        Email_label = Label(
            class_Student_frame,
            text="Email:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        Email_label.grid(row=3, column=0, padx=10, pady=10, sticky=W)

        Email_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_email,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        Email_entry.grid(row=3, column=1, padx=10, pady=10)

        # Phone

        Phone_label = Label(
            class_Student_frame,
            text="Phone No:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        Phone_label.grid(row=3, column=2, padx=10, pady=10, sticky=W)

        Phone_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_phone,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        Phone_entry.grid(row=3, column=3, padx=10, pady=10)

        # Address

        address_label = Label(
            class_Student_frame,
            text="Address:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        address_label.grid(row=4, column=0, padx=10, pady=10, sticky=W)

        address_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_address,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        address_entry.grid(row=4, column=1, padx=10, pady=10)

        # Teacher

        teacher_label = Label(
            class_Student_frame,
            text="Teacher Name:",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        teacher_label.grid(row=4, column=2, padx=10, pady=10, sticky=W)

        teacher_entry = ttk.Entry(
            class_Student_frame,
            textvariable=self.var_teacher,
            width=22,
            font=("times new roman", 11, "bold"),
        )

        teacher_entry.grid(row=4, column=3, padx=10, pady=10)

        # ================= RADIO BUTTONS =================

        self.var_radio1 = StringVar()

        radiobtn1 = Radiobutton(
            class_Student_frame,
            text="Take Photo Sample",
            variable=self.var_radio1,
            value="Yes",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        radiobtn1.grid(row=5, column=0, padx=10, pady=5, sticky=W)

        radiobtn2 = Radiobutton(
            class_Student_frame,
            text="No Photo Sample",
            variable=self.var_radio1,
            value="No",
            font=("times new roman", 12, "bold"),
            bg="white",
        )

        radiobtn2.grid(row=5, column=1, padx=10, pady=5, sticky=W)

        # ================= BUTTON FRAME =================

        btn_color = "#2563eb"

        btn_frame = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame.place(x=10, y=455, width=675, height=40)

        save_btn = Button(
            btn_frame,
            text="Save",
            command=self.add_data,
            width=16,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        save_btn.grid(row=0, column=0)

        update_btn = Button(
            btn_frame,
            text="Update",
            command=self.update_data,
            width=16,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        update_btn.grid(row=0, column=1)

        delete_btn = Button(
            btn_frame,
            text="Delete",
            command=self.delete_data,
            width=16,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        delete_btn.grid(row=0, column=2)

        reset_btn = Button(
            btn_frame,
            text="Reset",
            command=self.reset_data,
            width=16,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        reset_btn.grid(row=0, column=3)

        # ================= SECOND BUTTON FRAME =================

        btn_frame1 = Frame(Left_frame, bd=2, relief=RIDGE, bg="white")
        btn_frame1.place(x=10, y=505, width=675, height=40)

        take_photo_btn = Button(
            btn_frame1,
            text="Take Photo Sample",
            command=self.generate_dataset,
            width=33,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        take_photo_btn.grid(row=0, column=0)

        update_photo_btn = Button(
            btn_frame1,
            text="Update Photo Sample",
            command=self.generate_dataset,
            width=33,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        update_photo_btn.grid(row=0, column=1)

        # ================= RIGHT FRAME =================

        Right_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Details",
            font=("times new roman", 14, "bold"),
            fg="#0f172a",
        )

        Right_frame.place(x=710, y=0, width=625, height=610)

        # ================= SEARCH FRAME =================

        search_frame = LabelFrame(
            Right_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Search System",
            font=("times new roman", 12, "bold"),
        )

        search_frame.place(x=5, y=10, width=610, height=70)

        search_label = Label(
            search_frame,
            text="Search By:",
            font=("times new roman", 14, "bold"),
            bg="#dc2626",
            fg="white",
        )

        search_label.grid(row=0, column=0, padx=5, pady=10)

        search_combo = ttk.Combobox(
            search_frame,
            font=("times new roman", 11, "bold"),
            width=15,
            state="readonly",
        )

        search_combo["values"] = ("Select", "Roll No", "Phone No")
        search_combo.current(0)
        search_combo.grid(row=0, column=1, padx=5)

        search_entry = ttk.Entry(
            search_frame,
            width=18,
            font=("times new roman", 11, "bold"),
        )

        search_entry.grid(row=0, column=2, padx=5)

        search_btn = Button(
            search_frame,
            text="Search",
            width=10,
            font=("times new roman", 11, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        search_btn.grid(row=0, column=3, padx=5)

        showAll_btn = Button(
            search_frame,
            text="Show All",
            width=10,
            font=("times new roman", 11, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
        )

        showAll_btn.grid(row=0, column=4, padx=5)

        # ================= TABLE FRAME =================

        table_frame = Frame(Right_frame, bd=2, relief=RIDGE, bg="white")
        table_frame.place(x=5, y=90, width=610, height=500)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.student_table = ttk.Treeview(
            table_frame,
            columns=(
                "dep",
                "course",
                "year",
                "sem",
                "id",
                "name",
                "roll",
                "gender",
                "div",
                "dob",
                "email",
                "phone",
                "address",
                "teacher",
                "photo",
            ),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set,
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("dep", text="Department")
        self.student_table.heading("course", text="Course")
        self.student_table.heading("year", text="Year")
        self.student_table.heading("sem", text="Semester")
        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("roll", text="Roll")
        self.student_table.heading("gender", text="Gender")
        self.student_table.heading("div", text="Division")
        self.student_table.heading("dob", text="DOB")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("phone", text="Phone")
        self.student_table.heading("address", text="Address")
        self.student_table.heading("teacher", text="Teacher")
        self.student_table.heading("photo", text="Photo")

        self.student_table["show"] = "headings"

        self.student_table.column("dep", width=100)
        self.student_table.column("course", width=100)
        self.student_table.column("year", width=100)
        self.student_table.column("sem", width=100)
        self.student_table.column("id", width=100)
        self.student_table.column("name", width=120)
        self.student_table.column("roll", width=100)
        self.student_table.column("gender", width=100)
        self.student_table.column("div", width=100)
        self.student_table.column("dob", width=100)
        self.student_table.column("email", width=120)
        self.student_table.column("phone", width=120)
        self.student_table.column("address", width=120)
        self.student_table.column("teacher", width=120)
        self.student_table.column("photo", width=150)

        self.student_table.pack(fill=BOTH, expand=1)

        self.student_table.bind("<ButtonRelease>", self.get_cursor)

        self.fetch_data()

    # ================= ADD DATA =================

    def add_data(self):

        if (
            self.var_dep.get() == "Select Department"
            or self.var_std_name.get() == ""
            or self.var_std_id.get() == ""
        ):

            messagebox.showerror(
                "Error",
                "All Fields are required",
                parent=self.root,
            )

        else:

            try:

                conn = mysql.connector.connect(
                    host="localhost",
                    username="root",
                    password="Aastha123@@",
                    database="face_recognizer",
                )

                my_cursor = conn.cursor()

                my_cursor.execute(
                    "insert into student values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (
                        self.var_dep.get(),
                        self.var_course.get(),
                        self.var_year.get(),
                        self.var_semester.get(),
                        self.var_std_id.get(),
                        self.var_std_name.get(),
                        self.var_div.get(),
                        self.var_roll.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_email.get(),
                        self.var_phone.get(),
                        self.var_address.get(),
                        self.var_teacher.get(),
                        self.var_radio1.get(),
                    ),
                )

                conn.commit()
                self.fetch_data()
                conn.close()

                messagebox.showinfo(
                    "Success",
                    "Student details added successfully",
                    parent=self.root,
                )

            except Exception as es:

                messagebox.showerror(
                    "Error",
                    f"Due To : {str(es)}",
                    parent=self.root,
                )

    # ================= FETCH DATA =================

    def fetch_data(self):

        conn = mysql.connector.connect(
            host="localhost",
            username="root",
            password="Aastha123@@",
            database="face_recognizer",
        )

        my_cursor = conn.cursor()
        my_cursor.execute("select * from student")

        data = my_cursor.fetchall()

        if len(data) != 0:

            self.student_table.delete(*self.student_table.get_children())

            for row in data:
                self.student_table.insert("", END, values=row)

            conn.commit()

        conn.close()

    # ================= GET CURSOR =================

    def get_cursor(self, event=""):

        cursor_focus = self.student_table.focus()
        content = self.student_table.item(cursor_focus)

        data = content["values"]

        self.var_dep.set(data[0])
        self.var_course.set(data[1])
        self.var_year.set(data[2])
        self.var_semester.set(data[3])
        self.var_std_id.set(data[4])
        self.var_std_name.set(data[5])
        self.var_div.set(data[6])
        self.var_roll.set(data[7])
        self.var_gender.set(data[8])
        self.var_dob.set(data[9])
        self.var_email.set(data[10])
        self.var_phone.set(data[11])
        self.var_address.set(data[12])
        self.var_teacher.set(data[13])
        self.var_radio1.set(data[14])

    # ================= UPDATE =================

    def update_data(self):

        if (
            self.var_dep.get() == "Select Department"
            or self.var_std_name.get() == ""
            or self.var_std_id.get() == ""
        ):

            messagebox.showerror(
                "Error",
                "All fields are required",
                parent=self.root,
            )

        else:

            try:

                update = messagebox.askyesno(
                    "Update",
                    "Do you want to update this student details?",
                    parent=self.root,
                )

                if update > 0:

                    conn = mysql.connector.connect(
                        host="localhost",
                        username="root",
                        password="Aastha123@@",
                        database="face_recognizer",
                    )

                    my_cursor = conn.cursor()

                    my_cursor.execute(
                        """
                        update student set
                        department=%s,
                        course=%s,
                        year=%s,
                        semester=%s,
                        name=%s,
                        division=%s,
                        roll=%s,
                        gender=%s,
                        dob=%s,
                        email=%s,
                        phone=%s,
                        address=%s,
                        teacher=%s,
                        photo_sample=%s
                        where student_id=%s
                        """,
                        (
                            self.var_dep.get(),
                            self.var_course.get(),
                            self.var_year.get(),
                            self.var_semester.get(),
                            self.var_std_name.get(),
                            self.var_div.get(),
                            self.var_roll.get(),
                            self.var_gender.get(),
                            self.var_dob.get(),
                            self.var_email.get(),
                            self.var_phone.get(),
                            self.var_address.get(),
                            self.var_teacher.get(),
                            self.var_radio1.get(),
                            self.var_std_id.get(),
                        ),
                    )

                    conn.commit()
                    self.fetch_data()
                    conn.close()

                    messagebox.showinfo(
                        "Success",
                        "Student details updated successfully",
                        parent=self.root,
                    )

            except Exception as es:

                messagebox.showerror(
                    "Error",
                    f"Due To : {str(es)}",
                    parent=self.root,
                )

    # ================= DELETE =================

    def delete_data(self):

        if self.var_std_id.get() == "":

            messagebox.showerror(
                "Error",
                "Student ID required",
                parent=self.root,
            )

        else:

            try:

                delete = messagebox.askyesno(
                    "Delete",
                    "Do you want to delete this student details?",
                    parent=self.root,
                )

                if delete > 0:

                    conn = mysql.connector.connect(
                        host="localhost",
                        username="root",
                        password="Aastha123@@",
                        database="face_recognizer",
                    )

                    my_cursor = conn.cursor()

                    sql = "delete from student where student_id=%s"
                    val = (self.var_std_id.get(),)

                    my_cursor.execute(sql, val)

                    conn.commit()
                    self.fetch_data()
                    conn.close()

                    messagebox.showinfo(
                        "Delete",
                        "Successfully deleted",
                        parent=self.root,
                    )

            except Exception as es:

                messagebox.showerror(
                    "Error",
                    f"Due To : {str(es)}",
                    parent=self.root,
                )

    # ================= RESET =================

    def reset_data(self):

        self.var_dep.set("Select Department")
        self.var_course.set("Select Course")
        self.var_year.set("Select Year")
        self.var_semester.set("Select Semester")
        self.var_std_id.set("")
        self.var_std_name.set("")
        self.var_div.set("Select Division")
        self.var_roll.set("")
        self.var_gender.set("Select Gender")
        self.var_dob.set("")
        self.var_email.set("")
        self.var_phone.set("")
        self.var_address.set("")
        self.var_teacher.set("")
        self.var_radio1.set("")

    # ================= GENERATE DATASET =================

    def generate_dataset(self):

        if (
            self.var_dep.get() == "Select Department"
            or self.var_std_name.get() == ""
            or self.var_std_id.get() == ""
        ):

            messagebox.showerror(
                "Error",
                "All fields are required",
                parent=self.root,
            )

            return

        try:

            conn = mysql.connector.connect(
                host="localhost",
                username="root",
                password="Aastha123@@",
                database="face_recognizer",
            )

            my_cursor = conn.cursor()

            my_cursor.execute(
                """
                update student set
                department=%s,
                course=%s,
                year=%s,
                semester=%s,
                name=%s,
                division=%s,
                roll=%s,
                gender=%s,
                dob=%s,
                email=%s,
                phone=%s,
                address=%s,
                teacher=%s,
                photo_sample=%s
                where student_id=%s
                """,
                (
                    self.var_dep.get(),
                    self.var_course.get(),
                    self.var_year.get(),
                    self.var_semester.get(),
                    self.var_std_name.get(),
                    self.var_div.get(),
                    self.var_roll.get(),
                    self.var_gender.get(),
                    self.var_dob.get(),
                    self.var_email.get(),
                    self.var_phone.get(),
                    self.var_address.get(),
                    self.var_teacher.get(),
                    "Yes",
                    self.var_std_id.get(),
                ),
            )

            conn.commit()
            self.fetch_data()
            conn.close()

            face_classifier = cv2.CascadeClassifier(
                cv2.data.haarcascades +
                "haarcascade_frontalface_default.xml"
            )

            def face_cropped(img):

                gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

                faces = face_classifier.detectMultiScale(
                    gray,
                    1.3,
                    5
                )

                for (x, y, w, h) in faces:
                    return img[y:y+h, x:x+w]

                return None

            cap = cv2.VideoCapture(1)

            img_id = 0

            while True:

                ret, my_frame = cap.read()

                if not ret:
                    break

                face = face_cropped(my_frame)

                if face is not None:

                    img_id += 1

                    face = cv2.resize(face, (450, 450))
                    face = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

                    file_name_path = (
                        "data/user."
                        + str(self.var_std_id.get())
                        + "."
                        + str(img_id)
                        + ".jpg"
                    )

                    cv2.imwrite(file_name_path, face)

                    cv2.putText(
                        face,
                        str(img_id),
                        (50, 50),
                        cv2.FONT_HERSHEY_COMPLEX,
                        2,
                        (0, 255, 0),
                        2,
                    )

                    cv2.imshow("Cropped Face", face)

                if cv2.waitKey(1) == 13 or int(img_id) == 50:
                    break

            cap.release()
            cv2.destroyAllWindows()

            messagebox.showinfo(
                "Result",
                "Generating dataset completed!",
                parent=self.root,
            )

        except Exception as es:

            messagebox.showerror(
                "Error",
                f"Due To : {str(es)}",
                parent=self.root,
            )


if __name__ == "__main__":

    root = Tk()
    obj = Student(root)
    root.mainloop()