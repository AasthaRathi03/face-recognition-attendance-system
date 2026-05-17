from tkinter import *
from tkinter import ttk, filedialog, messagebox
import csv
import os


class Attendance:
    def __init__(self, root):

        self.root = root
        self.root.geometry("1366x768+0+0")
        self.root.title("Attendance Management System")
        self.root.configure(bg="#f1f5f9")

        # ================= VARIABLES =================

        self.var_id = StringVar()
        self.var_name = StringVar()
        self.var_roll = StringVar()
        self.var_time = StringVar()
        self.var_date = StringVar()
        self.var_attendance = StringVar()

        # ================= TITLE =================

        title_lbl = Label(
            self.root,
            text="ATTENDANCE MANAGEMENT SYSTEM",
            font=("times new roman", 28, "bold"),
            bg="#0f172a",
            fg="white",
            pady=12
        )

        title_lbl.place(x=0, y=0, width=1366, height=70)

        subtitle = Label(
            self.root,
            text="Face Recognition Based Attendance Record System",
            font=("times new roman", 13, "bold"),
            bg="#1e293b",
            fg="lightgray"
        )

        subtitle.place(x=0, y=70, width=1366, height=30)

        # ================= MAIN FRAME =================

        main_frame = Frame(
            self.root,
            bg="#f1f5f9"
        )

        main_frame.place(x=15, y=120, width=1335, height=620)

        # ================= LEFT FRAME =================

        left_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Student Attendance Details",
            font=("times new roman", 14, "bold"),
            fg="#0f172a"
        )

        left_frame.place(x=0, y=0, width=450, height=610)

        # ================= HEADING =================

        heading = Label(
            left_frame,
            text="Student Information",
            font=("times new roman", 18, "bold"),
            bg="white",
            fg="#2563eb"
        )

        heading.place(x=90, y=20)

        # ================= LABELS & ENTRIES =================

        label_font = ("times new roman", 13, "bold")
        entry_font = ("times new roman", 12)

        # Student ID

        id_label = Label(
            left_frame,
            text="Student ID:",
            font=label_font,
            bg="white"
        )

        id_label.place(x=20, y=90)

        id_entry = ttk.Entry(
            left_frame,
            textvariable=self.var_id,
            width=24,
            font=entry_font
        )

        id_entry.place(x=170, y=92)

        # Name

        name_label = Label(
            left_frame,
            text="Name:",
            font=label_font,
            bg="white"
        )

        name_label.place(x=20, y=145)

        name_entry = ttk.Entry(
            left_frame,
            textvariable=self.var_name,
            width=24,
            font=entry_font
        )

        name_entry.place(x=170, y=147)

        # Roll

        roll_label = Label(
            left_frame,
            text="Roll No:",
            font=label_font,
            bg="white"
        )

        roll_label.place(x=20, y=200)

        roll_entry = ttk.Entry(
            left_frame,
            textvariable=self.var_roll,
            width=24,
            font=entry_font
        )

        roll_entry.place(x=170, y=202)

        # Time

        time_label = Label(
            left_frame,
            text="Time:",
            font=label_font,
            bg="white"
        )

        time_label.place(x=20, y=255)

        time_entry = ttk.Entry(
            left_frame,
            textvariable=self.var_time,
            width=24,
            font=entry_font
        )

        time_entry.place(x=170, y=257)

        # Date

        date_label = Label(
            left_frame,
            text="Date:",
            font=label_font,
            bg="white"
        )

        date_label.place(x=20, y=310)

        date_entry = ttk.Entry(
            left_frame,
            textvariable=self.var_date,
            width=24,
            font=entry_font
        )

        date_entry.place(x=170, y=312)

        # Status

        attendance_label = Label(
            left_frame,
            text="Attendance:",
            font=label_font,
            bg="white"
        )

        attendance_label.place(x=20, y=365)

        attendance_combo = ttk.Combobox(
            left_frame,
            textvariable=self.var_attendance,
            font=entry_font,
            width=22,
            state="readonly"
        )

        attendance_combo["values"] = (
            "Present",
            "Absent"
        )

        attendance_combo.current(0)

        attendance_combo.place(x=170, y=367)

        # ================= BUTTON FRAME =================

        btn_frame = Frame(
            left_frame,
            bd=2,
            relief=RIDGE,
            bg="white"
        )

        btn_frame.place(x=15, y=470, width=410, height=90)

        btn_color = "#2563eb"

        # Import Button

        import_btn = Button(
            btn_frame,
            text="Import CSV",
            command=self.import_csv,
            width=18,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
            bd=0
        )

        import_btn.grid(row=0, column=0, padx=10, pady=12)

        # Export Button

        export_btn = Button(
            btn_frame,
            text="Export CSV",
            command=self.export_csv,
            width=18,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
            bd=0
        )

        export_btn.grid(row=0, column=1, padx=10, pady=12)

        # Update Button

        update_btn = Button(
            btn_frame,
            text="Update",
            command=self.update_data,
            width=18,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
            bd=0
        )

        update_btn.grid(row=1, column=0, padx=10, pady=8)

        # Reset Button

        reset_btn = Button(
            btn_frame,
            text="Reset",
            command=self.reset_data,
            width=18,
            font=("times new roman", 12, "bold"),
            bg=btn_color,
            fg="white",
            cursor="hand2",
            bd=0
        )

        reset_btn.grid(row=1, column=1, padx=10, pady=8)

        # ================= RIGHT FRAME =================

        right_frame = LabelFrame(
            main_frame,
            bd=2,
            bg="white",
            relief=RIDGE,
            text="Attendance Details",
            font=("times new roman", 14, "bold"),
            fg="#0f172a"
        )

        right_frame.place(x=470, y=0, width=860, height=610)

        # ================= TABLE FRAME =================

        table_frame = Frame(
            right_frame,
            bd=2,
            relief=RIDGE,
            bg="white"
        )

        table_frame.place(x=10, y=10, width=835, height=580)

        # ================= SCROLLBARS =================

        scroll_x = ttk.Scrollbar(
            table_frame,
            orient=HORIZONTAL
        )

        scroll_y = ttk.Scrollbar(
            table_frame,
            orient=VERTICAL
        )

        # ================= TREEVIEW =================

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=(
                "id",
                "name",
                "roll",
                "in_time",
                "out_time",
                "date",
                "status"
            ),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        # ================= HEADINGS =================

        self.attendance_table.heading("id", text="Student ID")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("roll", text="Roll No")
        self.attendance_table.heading("in_time", text="In Time")
        self.attendance_table.heading("out_time", text="Out Time")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("status", text="Attendance")

        self.attendance_table["show"] = "headings"

        # ================= COLUMNS =================

        self.attendance_table.column("id", width=120)
        self.attendance_table.column("name", width=180)
        self.attendance_table.column("roll", width=120)
        self.attendance_table.column("in_time", width=120)
        self.attendance_table.column("out_time", width=120)
        self.attendance_table.column("date", width=140)
        self.attendance_table.column("status", width=120)

        self.attendance_table.pack(fill=BOTH, expand=1)

        self.attendance_table.bind(
            "<ButtonRelease>",
            self.get_cursor
        )

        # ================= LOAD CSV DATA =================

        self.load_default_data()

    # ================= FETCH DATA =================

    def fetch_data(self, rows):

        self.attendance_table.delete(
            *self.attendance_table.get_children()
        )

        for row in rows:
            self.attendance_table.insert(
                "",
                END,
                values=row
            )

    # ================= IMPORT CSV =================

    def import_csv(self):

        fln = filedialog.askopenfilename(
            initialdir=os.getcwd(),
            title="Open CSV",
            filetypes=(("CSV File", "*.csv"),),
            parent=self.root
        )

        if fln == "":
            return

        try:

            with open(
                fln,
                newline="",
                encoding="utf-8"
            ) as myfile:

                csvread = csv.reader(myfile)

                data = []

                for row in csvread:

                    if len(row) > 0:
                        data.append(row)

                self.fetch_data(data)

        except Exception as e:

            messagebox.showerror(
                "Error",
                f"Error loading file:\n{str(e)}"
            )

    # ================= EXPORT CSV =================

    def export_csv(self):

        try:

            if len(
                self.attendance_table.get_children()
            ) == 0:

                messagebox.showerror(
                    "Error",
                    "No data found"
                )

                return

            fln = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=(("CSV File", "*.csv"),),
                parent=self.root
            )

            if fln == "":
                return

            with open(
                fln,
                mode="w",
                newline=""
            ) as myfile:

                exp_write = csv.writer(myfile)

                for row_id in self.attendance_table.get_children():

                    row = self.attendance_table.item(
                        row_id
                    )["values"]

                    exp_write.writerow(row)

            messagebox.showinfo(
                "Success",
                "Data Exported Successfully"
            )

        except Exception as es:

            messagebox.showerror(
                "Error",
                f"Due To:\n{str(es)}"
            )

    # ================= GET CURSOR =================

    def get_cursor(self, event=""):

        cursor_row = self.attendance_table.focus()

        content = self.attendance_table.item(
            cursor_row
        )

        row = content["values"]

        if row:

            self.var_id.set(row[0])
            self.var_name.set(row[1])
            self.var_roll.set(row[2])
            self.var_time.set(row[3])
            
            self.var_date.set(row[5])
            self.var_attendance.set(row[6])

    # ================= UPDATE =================

    def update_data(self):

        selected = self.attendance_table.focus()

        self.attendance_table.item(
            selected,
            values=(
                self.var_id.get(),
                self.var_name.get(),
                self.var_roll.get(),
                self.var_time.get(),
                "",
               self.var_date.get(),
                self.var_attendance.get()
            )
        )

        messagebox.showinfo(
            "Success",
            "Record Updated Successfully"
        )

    # ================= RESET =================

    def reset_data(self):

        self.var_id.set("")
        self.var_name.set("")
        self.var_roll.set("")
        self.var_time.set("")
        self.var_date.set("")
        self.var_attendance.set("Present")

    # ================= LOAD CSV =================

    def load_default_data(self):

        if os.path.exists("attendance.csv"):

            with open(
                "attendance.csv",
                "r",
                newline=""
            ) as f:

                reader = csv.reader(f)

                data = []

                next(reader, None)

                for row in reader:

                    if len(row) > 0:
                        data.append(row)

                self.fetch_data(data)


# ================= MAIN =================

if __name__ == "__main__":

    root = Tk()

    obj = Attendance(root)

    root.mainloop()