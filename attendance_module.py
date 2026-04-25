from tkinter import *
from tkinter import ttk
from openpyxl import load_workbook
import os
from datetime import datetime

class AttendanceViewer:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1000x600")
        self.root.title("Attendance Viewer")

        title = Label(self.root, text="Monthly Attendance Report",
                      font=("times new roman", 20, "bold"),
                      bg="darkblue", fg="white")
        title.pack(side=TOP, fill=X)

        # Frame for table
        frame = Frame(self.root)
        frame.pack(fill=BOTH, expand=1, padx=10, pady=10)

        # Scrollbars
        scroll_x = Scrollbar(frame, orient=HORIZONTAL)
        scroll_y = Scrollbar(frame, orient=VERTICAL)

        self.att_table = ttk.Treeview(
            frame,
            columns=[],
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.att_table.xview)
        scroll_y.config(command=self.att_table.yview)

        self.att_table.pack(fill=BOTH, expand=1)

        # Load attendance
        self.show_attendance()

    # -------- Attendance File Path --------
    def _attendance_file_path(self):
        now = datetime.now()
        month_name = now.strftime("%B")
        year = now.strftime("%Y")
        att_dir = os.path.join(os.getcwd(), "attendance")

        if not os.path.exists(att_dir):
            os.makedirs(att_dir)

        return os.path.join(att_dir, f"Attendance_{month_name}_{year}.xlsx")

    # -------- Load and Display Attendance --------
    def show_attendance(self):
        file_path = self._attendance_file_path()

        if not os.path.exists(file_path):
            Label(self.root, text="No attendance records found for this month.",
                  font=("times new roman", 16)).pack(pady=20)
            return

        wb = load_workbook(file_path)
        ws = wb.active

        # Clear previous table data
        self.att_table.delete(*self.att_table.get_children())

        # Read headers
        headers = []
        for c in range(1, ws.max_column + 1):
            header_value = ws.cell(row=1, column=c).value
            headers.append(header_value)

        # Apply headers to table
        self.att_table["columns"] = headers
        self.att_table["show"] = "headings"

        for header in headers:
            self.att_table.heading(header, text=header)
            self.att_table.column(header, width=80)

        # Insert rows
        for r in range(2, ws.max_row + 1):
            row_data = []
            for c in range(1, ws.max_column + 1):
                val = ws.cell(row=r, column=c).value
                if val is None:
                    val = "-"          # show dash instead of blank
                row_data.append(val)
            self.att_table.insert("", END, values=row_data)


if __name__ == "__main__":
    root = Tk()
    AttendanceViewer(root)
    root.mainloop()
