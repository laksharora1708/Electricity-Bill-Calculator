# ELECTRICITY BILL MANAGEMENT SYSTEM
# COLORFUL MODERN APP STYLE TKINTER GUI
# FULL PROJECT CODE

import pandas as pd
import numpy as np
import os
import random
import tkinter as tk
from tkinter import ttk, messagebox

FILE_NAME = "bill.txt"

# ================= COLORS =================
BG = "#0f172a"
SIDE = "#111827"
BLUE = "#2563eb"
GREEN = "#10b981"
RED = "#ef4444"
YELLOW = "#f59e0b"
WHITE = "#ffffff"
LIGHT = "#e5e7eb"

# ================= FILE FUNCTIONS =================

def create_file():
    if not os.path.exists(FILE_NAME):
        df = pd.DataFrame(columns=["Bill_ID", "Name", "Units", "Bill", "Status"])
        df.to_csv(FILE_NAME, index=False)

def read_data():
    create_file()
    return pd.read_csv(FILE_NAME)

def write_data(df):
    df.to_csv(FILE_NAME, index=False)

def generate_bill_id():
    return "BILL" + str(random.randint(1000, 9999))

# ================= BILL CALCULATION =================

def calculate_bill(units):
    if units <= 100:
        return units * 1.5
    elif units <= 200:
        return 150 + (units - 100) * 2.5
    elif units <= 300:
        return 150 + 250 + (units - 200) * 4
    else:
        return 150 + 250 + 400 + (units - 300) * 6

def find_user(df, search):
    return df[
        (df["Name"].str.lower() == search.lower()) |
        (df["Bill_ID"].str.upper() == search.upper())
    ]

# ================= GUI =================

class BillApp:

    def __init__(self, root):
        self.root = root
        self.root.title("⚡ Electricity Bill Management")
        self.root.geometry("1300x760")
        self.root.config(bg=BG)

        self.setup_style()
        self.create_ui()

    # ---------- STYLE ----------
    def setup_style(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")

        self.style.configure(
            "Treeview",
            background="white",
            foreground="black",
            rowheight=28,
            fieldbackground="white"
        )

        self.style.configure(
            "Treeview.Heading",
            background=BLUE,
            foreground="white",
            font=("Segoe UI", 10, "bold")
        )

    # ---------- UI ----------
    def create_ui(self):

        # Header
        header = tk.Frame(self.root, bg=BLUE, height=70)
        header.pack(fill="x")

        tk.Label(
            header,
            text="⚡ ELECTRICITY BILL MANAGEMENT SYSTEM",
            bg=BLUE,
            fg=WHITE,
            font=("Segoe UI", 22, "bold")
        ).pack(pady=15)

        # Main Area
        main = tk.Frame(self.root, bg=BG)
        main.pack(fill="both", expand=True)

        # Sidebar
        side = tk.Frame(main, bg=SIDE, width=240)
        side.pack(side="left", fill="y")
        side.pack_propagate(False)

        # Content
        self.content = tk.Frame(main, bg=LIGHT)
        self.content.pack(side="right", fill="both", expand=True)

        # Sidebar Buttons
        buttons = [
            ("👤 Create User", self.create_user),
            ("📝 Generate Bill", self.generate_bill),
            ("📋 View All Bills", self.view_all),
            ("🔍 Check Bill", self.check_bill),
            ("⏳ Due Bills", self.due_bills),
            ("✅ Mark Paid", self.mark_paid),
            ("🗑 Delete User", self.delete_user),
            ("📊 Summary", self.summary),
            ("🚪 Exit", self.root.quit)
        ]

        for txt, cmd in buttons:
            tk.Button(
                side,
                text=txt,
                command=cmd,
                bg="#1f2937",
                fg=WHITE,
                activebackground=BLUE,
                font=("Segoe UI", 11, "bold"),
                relief="flat",
                pady=12,
                cursor="hand2"
            ).pack(fill="x", padx=12, pady=5)

        self.dashboard()

    # ---------- CLEAR CONTENT ----------
    def clear(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    # ---------- DASHBOARD ----------
    def dashboard(self):
        self.clear()

        df = read_data()

        total_users = len(df)
        paid = len(df[df["Status"] == "Paid"])
        due = len(df[df["Status"] == "Unpaid"])
        revenue = round(np.sum(df["Bill"]), 2)

        card_frame = tk.Frame(self.content, bg=LIGHT)
        card_frame.pack(fill="x", pady=20)

        cards = [
            ("👥 Users", total_users, BLUE),
            ("✅ Paid", paid, GREEN),
            ("⏳ Due", due, YELLOW),
            ("💰 Revenue", revenue, RED)
        ]

        for title, value, color in cards:
            card = tk.Frame(card_frame, bg=color, width=220, height=110)
            card.pack(side="left", padx=15)
            card.pack_propagate(False)

            tk.Label(card, text=title, bg=color, fg=WHITE,
                     font=("Segoe UI", 12, "bold")).pack(pady=(15, 5))

            tk.Label(card, text=value, bg=color, fg=WHITE,
                     font=("Segoe UI", 24, "bold")).pack()

        tk.Label(
            self.content,
            text="Welcome to Smart Electricity Billing App",
            bg=LIGHT,
            fg="black",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=50)

    # ---------- CREATE USER ----------
    def create_user(self):
        self.clear()

        tk.Label(self.content, text="Create User",
                 font=("Segoe UI", 18, "bold"),
                 bg=LIGHT).pack(pady=20)

        name_entry = tk.Entry(self.content, font=("Segoe UI", 14))
        name_entry.pack(pady=10)

        def save():
            name = name_entry.get().strip().title()

            df = read_data()

            if name in df["Name"].values:
                messagebox.showerror("Error", "User already exists")
                return

            bill_id = generate_bill_id()

            new = pd.DataFrame({
                "Bill_ID": [bill_id],
                "Name": [name],
                "Units": [0],
                "Bill": [0],
                "Status": ["Unpaid"]
            })

            df = pd.concat([df, new], ignore_index=True)
            write_data(df)

            messagebox.showinfo("Success", f"User Created\nID: {bill_id}")
            self.dashboard()

        tk.Button(self.content, text="Create", command=save,
                  bg=GREEN, fg=WHITE,
                  font=("Segoe UI", 12, "bold")).pack(pady=15)

    # ---------- GENERATE BILL ----------
    def generate_bill(self):
        self.clear()

        tk.Label(self.content, text="Generate Bill",
                 font=("Segoe UI", 18, "bold"),
                 bg=LIGHT).pack(pady=20)

        search = tk.Entry(self.content, font=("Segoe UI", 14))
        search.pack(pady=8)
        search.insert(0, "Enter Name / Bill ID")

        units = tk.Entry(self.content, font=("Segoe UI", 14))
        units.pack(pady=8)
        units.insert(0, "Enter Units")

        def save():
            df = read_data()
            user = find_user(df, search.get())

            if user.empty:
                messagebox.showerror("Error", "User Not Found")
                return

            unit = int(units.get())
            bill = calculate_bill(unit)

            idx = user.index[0]

            df.loc[idx, "Units"] = unit
            df.loc[idx, "Bill"] = bill
            df.loc[idx, "Status"] = "Unpaid"

            write_data(df)

            messagebox.showinfo("Success", f"Bill Generated\nRs {bill}")
            self.dashboard()

        tk.Button(self.content, text="Generate",
                  command=save,
                  bg=BLUE, fg=WHITE,
                  font=("Segoe UI", 12, "bold")).pack(pady=15)

    # ---------- TABLE ----------
    def show_table(self, df, title):
        self.clear()

        tk.Label(self.content, text=title,
                 bg=LIGHT,
                 font=("Segoe UI", 18, "bold")).pack(pady=15)

        tree = ttk.Treeview(
            self.content,
            columns=list(df.columns),
            show="headings"
        )

        for col in df.columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for row in df.values:
            tree.insert("", "end", values=list(row))

        tree.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------- VIEW ALL ----------
    def view_all(self):
        self.show_table(read_data(), "All Bills")

    # ---------- CHECK BILL ----------
    def check_bill(self):
        self.clear()

        tk.Label(self.content, text="Check Bill",
                 bg=LIGHT,
                 font=("Segoe UI", 18, "bold")).pack(pady=20)

        search = tk.Entry(self.content, font=("Segoe UI", 14))
        search.pack(pady=10)

        def find():
            df = read_data()
            user = find_user(df, search.get())

            if user.empty:
                messagebox.showerror("Error", "User Not Found")
                return

            self.show_table(user, "Bill Details")

        tk.Button(self.content, text="Search",
                  command=find,
                  bg=GREEN, fg=WHITE,
                  font=("Segoe UI", 12, "bold")).pack()

    # ---------- DUE ----------
    def due_bills(self):
        df = read_data()
        due = df[df["Status"] == "Unpaid"]
        self.show_table(due, "Due Bills")

    # ---------- PAID ----------
    def mark_paid(self):
        self.clear()

        tk.Label(self.content, text="Mark Bill Paid",
                 bg=LIGHT,
                 font=("Segoe UI", 18, "bold")).pack(pady=20)

        search = tk.Entry(self.content, font=("Segoe UI", 14))
        search.pack(pady=10)

        def pay():
            df = read_data()
            user = find_user(df, search.get())

            if user.empty:
                messagebox.showerror("Error", "User Not Found")
                return

            idx = user.index[0]
            df.loc[idx, "Status"] = "Paid"

            write_data(df)

            messagebox.showinfo("Success", "Bill Paid")
            self.dashboard()

        tk.Button(self.content, text="Mark Paid",
                  command=pay,
                  bg=GREEN, fg=WHITE,
                  font=("Segoe UI", 12, "bold")).pack()

    # ---------- DELETE ----------
    def delete_user(self):
        self.clear()

        tk.Label(self.content, text="Delete User",
                 bg=LIGHT,
                 font=("Segoe UI", 18, "bold")).pack(pady=20)

        search = tk.Entry(self.content, font=("Segoe UI", 14))
        search.pack(pady=10)

        def delete():
            df = read_data()

            new_df = df[
                (df["Name"].str.lower() != search.get().lower()) &
                (df["Bill_ID"].str.upper() != search.get().upper())
            ]

            if len(df) == len(new_df):
                messagebox.showerror("Error", "User Not Found")
                return

            write_data(new_df)

            messagebox.showinfo("Success", "User Deleted")
            self.dashboard()

        tk.Button(self.content, text="Delete",
                  command=delete,
                  bg=RED, fg=WHITE,
                  font=("Segoe UI", 12, "bold")).pack()

    # ---------- SUMMARY ----------
    def summary(self):
        self.dashboard()

# ================= MAIN =================

root = tk.Tk()
app = BillApp(root)
root.mainloop()