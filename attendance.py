from tkinter import *
from tkinter import ttk, messagebox, filedialog
from datetime import datetime, timedelta
import csv
import os

class AttendanceCSVTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Attendance CSV Import/Export (Day-wise)")
        self.root.geometry("1530x890+0+0")
        self.root.configure(bg="#f5f5f5")

        self.mydata = []  # displayed rows
        self.current_date = datetime.today()

        # Top frame
        top_frame = Frame(self.root, bg="#f5f5f5", pady=15)
        top_frame.pack(fill=X)
        back_btn = Button(top_frame, text="Back", command=self.root.destroy,
                         font=("times new roman", 15, "bold"), 
                         bg="white", fg="black", bd=2, relief=RIDGE, cursor="hand2")
        back_btn.place(x=1200, y=0, width=100, height=40)
        # Date navigation
        Button(top_frame, text="<", width=4, height=1, font=("Arial", 14, "bold"), command=self.prev_date).pack(side=LEFT, padx=10)
        self.date_var = StringVar()
        self.date_var.set(self.current_date.strftime("%d/%m/%Y"))
        self.date_label = Label(top_frame, textvariable=self.date_var, font=("Arial", 14, "bold"), bg="#f5f5f5")
        self.date_label.pack(side=LEFT, padx=10)
        Button(top_frame, text=">", width=4, height=1, font=("Arial", 14, "bold"), command=self.next_date).pack(side=LEFT, padx=10)

        # Import / Export / Clear buttons
        Button(top_frame, text="Import CSV", width=20, height=1, bg="#0D6EFD", fg="black", font=("Arial", 14, "bold"),
               command=self.import_csv_daywise).pack(side=LEFT, padx=15)
        Button(top_frame, text="Export CSV", width=20, height=1, bg="#198754", fg="black", font=("Arial", 14, "bold"),
               command=self.export_displayed_csv).pack(side=LEFT, padx=15)
        Button(top_frame, text="Clear Table", width=18, height=1, bg="#DC3545", fg="black", font=("Arial", 14, "bold"),
               command=self.clear_table).pack(side=LEFT, padx=15)

        # Info
        info = Label(self.root, text="Use < > to select previous/next date. Import CSV will filter data for selected date.",
                     font=("Arial", 12), bg="#f5f5f5", fg="black", wraplength=1500, justify=LEFT)
        info.pack(fill=X, padx=15, pady=5)

        # Table frame
        table_frame = Frame(self.root, bg="white")
        table_frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

        cols = ("Roll", "Name", "Department", "Time", "Date", "Status")
        self.tree = ttk.Treeview(table_frame, columns=cols, show="headings")
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=200, anchor="center")  # column width adjusted

        vsb = ttk.Scrollbar(table_frame, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")

        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)

        # Status bar
        self.status_var = StringVar(value="No data loaded")
        status_bar = Label(self.root, textvariable=self.status_var, anchor="w", bg="#e9ecef", font=("Arial", 12))
        status_bar.pack(fill=X, side=BOTTOM)

    # Navigate dates
    def prev_date(self):
        self.current_date -= timedelta(days=1)
        self.date_var.set(self.current_date.strftime("%d/%m/%Y"))

    def next_date(self):
        self.current_date += timedelta(days=1)
        self.date_var.set(self.current_date.strftime("%d/%m/%Y"))

    # Clear table
    def clear_table(self):
        self.mydata = []
        for i in self.tree.get_children():
            self.tree.delete(i)
        self.status_var.set("Table cleared")

    # Import CSV for selected date
    def import_csv_daywise(self):
        default_path = os.path.join(os.getcwd(), "Attendance.csv")
        if os.path.exists(default_path):
            use_default = messagebox.askyesno("Use default file?", f"Found {default_path}\nUse this file?", parent=self.root)
            csv_file = default_path if use_default else filedialog.askopenfilename(title="Select CSV", filetypes=[("CSV files", "*.csv")])
        else:
            csv_file = filedialog.askopenfilename(title="Select CSV", filetypes=[("CSV files", "*.csv")])

        if not csv_file:
            return

        date_input = self.current_date.strftime("%d/%m/%Y")

        rows = []
        try:
            with open(csv_file, "r", newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                for idx, r in enumerate(reader):
                    if idx == 0 and any(h.lower() in ("roll","name","date","time","department","status") for h in r):
                        continue
                    if len(r) >= 5 and r[4].strip() == date_input:
                        out = r[:6]
                        while len(out) < 6:
                            out.append("")
                        rows.append(out)
        except Exception as e:
            messagebox.showerror("Error", f"Failed to read CSV:\n{e}", parent=self.root)
            return

        self.mydata = rows
        self.tree.delete(*self.tree.get_children())
        for r in rows:
            self.tree.insert("", END, values=r)

        self.status_var.set(f"Loaded {len(rows)} rows for date {date_input} from {os.path.basename(csv_file)}")

    # Export currently displayed rows
    def export_displayed_csv(self):
        if not self.mydata:
            messagebox.showerror("No Data", "No data to export.", parent=self.root)
            return

        fln = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                                           title="Save exported CSV", parent=self.root)
        if not fln:
            return

        try:
            with open(fln, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(["Roll", "Name", "Department", "Time", "Date", "Status"])
                for row in self.mydata:
                    writer.writerow(row)
            messagebox.showinfo("Exported", f"Exported {len(self.mydata)} rows to {os.path.basename(fln)}", parent=self.root)
            self.status_var.set(f"Exported {len(self.mydata)} rows to {os.path.basename(fln)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to export CSV:\n{e}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    app = AttendanceCSVTool(root)
    root.mainloop()
