import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime


# ==========================================
# DATABASE MANAGEMENT
# ==========================================

class MeetingDatabase:

    def __init__(self):
        self.conn = sqlite3.connect("meetings.db")
        self.cursor = self.conn.cursor()
        self.create_table()

    def create_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS meetings (
                meeting_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                organizer TEXT NOT NULL,
                meeting_date TEXT NOT NULL,
                meeting_time TEXT NOT NULL,
                location TEXT NOT NULL,
                description TEXT,
                status TEXT NOT NULL DEFAULT 'Scheduled'
            )
        """)
        self.conn.commit()

    def insert(self, data):
        self.cursor.execute("""
            INSERT INTO meetings (
                title, organizer, meeting_date,
                meeting_time, location,
                description, status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, data)

        self.conn.commit()

    def fetch_all(self):
        self.cursor.execute("""
            SELECT * FROM meetings
            ORDER BY meeting_date, meeting_time
        """)
        return self.cursor.fetchall()

    def update(self, meeting_id, data):
        self.cursor.execute("""
            UPDATE meetings
            SET title = ?,
                organizer = ?,
                meeting_date = ?,
                meeting_time = ?,
                location = ?,
                description = ?,
                status = ?
            WHERE meeting_id = ?
        """, (*data, meeting_id))

        self.conn.commit()

    def delete(self, meeting_id):
        self.cursor.execute("""
            DELETE FROM meetings
            WHERE meeting_id = ?
        """, (meeting_id,))

        self.conn.commit()

    def search(self, keyword):
        keyword = f"%{keyword}%"

        self.cursor.execute("""
            SELECT * FROM meetings
            WHERE title LIKE ?
            OR organizer LIKE ?
            OR location LIKE ?
            OR status LIKE ?
            ORDER BY meeting_date, meeting_time
        """, (keyword, keyword, keyword, keyword))

        return self.cursor.fetchall()

    def statistics(self):
        self.cursor.execute("""
            SELECT
                COUNT(*),
                COUNT(CASE WHEN status = 'Scheduled'
                      THEN 1 END),
                COUNT(CASE WHEN status = 'Completed'
                      THEN 1 END),
                COUNT(CASE WHEN status = 'Cancelled'
                      THEN 1 END)
            FROM meetings
        """)

        return self.cursor.fetchone()

    def close(self):
        self.conn.close()


# ==========================================
# GRAPHICAL USER INTERFACE
# ==========================================

class MeetingManagementSystem:

    def __init__(self, root):

        self.root = root
        self.root.title("Meeting Management System")
        self.root.geometry("1250x750")
        self.root.minsize(1000, 650)
        self.root.configure(bg="#F1F5F9")

        self.db = MeetingDatabase()
        self.selected_id = None

        # Variables
        self.title_var = tk.StringVar()
        self.organizer_var = tk.StringVar()
        self.date_var = tk.StringVar()
        self.time_var = tk.StringVar()
        self.location_var = tk.StringVar()
        self.status_var = tk.StringVar(value="Scheduled")
        self.search_var = tk.StringVar()

        self.date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.time_var.set("09:00")

        self.create_styles()
        self.create_header()
        self.create_dashboard()
        self.create_form()
        self.create_table()

        self.display_meetings()

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)


    # ======================================
    # APPLICATION STYLES
    # ======================================

    def create_styles(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#1E293B",
            rowheight=32,
            font=("Segoe UI", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#1E293B",
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

        style.map(
            "Treeview",
            background=[("selected", "#2563EB")]
        )


    # ======================================
    # HEADER
    # ======================================

    def create_header(self):

        header = tk.Frame(
            self.root,
            bg="#0F172A",
            height=85
        )

        header.pack(fill="x")

        tk.Label(
            header,
            text="Meeting Management System",
            font=("Segoe UI", 25, "bold"),
            bg="#0F172A",
            fg="white"
        ).pack(pady=(12, 0))

        tk.Label(
            header,
            text="Organize, Schedule and Manage Your Meetings",
            font=("Segoe UI", 11),
            bg="#0F172A",
            fg="#CBD5E1"
        ).pack(pady=(0, 12))


    # ======================================
    # DASHBOARD
    # ======================================

    def create_dashboard(self):

        dashboard = tk.Frame(
            self.root,
            bg="#F1F5F9"
        )

        dashboard.pack(fill="x", padx=20, pady=15)

        self.stat_labels = []

        cards = [
            ("Total Meetings", "#2563EB"),
            ("Scheduled", "#D97706"),
            ("Completed", "#059669"),
            ("Cancelled", "#DC2626")
        ]

        for title, color in cards:

            card = tk.Frame(dashboard, bg=color)

            card.pack(
                side="left",
                expand=True,
                fill="both",
                padx=5
            )

            tk.Label(
                card,
                text=title,
                font=("Segoe UI", 12),
                bg=color,
                fg="white"
            ).pack(pady=(10, 0))

            number = tk.Label(
                card,
                text="0",
                font=("Segoe UI", 26, "bold"),
                bg=color,
                fg="white"
            )

            number.pack(pady=(0, 10))
            self.stat_labels.append(number)


    # ======================================
    # MEETING REGISTRATION FORM
    # ======================================

    def create_form(self):

        self.form = tk.LabelFrame(
            self.root,
            text=" Meeting Information ",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            fg="#1E293B",
            padx=15,
            pady=10
        )

        self.form.pack(
            side="left",
            fill="y",
            padx=(20, 10),
            pady=(0, 20)
        )

        fields = [
            ("Meeting Title", self.title_var),
            ("Organizer", self.organizer_var),
            ("Date (YYYY-MM-DD)", self.date_var),
            ("Time (HH:MM)", self.time_var),
            ("Location", self.location_var)
        ]

        for label, variable in fields:

            tk.Label(
                self.form,
                text=label,
                font=("Segoe UI", 10, "bold"),
                bg="white"
            ).pack(anchor="w", pady=(5, 2))

            ttk.Entry(
                self.form,
                textvariable=variable,
                width=32,
                font=("Segoe UI", 11)
            ).pack(fill="x")

        tk.Label(
            self.form,
            text="Description",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(5, 2))

        self.description = tk.Text(
            self.form,
            width=28,
            height=3,
            font=("Segoe UI", 10),
            relief="solid",
            bd=1
        )

        self.description.pack(fill="x")

        tk.Label(
            self.form,
            text="Meeting Status",
            font=("Segoe UI", 10, "bold"),
            bg="white"
        ).pack(anchor="w", pady=(5, 2))

        ttk.Combobox(
            self.form,
            textvariable=self.status_var,
            values=["Scheduled", "Completed", "Cancelled"],
            state="readonly"
        ).pack(fill="x")

        buttons = [
            ("Add Meeting", "#059669", self.add_meeting),
            ("Update Meeting", "#2563EB", self.update_meeting),
            ("Delete Meeting", "#DC2626", self.delete_meeting),
            ("Clear Fields", "#64748B", self.clear_fields)
        ]

        button_frame = tk.Frame(self.form, bg="white")
        button_frame.pack(fill="x", pady=10)

        for index, (text, color, command) in enumerate(buttons):

            tk.Button(
                button_frame,
                text=text,
                bg=color,
                fg="white",
                font=("Segoe UI", 9, "bold"),
                relief="flat",
                cursor="hand2",
                command=command
            ).grid(
                row=index // 2,
                column=index % 2,
                sticky="ew",
                padx=3,
                pady=3,
                ipady=6
            )

        button_frame.columnconfigure(0, weight=1)
        button_frame.columnconfigure(1, weight=1)


    # ======================================
    # MEETING TABLE
    # ======================================

    def create_table(self):

        table_frame = tk.LabelFrame(
            self.root,
            text=" Meeting Records ",
            font=("Segoe UI", 13, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        table_frame.pack(
            side="right",
            expand=True,
            fill="both",
            padx=(10, 20),
            pady=(0, 20)
        )

        search_frame = tk.Frame(
            table_frame,
            bg="white"
        )

        search_frame.pack(fill="x", pady=(0, 10))

        ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 11)
        ).pack(side="left", fill="x", expand=True)

        tk.Button(
            search_frame,
            text="Search",
            bg="#2563EB",
            fg="white",
            relief="flat",
            command=self.search_meeting
        ).pack(side="left", padx=5)

        tk.Button(
            search_frame,
            text="Show All",
            bg="#475569",
            fg="white",
            relief="flat",
            command=self.show_all
        ).pack(side="left")

        columns = (
            "ID", "Title", "Organizer", "Date",
            "Time", "Location", "Description", "Status"
        )

        tree_frame = tk.Frame(table_frame, bg="white")
        tree_frame.pack(fill="both", expand=True)

        self.tree = ttk.Treeview(
            tree_frame,
            columns=columns,
            show="headings",
            selectmode="browse"
        )

        widths = (45, 150, 120, 100, 75, 120, 180, 100)

        for column, width in zip(columns, widths):

            self.tree.heading(column, text=column)

            self.tree.column(
                column,
                width=width,
                minwidth=40,
                anchor="center"
            )

        scroll_y = ttk.Scrollbar(
            tree_frame,
            orient="vertical",
            command=self.tree.yview
        )

        scroll_x = ttk.Scrollbar(
            tree_frame,
            orient="horizontal",
            command=self.tree.xview
        )

        self.tree.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.tree.grid(row=0, column=0, sticky="nsew")
        scroll_y.grid(row=0, column=1, sticky="ns")
        scroll_x.grid(row=1, column=0, sticky="ew")

        tree_frame.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)

        self.tree.tag_configure(
            "Scheduled",
            foreground="#B45309"
        )

        self.tree.tag_configure(
            "Completed",
            foreground="#047857"
        )

        self.tree.tag_configure(
            "Cancelled",
            foreground="#DC2626"
        )

        self.tree.bind(
            "<<TreeviewSelect>>",
            self.select_meeting
        )


    # ======================================
    # INPUT VALIDATION
    # ======================================

    def get_data(self):

        data = (
            self.title_var.get().strip(),
            self.organizer_var.get().strip(),
            self.date_var.get().strip(),
            self.time_var.get().strip(),
            self.location_var.get().strip(),
            self.description.get("1.0", "end").strip(),
            self.status_var.get()
        )

        if not all(data[:5]):

            messagebox.showwarning(
                "Missing Information",
                "Please complete all required fields."
            )

            return None

        try:

            date = datetime.strptime(data[2], "%Y-%m-%d")
            time = datetime.strptime(data[3], "%H:%M")

        except ValueError:

            messagebox.showerror(
                "Invalid Input",
                "Use YYYY-MM-DD for date and HH:MM for time."
            )

            return None

        return (
            data[0],
            data[1],
            date.strftime("%Y-%m-%d"),
            time.strftime("%H:%M"),
            data[4],
            data[5],
            data[6]
        )


    # ======================================
    # ADD MEETING
    # ======================================

    def add_meeting(self):

        data = self.get_data()

        if data is None:
            return

        self.db.insert(data)

        messagebox.showinfo(
            "Success",
            "Meeting added successfully."
        )

        self.clear_fields()
        self.show_all()


    # ======================================
    # DISPLAY MEETINGS
    # ======================================

    def display_meetings(self, records=None):

        for item in self.tree.get_children():
            self.tree.delete(item)

        if records is None:
            records = self.db.fetch_all()

        for meeting in records:

            self.tree.insert(
                "",
                "end",
                values=meeting,
                tags=(meeting[7],)
            )

        for label, value in zip(
            self.stat_labels,
            self.db.statistics()
        ):
            label.config(text=str(value))


    # ======================================
    # SELECT MEETING
    # ======================================

    def select_meeting(self, event=None):

        selected = self.tree.selection()

        if not selected:
            return

        values = self.tree.item(selected[0], "values")

        self.selected_id = int(values[0])
        self.title_var.set(values[1])
        self.organizer_var.set(values[2])
        self.date_var.set(values[3])
        self.time_var.set(values[4])
        self.location_var.set(values[5])

        self.description.delete("1.0", "end")
        self.description.insert("1.0", values[6])

        self.status_var.set(values[7])


    # ======================================
    # UPDATE MEETING
    # ======================================

    def update_meeting(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Please select a meeting first."
            )

            return

        data = self.get_data()

        if data is None:
            return

        self.db.update(self.selected_id, data)

        messagebox.showinfo(
            "Success",
            "Meeting updated successfully."
        )

        self.clear_fields()
        self.show_all()


    # ======================================
    # DELETE MEETING
    # ======================================

    def delete_meeting(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Please select a meeting first."
            )

            return

        answer = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this meeting?"
        )

        if answer:

            self.db.delete(self.selected_id)
            self.clear_fields()
            self.show_all()

            messagebox.showinfo(
                "Success",
                "Meeting deleted successfully."
            )


    # ======================================
    # SEARCH MEETING
    # ======================================

    def search_meeting(self):

        keyword = self.search_var.get().strip()

        self.clear_fields()

        records = self.db.search(keyword)
        self.display_meetings(records)


    def show_all(self):

        self.search_var.set("")
        self.clear_fields()
        self.display_meetings()


    # ======================================
    # CLEAR FORM
    # ======================================

    def clear_fields(self):

        self.selected_id = None

        self.title_var.set("")
        self.organizer_var.set("")
        self.date_var.set(
            datetime.now().strftime("%Y-%m-%d")
        )

        self.time_var.set("09:00")
        self.location_var.set("")
        self.description.delete("1.0", "end")
        self.status_var.set("Scheduled")

        for item in self.tree.selection():
            self.tree.selection_remove(item)


    # ======================================
    # CLOSE APPLICATION
    # ======================================

    def close_app(self):

        self.db.close()
        self.root.destroy()


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    root = tk.Tk()

    app = MeetingManagementSystem(root)

    root.mainloop()