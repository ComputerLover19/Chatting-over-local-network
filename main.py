# ==============================
# Part 1
# Continue with Part 2 later
# ==============================

import customtkinter as ctk
from tkinter import ttk
from database import Database
from Inventorygui import Inventory
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")
database = Database()
class OrderManagerGUI:
    def __init__(self):

        self.root = ctk.CTk()

        self.root.title("Business Order Manager")
        self.root.geometry("1450x850")
        self.root.minsize(1200, 700)

        self.create_sidebar()
        self.create_main_area()

    # ---------------------------------------------------
    # SIDEBAR
    # ---------------------------------------------------
    def create_sidebar(self):

        self.sidebar = ctk.CTkFrame(
            self.root,
            width=220,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        logo = ctk.CTkLabel(
            self.sidebar,
            text="BUSINESS",
            font=("Segoe UI", 26, "bold")
        )

        logo.pack(
            pady=(30, 10)
        )

        subtitle = ctk.CTkLabel(
            self.sidebar,
            text="Order Management",
            font=("Segoe UI", 14)
        )

        subtitle.pack()

        ctk.CTkFrame(
            self.sidebar,
            height=2
        ).pack(
            fill="x",
            padx=20,
            pady=25
        )

        self.btn_select = ctk.CTkButton(
            self.sidebar,
            text="✔  Select All",
            height=42,
            corner_radius=10,
            command=lambda: None
        )

        self.btn_select.pack(
            fill="x",
            padx=20,
            pady=6
        )

        self.btn_edit = ctk.CTkButton(
            self.sidebar,
            text="✎  Edit",
            height=42,
            corner_radius=10,
            command=lambda: None
        )

        self.btn_edit.pack(
            fill="x",
            padx=20,
            pady=6
        )

        self.btn_remove = ctk.CTkButton(
            self.sidebar,
            text="🗑  Remove",
            height=42,
            corner_radius=10,
            fg_color="#B3261E",
            hover_color="#92281A",
            command=lambda: None
        )

        self.btn_remove.pack(
            fill="x",
            padx=20,
            pady=6
        )

        self.btn_inventory = ctk.CTkButton(
            self.sidebar,
            text="📦 Inventory",
            height=42,
            corner_radius=10,
            command=self.inventory
        )

        self.btn_inventory.pack(
            fill="x",
            padx=20,
            pady=6
        )

    # ---------------------------------------------------
    # MAIN AREA
    # ---------------------------------------------------

    def create_main_area(self):

        self.main = ctk.CTkFrame(
            self.root,
            corner_radius=0
        )

        self.main.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.create_header()

        self.create_toolbar()

        self.create_table()

    # ---------------------------------------------------
    # HEADER
    # ---------------------------------------------------

    def create_header(self):

        header = ctk.CTkFrame(
            self.main,
            height=80,
            fg_color="transparent"
        )

        header.pack(
            fill="x",
            padx=25,
            pady=(20, 10)
        )

        title = ctk.CTkLabel(
            header,
            text="Business Orders",
            font=("Segoe UI", 30, "bold")
        )

        title.pack(
            anchor="w"
        )

        subtitle = ctk.CTkLabel(
            header,
            text="Manage orders quickly and efficiently",
            font=("Segoe UI", 15)
        )

        subtitle.pack(
            anchor="w"
        )

    # ---------------------------------------------------
    # TOOLBAR
    # ---------------------------------------------------

    def create_toolbar(self):

        toolbar = ctk.CTkFrame(
            self.main,
            corner_radius=15,
            height=70
        )

        toolbar.pack(
            fill="x",
            padx=25,
            pady=(0, 15)
        )

        self.search = ctk.CTkEntry(
            toolbar,
            width=320,
            height=40,
            placeholder_text="Search orders..."
        )

        self.search.pack(
            side="right",
            padx=(10, 20),
            pady=15
        )

        self.search_btn = ctk.CTkButton(
            toolbar,
            text="Search",
            width=110,
            height=40,
            command=lambda: None
        )

        self.search_btn.pack(
            side="right",
            pady=15
        )

        self.refresh_btn = ctk.CTkButton(
            toolbar,
            text="Refresh",
            width=110,
            height=40,
            command= self.loaddata
        )

        self.refresh_btn.pack(
            side="left",
            padx=20,
            pady=15
        )

    # ---------------------------------------------------
    # TABLE
    # ---------------------------------------------------

    def create_table(self):

        frame = ctk.CTkFrame(
            self.main,
            corner_radius=15
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=(0, 15)
        )

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            background="#2B2B2B",
            foreground="white",
            rowheight=34,
            fieldbackground="#2B2B2B",
            borderwidth=0,
            font=("Segoe UI", 11)
        )

        style.configure(
            "Treeview.Heading",
            background="#1F6AA5",
            foreground="white",
            relief="flat",
            font=("Segoe UI", 11, "bold")
        )

        style.map(
            "Treeview.Heading",
            background=[("active", "#2A7BC0")]
        )

        columns = (
            "id",
            "name",
            "location",
            "price",
            "status"
        )

        self.table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        self.table.heading("id", text="Order ID")
        self.table.heading("name", text="Name")
        self.table.heading("location", text="Location")
        self.table.heading("price", text="Price")
        self.table.heading("status", text="Status")

        self.table.column(
            "id",
            width=100,
            anchor="center"
        )

        self.table.column(
            "name",
            width=220
        )

        self.table.column(
            "location",
            width=350
        )

        self.table.column(
            "price",
            width=120,
            anchor="center"
        )

        self.table.column(
            "status",
            width=140,
            anchor="center"
        )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        scrollbar.pack(
            side="right",
            fill="y",
            pady=15,
            padx=(0, 15)
        )
    # ---------------------------------------------------
    # MANUAL ORDER PANEL
    # ---------------------------------------------------

    def create_order_panel(self):

        panel = ctk.CTkScrollableFrame(
            self.main,
            corner_radius=15,
            height=220
        )

        panel.pack(
            fill="x",
            padx=25,
            pady=(0, 20)
        )

        title = ctk.CTkLabel(
            panel,
            text="Manual Order Entry",
            font=("Segoe UI", 22, "bold")
        )

        title.pack(
            anchor="w",
            padx=20,
            pady=(15, 20)
        )

        # ---------------- First Row ----------------

        row1 = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        row1.pack(
            fill="x",
            padx=20
        )

        # Name

        ctk.CTkLabel(
            row1,
            text="Customer Name"
        ).grid(row=0, column=0, sticky="w")

        self.name_entry = ctk.CTkEntry(
            row1,
            width=250,
            height=40,
            placeholder_text="Enter customer name"
        )

        self.name_entry.grid(
            row=1,
            column=0,
            padx=(0, 20),
            pady=8
        )

        # Phone

        ctk.CTkLabel(
            row1,
            text="Phone Number"
        ).grid(row=0, column=1, sticky="w")

        self.phone_entry = ctk.CTkEntry(
            row1,
            width=220,
            height=40,
            placeholder_text="03XXXXXXXXX"
        )

        self.phone_entry.grid(
            row=1,
            column=1,
            padx=(0, 20),
            pady=8
        )

        # Address

        ctk.CTkLabel(
            row1,
            text="Address"
        ).grid(row=0, column=2, sticky="w")

        self.address_entry = ctk.CTkEntry(
            row1,
            width=420,
            height=40,
            placeholder_text="Delivery Address"
        )

        self.address_entry.grid(
            row=1,
            column=2,
            padx=(0, 20),
            pady=8
        )

        # ---------------- Second Row ----------------

        row2 = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        row2.pack(
            fill="x",
            padx=20,
            pady=(15, 15)
        )

        ctk.CTkLabel(
            row2,
            text="Order Items"
        ).pack(
            side="left",
            padx=(0, 15)
        )

        self.items_button = ctk.CTkButton(
            row2,
            text="Select Items",
            width=180,
            height=42,
            corner_radius=10,
            command=lambda: None
        )

        self.items_button.pack(
            side="left"
        )

        self.clear_button = ctk.CTkButton(
            row2,
            text="Clear",
            width=120,
            height=42,
            fg_color="#5A5A5A",
            hover_color="#666666",
            command=lambda: None
        )

        self.clear_button.pack(
            side="right",
            padx=10
        )

        self.add_button = ctk.CTkButton(
            row2,
            text="Add Order",
            width=180,
            height=42,
            corner_radius=10,
            font=("Segoe UI", 14, "bold"),
            command= self.addingdata
        )

        self.add_button.pack(
            side="right"
        )

    # ---------------------------------------------------
    # FINALIZE WINDOW
    # ---------------------------------------------------

    def finish_layout(self):

        self.create_order_panel()

    # ---------------------------------------------------
    # RUN
    # ---------------------------------------------------

    def run(self):

        self.finish_layout()

        self.root.mainloop()

    def addingdata(self):
        name = self.name_entry.get()
        phone = self.phone_entry.get()
        address = self.address_entry.get()
        if name and phone and address:
            database.cursor.execute(
            """
            INSERT INTO store(name, phone, location, things, price) VALUES (?, ?, ?, ?, ?)""",(name, phone, address, "allo", 15.5))
            database.connection.commit()
        else:
            print("Enter values")
    def loaddata(self):
        self.table.delete(*self.table.get_children())
        database.cursor.execute("SELECT order_id, name, location, price, status FROM store")
        rows = database.cursor.fetchall()
        for row in rows:
            self.table.insert("", "end", values=row)
    def inventory(self):
        gui = Inventory()
        gui.run()
            
            
# MAIN        
#
# ============================================================

if __name__ == "__main__":
    app = OrderManagerGUI()
    app.run()