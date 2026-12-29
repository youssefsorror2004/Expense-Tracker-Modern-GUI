import tkinter as tk
from tkinter import ttk, messagebox


CATEGORIES = ["Food", "Transport", "Bills", "Shopping", "Education", "Health", "Other"]

DARK_PALETTE = {
    "bg_main": "#0f172a",
    "bg_header": "#111c33",
    "bg_card": "#1e293b",
    "bg_input": "#0f172a",
    "bg_btn_neutral": "#1e293b",
    "bg_btn_neutral_hover": "#334155",
    "bg_tree": "#111827",
    "bg_tree_alt": "#172033",
    "bg_tree_head": "#1e293b",
    "bg_tree_head_hover": "#273549",
    "bg_tree_sel": "#0284c7",
    "fg_main": "#f8fafc",
    "fg_muted": "#94a3b8",
    "fg_input": "#f8fafc",
    "fg_tree_sel": "#ffffff",
    "border": "#334155",
    "accent": "#38bdf8",
    "scroll_trough": "#0f172a",
    "scroll_thumb": "#334155",
    "scroll_thumb_hover": "#475569",
}

LIGHT_PALETTE = {
    "bg_main": "#f1f5f9",
    "bg_header": "#ffffff",
    "bg_card": "#ffffff",
    "bg_input": "#ffffff",
    "bg_btn_neutral": "#ffffff",
    "bg_btn_neutral_hover": "#e2e8f0",
    "bg_tree": "#ffffff",
    "bg_tree_alt": "#f8fafc",
    "bg_tree_head": "#e2e8f0",
    "bg_tree_head_hover": "#cbd5e1",
    "bg_tree_sel": "#0284c7",
    "fg_main": "#0f172a",
    "fg_muted": "#64748b",
    "fg_input": "#0f172a",
    "fg_tree_sel": "#ffffff",
    "border": "#cbd5e1",
    "accent": "#0284c7",
    "scroll_trough": "#e2e8f0",
    "scroll_thumb": "#94a3b8",
    "scroll_thumb_hover": "#64748b",
}


class MainView:
    def __init__(self, root):
        self.root = root
        self.controller = None
        self.palette = DARK_PALETTE
        self.selected_expense_id = None

        self.root.title("Personal Expense Tracker")
        self.root.geometry("1150x740")
        self.root.minsize(900, 600)

        self.is_dark_mode = tk.BooleanVar(value=True)
        self.search_var = tk.StringVar()
        self.filter_category_var = tk.StringVar(value="All")

        self.card_frames = []
        self.card_headers = []
        self.kpi_cards = []
        self.kpi_rows = []
        self.kpi_titles = []
        self.kpi_values = []
        self.kpi_subs = []

        self._build_footer()
        self._build_top_bar()
        self._build_body()

        self.style = ttk.Style()
        self.apply_theme()

    def set_controller(self, controller):
        self.controller = controller
        self._bind_events()

    def _build_footer(self):
        self.footer_frame = tk.Frame(self.root, height=28)
        self.footer_frame.pack(side="bottom", fill="x")
        self.footer_frame.pack_propagate(False)

        self.footer_border = tk.Frame(self.footer_frame, height=1)
        self.footer_border.pack(side="top", fill="x")

        self.status_label = tk.Label(
            self.footer_frame,
            text="Ready.",
            font=("Segoe UI", 9, "bold"),
            fg="#10b981",
            anchor="w",
            padx=18,
        )
        self.status_label.pack(fill="both", expand=True)

    def _build_top_bar(self):
        self.top_bar = tk.Frame(self.root, height=54)
        self.top_bar.pack(fill="x")
        self.top_bar.pack_propagate(False)

        self.top_bar_inner = tk.Frame(self.top_bar)
        self.top_bar_inner.pack(fill="both", expand=True, padx=20)

        self.btn_theme = tk.Button(
            self.top_bar_inner,
            text="Light Mode",
            font=("Segoe UI", 9, "bold"),
            relief="flat",
            bd=0,
            padx=14,
            pady=5,
            highlightthickness=1,
            cursor="hand2",
            command=self._toggle_theme,
        )
        self.btn_theme.pack(side="left", pady=10)
        self.btn_theme.bind(
            "<Enter>", lambda _e: self.btn_theme.config(bg=self.palette["bg_btn_neutral_hover"])
        )
        self.btn_theme.bind(
            "<Leave>", lambda _e: self.btn_theme.config(bg=self.palette["bg_btn_neutral"])
        )

        self.title_label = tk.Label(
            self.top_bar_inner,
            text="Personal Expense Tracker",
            font=("Segoe UI", 15, "bold"),
        )
        self.title_label.place(relx=0.5, rely=0.5, anchor="center")

        self.lbl_total_count = tk.Label(
            self.top_bar_inner,
            text="Total Expenses: 0",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=4,
        )
        self.lbl_total_count.pack(side="right", pady=10)

        self.top_bar_border = tk.Frame(self.top_bar, height=1)
        self.top_bar_border.pack(side="bottom", fill="x")

    def _build_body(self):
        self.main_container = tk.Frame(self.root)
        self.main_container.pack(fill="both", expand=True, padx=20, pady=10)

        self.kpi_strip = tk.Frame(self.main_container)
        self.kpi_strip.pack(fill="x", pady=(0, 10))

        self.kpi_count_val, self.kpi_count_sub = self._create_kpi_card(
            self.kpi_strip, "EXPENSE RECORDS", "0 Items", "All records", padx=(0, 8)
        )
        self.kpi_total_val, self.kpi_total_sub = self._create_kpi_card(
            self.kpi_strip, "TOTAL SPENT", "0.00 EGP", "0 visible rows", padx=(0, 8)
        )
        self.kpi_max_val, self.kpi_max_sub = self._create_kpi_card(
            self.kpi_strip, "HIGHEST EXPENSE", "0.00 EGP", "Avg: 0.00 EGP", padx=(0, 8)
        )
        self.kpi_top_cat_val, self.kpi_top_cat_sub = self._create_kpi_card(
            self.kpi_strip, "TOP CATEGORY", "None", "0.00 EGP", padx=(0, 0)
        )

        self.actions_card = tk.Frame(self.main_container, highlightthickness=1, bd=0)
        self.actions_card.pack(fill="x", pady=(0, 10))
        self.card_frames.append(self.actions_card)

        self.actions_bar = tk.Frame(self.actions_card)
        self.actions_bar.pack(fill="x", padx=12, pady=10)

        self.btn_add = self._create_action_button(
            self.actions_bar,
            "+ Add Expense",
            "#10b981",
            "#059669",
            lambda: self._call("open_expense_form", False),
            padx=(0, 8),
        )
        self.btn_edit = self._create_action_button(
            self.actions_bar,
            "Edit Selected",
            "#f59e0b",
            "#d97706",
            lambda: self._call("open_expense_form", True),
            padx=(0, 8),
        )
        self.btn_delete = self._create_action_button(
            self.actions_bar,
            "Delete Selected",
            "#ef4444",
            "#dc2626",
            lambda: self._call("handle_delete", self.selected_expense_id),
            padx=(0, 8),
        )
        self.btn_undo = self._create_action_button(
            self.actions_bar,
            "Undo Last Action",
            "#14b8a6",
            "#0d9488",
            lambda: self._call("handle_undo"),
            padx=(0, 8),
        )
        self.btn_chart = self._create_action_button(
            self.actions_bar,
            "Yearly Chart",
            "#8b5cf6",
            "#7c3aed",
            lambda: self._call("open_yearly_chart"),
            padx=(0, 0),
        )

        self.search_card = tk.Frame(self.main_container, height=46, highlightthickness=1, bd=0)
        self.search_card.pack(side="bottom", fill="x", pady=(10, 0))
        self.search_card.pack_propagate(False)
        self.card_frames.append(self.search_card)

        self.search_frame = tk.Frame(self.search_card)
        self.search_frame.pack(fill="both", expand=True, padx=12, pady=7)

        self.search_lbl = tk.Label(self.search_frame, text="Search:", font=("Segoe UI", 9, "bold"))
        self.search_lbl.pack(side="left", padx=(4, 8))

        self.search_ent = tk.Entry(
            self.search_frame,
            textvariable=self.search_var,
            font=("Segoe UI", 10),
            relief="flat",
            bd=0,
            highlightthickness=1,
        )
        self.search_ent.pack(side="left", fill="both", expand=True, padx=(0, 14), ipady=2)

        self.lbl_cat_filter = tk.Label(self.search_frame, text="Category:", font=("Segoe UI", 9, "bold"))
        self.lbl_cat_filter.pack(side="left", padx=(0, 6))

        self.cmb_filter_cat = ttk.Combobox(
            self.search_frame,
            textvariable=self.filter_category_var,
            values=["All"] + CATEGORIES,
            state="readonly",
            width=14,
            font=("Segoe UI", 9),
        )
        self.cmb_filter_cat.pack(side="left")

        self.table_card = tk.Frame(self.main_container, highlightthickness=1, bd=0)
        self.table_card.pack(fill="both", expand=True)
        self.card_frames.append(self.table_card)

        self.table_header_bar = tk.Frame(self.table_card)
        self.table_header_bar.pack(fill="x", padx=14, pady=(8, 4))

        self.table_title_lbl = tk.Label(
            self.table_header_bar, text="EXPENSES LIST", font=("Segoe UI", 9, "bold"), anchor="w"
        )
        self.table_title_lbl.pack(side="left")
        self.card_headers.append(self.table_title_lbl)

        self.table_status_lbl = tk.Label(
            self.table_header_bar, text="Showing 0 expenses", font=("Segoe UI", 9), anchor="e"
        )
        self.table_status_lbl.pack(side="right")

        self.table_frame = tk.Frame(self.table_card)
        self.table_frame.pack(fill="both", expand=True, padx=14, pady=(0, 12))

        self.cols = ("ID", "Title", "Category", "Amount (EGP)", "Date", "Note")
        self.tree = ttk.Treeview(self.table_frame, columns=self.cols, show="headings", selectmode="browse")

        col_specs = [
            ("ID", 65, "center", False),
            ("Title", 220, "w", True),
            ("Category", 120, "center", False),
            ("Amount (EGP)", 130, "e", False),
            ("Date", 115, "center", False),
            ("Note", 280, "w", True),
        ]
        for col, width, anchor, stretch in col_specs:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=width, minwidth=width, anchor=anchor, stretch=stretch)

        self.scroll_y = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.scroll_x = ttk.Scrollbar(self.table_frame, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=self.scroll_y.set, xscrollcommand=self.scroll_x.set)

        self.tree.grid(row=0, column=0, sticky="nsew")
        self.scroll_y.grid(row=0, column=1, sticky="ns")
        self.scroll_x.grid(row=1, column=0, sticky="ew")
        self.table_frame.grid_rowconfigure(0, weight=1)
        self.table_frame.grid_columnconfigure(0, weight=1)

    def _create_kpi_card(self, parent, title, initial_val, initial_sub, padx=(0, 8)):
        card = tk.Frame(parent, highlightthickness=1, bd=0, padx=12, pady=6)
        card.pack(side="left", fill="both", expand=True, padx=padx)
        self.kpi_cards.append(card)

        lbl_title = tk.Label(card, text=title, font=("Segoe UI", 8, "bold"), anchor="w")
        lbl_title.pack(fill="x")
        self.kpi_titles.append(lbl_title)

        row = tk.Frame(card)
        row.pack(fill="x", pady=(2, 0))
        self.kpi_rows.append(row)

        lbl_val = tk.Label(row, text=initial_val, font=("Segoe UI", 11, "bold"), anchor="w")
        lbl_val.pack(side="left")
        self.kpi_values.append(lbl_val)

        lbl_sub = tk.Label(row, text=initial_sub, font=("Segoe UI", 8), anchor="e")
        lbl_sub.pack(side="right", padx=(6, 0))
        self.kpi_subs.append(lbl_sub)

        return lbl_val, lbl_sub

    def _create_action_button(self, parent, text, base_bg, hover_bg, command, padx=(0, 8)):
        btn = tk.Button(
            parent,
            text=text,
            font=("Segoe UI", 10, "bold"),
            bg=base_bg,
            fg="#ffffff",
            activebackground=hover_bg,
            activeforeground="#ffffff",
            relief="flat",
            bd=0,
            pady=8,
            cursor="hand2",
            command=command,
        )
        btn.pack(side="left", fill="x", expand=True, padx=padx)
        btn.bind("<Enter>", lambda _e: btn.config(bg=hover_bg))
        btn.bind("<Leave>", lambda _e: btn.config(bg=base_bg))
        return btn

    def _bind_events(self):
        self.search_var.trace_add("write", lambda *_a: self._call("handle_filter"))
        self.cmb_filter_cat.bind("<<ComboboxSelected>>", lambda _e: self._call("handle_filter"))
        self.tree.bind("<<TreeviewSelect>>", self._on_tree_select)
        self.tree.bind("<Double-1>", self._on_tree_double_click)
        self.tree.bind("<Delete>", lambda _e: self._call("handle_delete", self.selected_expense_id))

    def _call(self, method_name, *args):
        if self.controller and hasattr(self.controller, method_name):
            return getattr(self.controller, method_name)(*args)
        return None

    def _on_tree_select(self, _event):
        selection = self.tree.selection()
        if not selection:
            return
        self.selected_expense_id = int(selection[0])

    def _on_tree_double_click(self, event):
        row_id = self.tree.identify_row(event.y)
        if not row_id:
            return
        self.tree.selection_set(row_id)
        self.selected_expense_id = int(row_id)
        self._call("open_expense_form", True)

    def _toggle_theme(self):
        self.is_dark_mode.set(not self.is_dark_mode.get())
        self.apply_theme()

    def render_expenses(
        self, expenses, total_all, total_shown, max_amt=None, avg_amt=None, category_totals=None
    ):
        if isinstance(max_amt, dict):
            category_totals = max_amt
            max_amt = None

        if max_amt is None or avg_amt is None:
            amounts = [e.amount for e in expenses]
            max_amt = max(amounts) if amounts else 0.0
            avg_amt = (sum(amounts) / len(amounts)) if amounts else 0.0

        if category_totals is None:
            category_totals = {}
            for exp in expenses:
                category_totals[exp.category] = round(
                    category_totals.get(exp.category, 0.0) + exp.amount, 2
                )

        prev_sel = self.selected_expense_id
        self.tree.delete(*self.tree.get_children())

        for idx, exp in enumerate(expenses):
            tag = "evenrow" if idx % 2 == 0 else "oddrow"
            self.tree.insert(
                "",
                "end",
                iid=str(exp.record_id),
                values=(
                    exp.record_id,
                    exp.title,
                    exp.category,
                    f"{exp.amount:,.2f}",
                    exp.expense_date,
                    exp.note,
                ),
                tags=(tag,),
            )

        if prev_sel is not None and self.tree.exists(str(prev_sel)):
            self.tree.selection_set(str(prev_sel))
        else:
            self.selected_expense_id = None

        shown_n = len(expenses)
        self.lbl_total_count.config(text=f"Total Expenses: {total_all:,}")
        self.table_status_lbl.config(text=f"Showing {shown_n:,} of {total_all:,} expenses")

        if shown_n == total_all:
            self.kpi_count_val.config(text=f"{total_all:,} Items")
            self.kpi_count_sub.config(text="All records")
        else:
            self.kpi_count_val.config(text=f"{shown_n:,} / {total_all:,}")
            self.kpi_count_sub.config(text="Filtered")

        self.kpi_total_val.config(text=f"{total_shown:,.2f} EGP")
        self.kpi_total_sub.config(text=f"{shown_n} visible rows")

        self.kpi_max_val.config(text=f"{max_amt:,.2f} EGP")
        self.kpi_max_sub.config(text=f"Avg: {avg_amt:,.2f} EGP")

        if category_totals:
            top_cat = max(category_totals, key=category_totals.get)
            self.kpi_top_cat_val.config(text=top_cat)
            self.kpi_top_cat_sub.config(text=f"{category_totals[top_cat]:,.2f} EGP")
        else:
            self.kpi_top_cat_val.config(text="None")
            self.kpi_top_cat_sub.config(text="0.00 EGP")

    def get_search_keyword(self):
        return self.search_var.get()

    def get_filter_category(self):
        return self.filter_category_var.get()

    def show_status(self, text):
        self.status_label.config(text=text)

    def show_selected_meta(self, _text):
        pass

    def show_error(self, title, message):
        messagebox.showerror(title, message, parent=self.root)

    def show_warning(self, title, message):
        messagebox.showwarning(title, message, parent=self.root)

    def confirm_action(self, title, message):
        return messagebox.askyesno(title, message, parent=self.root)

    def apply_theme(self):
        dark = self.is_dark_mode.get()
        p = DARK_PALETTE if dark else LIGHT_PALETTE
        self.palette = p

        self.btn_theme.config(
            text="Light Mode" if dark else "Dark Mode",
            bg=p["bg_btn_neutral"],
            fg=p["fg_main"],
            activebackground=p["bg_btn_neutral_hover"],
            activeforeground=p["fg_main"],
            highlightbackground=p["border"],
            highlightcolor=p["border"],
        )

        self.root.config(bg=p["bg_main"])
        self.main_container.config(bg=p["bg_main"])
        self.kpi_strip.config(bg=p["bg_main"])

        self.top_bar.config(bg=p["bg_header"])
        self.top_bar_inner.config(bg=p["bg_header"])
        self.top_bar_border.config(bg=p["border"])
        self.title_label.config(bg=p["bg_header"], fg=p["fg_main"])
        self.lbl_total_count.config(bg=p["bg_card"], fg=p["accent"])

        self.footer_frame.config(bg=p["bg_header"])
        self.footer_border.config(bg=p["border"])
        self.status_label.config(bg=p["bg_header"])

        for card in self.card_frames:
            card.config(bg=p["bg_card"], highlightbackground=p["border"], highlightcolor=p["border"])
        for hdr in self.card_headers:
            hdr.config(bg=p["bg_card"], fg=p["fg_muted"])

        self.actions_bar.config(bg=p["bg_card"])

        for card in self.kpi_cards:
            card.config(bg=p["bg_card"], highlightbackground=p["border"], highlightcolor=p["border"])
        for row in self.kpi_rows:
            row.config(bg=p["bg_card"])
        for lbl in self.kpi_titles:
            lbl.config(bg=p["bg_card"], fg=p["fg_muted"])
        for lbl in self.kpi_values:
            lbl.config(bg=p["bg_card"], fg=p["fg_main"])
        for lbl in self.kpi_subs:
            lbl.config(bg=p["bg_card"], fg=p["accent"])

        self.search_frame.config(bg=p["bg_card"])
        self.search_lbl.config(bg=p["bg_card"], fg=p["fg_muted"])
        self.lbl_cat_filter.config(bg=p["bg_card"], fg=p["fg_muted"])
        self.search_ent.config(
            bg=p["bg_input"],
            fg=p["fg_input"],
            insertbackground=p["fg_input"],
            highlightbackground=p["border"],
            highlightcolor=p["accent"],
        )

        self.table_header_bar.config(bg=p["bg_card"])
        self.table_status_lbl.config(bg=p["bg_card"], fg=p["fg_muted"])
        self.table_frame.config(bg=p["bg_card"])

        self.style.theme_use("clam")

        self.style.configure(
            "Treeview",
            background=p["bg_tree"],
            foreground=p["fg_main"],
            fieldbackground=p["bg_tree"],
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        self.style.configure(
            "Treeview.Heading",
            background=p["bg_tree_head"],
            foreground=p["fg_main"],
            font=("Segoe UI", 10, "bold"),
            relief="flat",
            padding=(8, 6),
        )
        self.style.map(
            "Treeview.Heading",
            background=[("active", p["bg_tree_head_hover"])],
        )
        self.style.map(
            "Treeview",
            background=[("selected", p["bg_tree_sel"])],
            foreground=[("selected", p["fg_tree_sel"])],
        )
        self.tree.tag_configure("evenrow", background=p["bg_tree"])
        self.tree.tag_configure("oddrow", background=p["bg_tree_alt"])

        self.style.configure(
            "TCombobox",
            fieldbackground=p["bg_input"],
            background=p["bg_card"],
            foreground=p["fg_main"],
            arrowcolor=p["fg_main"],
            bordercolor=p["border"],
            lightcolor=p["border"],
            darkcolor=p["border"],
            padding=4,
        )
        self.style.map(
            "TCombobox",
            fieldbackground=[("readonly", p["bg_input"])],
            foreground=[("readonly", p["fg_main"])],
            selectbackground=[("readonly", p["bg_input"])],
            selectforeground=[("readonly", p["fg_main"])],
            background=[("readonly", p["bg_card"]), ("active", p["bg_btn_neutral_hover"])],
        )
        self.root.option_add("*TCombobox*Listbox.background", p["bg_card"])
        self.root.option_add("*TCombobox*Listbox.foreground", p["fg_main"])
        self.root.option_add("*TCombobox*Listbox.selectBackground", p["bg_tree_sel"])
        self.root.option_add("*TCombobox*Listbox.selectForeground", p["fg_tree_sel"])

        self.style.configure(
            "Vertical.TScrollbar",
            background=p["scroll_thumb"],
            troughcolor=p["scroll_trough"],
            bordercolor=p["scroll_trough"],
            arrowcolor=p["fg_muted"],
        )
        self.style.configure(
            "Horizontal.TScrollbar",
            background=p["scroll_thumb"],
            troughcolor=p["scroll_trough"],
            bordercolor=p["scroll_trough"],
            arrowcolor=p["fg_muted"],
        )
        self.style.map(
            "Vertical.TScrollbar",
            background=[("active", p["scroll_thumb_hover"])],
        )
        self.style.map(
            "Horizontal.TScrollbar",
            background=[("active", p["scroll_thumb_hover"])],
        )