import customtkinter as ctk
from tkinter import ttk
from database import Database
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")


class Inventory:

    def __init__(self):

        self.root = ctk.CTk()
        self.root.title("Inventory Manager")
        self.root.geometry("1450x850")
        self.root.minsize(1200, 700)

        self.create_header()
        self.create_table()
        self.create_bottom_panel()

    # =====================================================
    # HEADER
    # =====================================================

    def create_header(self):

        header = ctk.CTkFrame(
            self.root,
            height=90,
            corner_radius=0
        )
        header.pack(fill="x")

        title = ctk.CTkLabel(
            header,
            text="📦 Inventory Management",
            font=("Segoe UI", 28, "bold")
        )
        title.pack(anchor="w", padx=25, pady=(18, 0))

        subtitle = ctk.CTkLabel(
            header,
            text="Manage inventory items quickly and efficiently",
            font=("Segoe UI", 13)
        )
        subtitle.pack(anchor="w", padx=28)

        toolbar = ctk.CTkFrame(
            self.root,
            height=75,
            corner_radius=15
        )
        toolbar.pack(fill="x", padx=20, pady=15)

        self.search_entry = ctk.CTkEntry(
            toolbar,
            width=350,
            height=40,
            placeholder_text="Search item..."
        )
        self.search_entry.pack(side="left", padx=(20, 10), pady=15)

        self.search_btn = ctk.CTkButton(
            toolbar,
            text="🔍 Search",
            width=120,
            command=lambda: None
        )
        self.search_btn.pack(side="left", pady=15)

        self.select_btn = ctk.CTkButton(
            toolbar,
            text="☑ Select Mode",
            width=140,
            command=lambda: None
        )
        self.select_btn.pack(side="left", padx=10)

        self.delete_btn = ctk.CTkButton(
            toolbar,
            text="🗑 Delete",
            width=120,
            fg_color="#C0392B",
            hover_color="#922B21",
            command=lambda: None
        )
        self.delete_btn.pack(side="left", padx=10)

        self.clear_btn = ctk.CTkButton(
            toolbar,
            text="✖ Clear",
            width=120,
            fg_color="#5A5A5A",
            hover_color="#6C6C6C",
            command=lambda: None
        )
        self.clear_btn.pack(side="left", padx=10)

    # =====================================================
    # TABLE
    # =====================================================

    def create_table(self):

        frame = ctk.CTkFrame(
            self.root,
            corner_radius=15
        )
        frame.pack(fill="both", expand=True, padx=20)

        style = ttk.Style()

        style.theme_use("default")

        style.configure(
            "Treeview",
            background="#2B2B2B",
            foreground="white",
            fieldbackground="#2B2B2B",
            rowheight=36,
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
            background=[("active", "#2980B9")]
        )

        columns = (
            "id",
            "name",
            "price",
            "barcode"
        )

        self.table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        self.table.heading("id", text="Item ID")
        self.table.heading("name", text="Item Name")
        self.table.heading("price", text="Price")
        self.table.heading("barcode", text="Barcode")

        self.table.column(
            "id",
            width=120,
            anchor="center"
        )

        self.table.column(
            "name",
            width=500
        )

        self.table.column(
            "price",
            width=180,
            anchor="center"
        )

        self.table.column(
            "barcode",
            width=350,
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

    # =====================================================
    # MANUAL ENTRY
    # =====================================================

    def create_bottom_panel(self):

        panel = ctk.CTkFrame(
            self.root,
            corner_radius=15,
            height=220
        )
        panel.pack(fill="x", padx=20, pady=20)

        title = ctk.CTkLabel(
            panel,
            text="Manual Item Entry",
            font=("Segoe UI", 22, "bold")
        )
        title.pack(anchor="w", padx=20, pady=(15, 15))

        row = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        row.pack(fill="x", padx=20)

        # Name

        ctk.CTkLabel(row, text="Item Name").grid(row=0, column=0, sticky="w")

        self.name_entry = ctk.CTkEntry(
            row,
            width=350,
            height=40,
            placeholder_text="Enter item name"
        )
        self.name_entry.grid(row=1, column=0, padx=(0, 20), pady=8)

        # Price

        ctk.CTkLabel(row, text="Price").grid(row=0, column=1, sticky="w")

        self.price_entry = ctk.CTkEntry(
            row,
            width=180,
            height=40,
            placeholder_text="0"
        )
        self.price_entry.grid(row=1, column=1, padx=(0, 20), pady=8)

        # Barcode

        ctk.CTkLabel(row, text="Barcode").grid(row=0, column=2, sticky="w")

        self.barcode_entry = ctk.CTkEntry(
            row,
            width=320,
            height=40,
            placeholder_text="Barcode Number"
        )
        self.barcode_entry.grid(row=1, column=2, padx=(0, 20), pady=8)

        # Buttons

        buttons = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )
        buttons.pack(fill="x", padx=20, pady=(20, 15))

        self.scan_btn = ctk.CTkButton(
            buttons,
            text="📷 Scan Barcode",
            width=180,
            height=42,
            command=lambda: None
        )
        self.scan_btn.pack(side="left")

        self.add_btn = ctk.CTkButton(
            buttons,
            text="➕ Add Item",
            width=180,
            height=42,
            font=("Segoe UI", 14, "bold"),
            command=lambda: None
        )
        self.add_btn.pack(side="right")

        self.clear_entry_btn = ctk.CTkButton(
            buttons,
            text="Clear",
            width=130,
            fg_color="#5A5A5A",
            hover_color="#6C6C6C",
            command=lambda: None
        )
        self.clear_entry_btn.pack(side="right", padx=10)

    # =====================================================

    def run(self):
        self.root.mainloop()
