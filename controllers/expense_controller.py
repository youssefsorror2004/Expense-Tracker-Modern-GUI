from datetime import date
import tkinter as tk
from tkinter import messagebox, ttk
from views.main_view import CATEGORIES


class ExpenseController:
    def __init__(self, manager, view):
        self.manager = manager
        self.view = view
        self.form_win = None
        self.view.set_controller(self)

    def initialize(self):
        try:
            self.manager.load_expenses()
            self.handle_filter()
            self.view.show_status("Connected to MySQL database.")
        except Exception as exc:
            self.view.show_error("Database Error", str(exc))

    def handle_filter(self):
        keyword = self.view.get_search_keyword()
        category = self.view.get_filter_category()

        filtered = self.manager.filter_expenses(keyword=keyword, category=category)
        filtered.sort(key=lambda e: (str(e.expense_date), e.record_id or 0), reverse=True)

        total_all = len(self.manager.get_all_expenses())
        total_shown = self.manager.calculate_total(filtered)
        amounts = [e.amount for e in filtered]
        max_amt = max(amounts) if amounts else 0.0
        avg_amt = (sum(amounts) / len(amounts)) if amounts else 0.0

        cat_totals = {}
        for exp in filtered:
            cat_totals[exp.category] = round(cat_totals.get(exp.category, 0.0) + exp.amount, 2)

        self.view.render_expenses(filtered, total_all, total_shown, max_amt, avg_amt, cat_totals)

    def open_expense_form(self, edit_mode=False):
        target_id = self.view.selected_expense_id if edit_mode else None
        if edit_mode and target_id is None:
            self.view.show_warning("No Selection", "Please select an expense from the table first.")
            return

        existing = self.manager.get_expense_by_id(target_id) if edit_mode else None
        if edit_mode and existing is None:
            self.view.show_warning("Not Found", "Selected expense could not be found.")
            return

        if self.form_win and self.form_win.winfo_exists():
            self.form_win.destroy()

        p = self.view.palette
        dialog = tk.Toplevel(self.view.root)
        self.form_win = dialog
        dialog.title("Edit Expense" if edit_mode else "Add New Expense")
        dialog.geometry("460x450")
        dialog.minsize(420, 420)
        dialog.config(bg=p["bg_main"])

        container = tk.Frame(dialog, bg=p["bg_main"], padx=24, pady=18)
        container.pack(fill="both", expand=True)

        tk.Label(
            container,
            text="EDIT EXPENSE DETAILS" if edit_mode else "ADD NEW EXPENSE",
            font=("Segoe UI", 12, "bold"),
            bg=p["bg_main"],
            fg=p["fg_main"],
        ).pack(anchor="w", pady=(0, 12))

        title_var = tk.StringVar(value=existing.title if existing else "")
        category_var = tk.StringVar(value=existing.category if existing else CATEGORIES[0])
        amount_var = tk.StringVar(value=f"{existing.amount:.2f}" if existing else "")
        date_var = tk.StringVar(
            value=str(existing.expense_date) if existing else date.today().strftime("%Y-%m-%d")
        )
        note_var = tk.StringVar(value=existing.note if existing else "")

        def styled_entry(var):
            return tk.Entry(
                container,
                textvariable=var,
                font=("Segoe UI", 10),
                bg=p["bg_input"],
                fg=p["fg_input"],
                insertbackground=p["fg_input"],
                relief="flat",
                bd=0,
                highlightthickness=1,
                highlightbackground=p["border"],
                highlightcolor=p["accent"],
            )

        def add_field(label_text, widget):
            tk.Label(
                container, text=label_text, font=("Segoe UI", 9, "bold"), bg=p["bg_main"], fg=p["fg_muted"]
            ).pack(anchor="w", pady=(8, 3))
            widget.pack(fill="x", ipady=5)

        ent_title = styled_entry(title_var)
        add_field("Title:", ent_title)

        cmb_cat = ttk.Combobox(
            container, textvariable=category_var, values=CATEGORIES, state="readonly", font=("Segoe UI", 10)
        )
        add_field("Category:", cmb_cat)

        ent_amount = styled_entry(amount_var)
        add_field("Amount (EGP):", ent_amount)

        ent_date = styled_entry(date_var)
        add_field("Date (YYYY-MM-DD):", ent_date)

        ent_note = styled_entry(note_var)
        add_field("Note:", ent_note)

        def save_and_close(_event=None):
            try:
                if edit_mode:
                    self.manager.update_expense(
                        target_id,
                        title_var.get(),
                        category_var.get(),
                        amount_var.get(),
                        date_var.get(),
                        note_var.get(),
                    )
                    self.view.show_status(f"Expense #{target_id} updated.")
                else:
                    saved = self.manager.add_expense(
                        title_var.get(),
                        category_var.get(),
                        amount_var.get(),
                        date_var.get(),
                        note_var.get(),
                    )
                    self.view.show_status(f"Added '{saved.title}' ({saved.amount:,.2f} EGP).")
                self.handle_filter()
                dialog.destroy()
            except Exception as exc:
                messagebox.showerror("Error", str(exc), parent=dialog)

        btn_bar = tk.Frame(container, bg=p["bg_main"])
        btn_bar.pack(fill="x", pady=(18, 0))

        tk.Button(
            btn_bar,
            text="Cancel",
            font=("Segoe UI", 9, "bold"),
            bg=p["bg_btn_neutral"],
            fg=p["fg_main"],
            activebackground=p["bg_btn_neutral_hover"],
            activeforeground=p["fg_main"],
            relief="flat",
            bd=0,
            highlightthickness=1,
            highlightbackground=p["border"],
            padx=16,
            pady=8,
            cursor="hand2",
            command=dialog.destroy,
        ).pack(side="right", padx=(8, 0))

        tk.Button(
            btn_bar,
            text="Update Expense" if edit_mode else "Save Expense",
            font=("Segoe UI", 10, "bold"),
            bg="#10b981",
            fg="#ffffff",
            activebackground="#059669",
            activeforeground="#ffffff",
            relief="flat",
            bd=0,
            padx=18,
            pady=8,
            cursor="hand2",
            command=save_and_close,
        ).pack(side="right")

        dialog.bind("<Return>", save_and_close)
        dialog.bind("<Escape>", lambda _e: dialog.destroy())

        dialog.update_idletasks()
        w, h = 460, 450
        x = self.view.root.winfo_rootx() + (self.view.root.winfo_width() - w) // 2
        y = self.view.root.winfo_rooty() + (self.view.root.winfo_height() - h) // 2
        dialog.geometry(f"{w}x{h}+{max(0, x)}+{max(0, y)}")
        ent_title.focus_set()

    def handle_delete(self, expense_id):
        if expense_id is None:
            self.view.show_warning("No Selection", "Please select an expense to delete.")
            return
        if not self.view.confirm_action("Confirm Delete", "Are you sure you want to delete this expense?"):
            return
        try:
            removed = self.manager.delete_expense(expense_id)
            self.view.selected_expense_id = None
            self.handle_filter()
            self.view.show_status(f"Deleted '{removed.title}'.")
        except Exception as exc:
            self.view.show_error("Delete Failed", str(exc))

    def handle_undo(self):
        try:
            message = self.manager.undo_last_action()
            if message is None:
                self.view.show_status("Nothing to undo.")
                return
            self.handle_filter()
            self.view.show_status(message)
        except Exception as exc:
            self.view.show_error("Undo Failed", str(exc))

    def open_yearly_chart(self):
        expenses = self.manager.get_all_expenses()
        yearly_data = {}

        for exp in expenses:
            parts = str(exp.expense_date).split("-")
            if len(parts) >= 2:
                yr = parts[0]
                try:
                    mo = int(parts[1])
                except ValueError:
                    continue
                if 1 <= mo <= 12:
                    if yr not in yearly_data:
                        yearly_data[yr] = [0.0] * 12
                    yearly_data[yr][mo - 1] = round(yearly_data[yr][mo - 1] + exp.amount, 2)

        current_year = str(date.today().year)
        years = sorted(yearly_data.keys(), reverse=True) if yearly_data else [current_year]

        p = self.view.palette
        win = tk.Toplevel(self.view.root)
        win.title("Yearly Spending Chart")
        win.geometry("780x480")
        win.minsize(640, 400)
        win.config(bg=p["bg_main"])

        top_bar = tk.Frame(win, bg=p["bg_main"])
        top_bar.pack(fill="x", padx=20, pady=(16, 10))

        tk.Label(
            top_bar, text="Year:", font=("Segoe UI", 10, "bold"), bg=p["bg_main"], fg=p["fg_muted"]
        ).pack(side="left", padx=(0, 8))

        year_var = tk.StringVar(value=years[0])
        cmb_year = ttk.Combobox(
            top_bar,
            textvariable=year_var,
            values=years,
            state="readonly",
            width=8,
            font=("Segoe UI", 10),
        )
        cmb_year.pack(side="left")

        total_lbl = tk.Label(
            top_bar,
            text="",
            font=("Segoe UI", 12, "bold"),
            bg=p["bg_main"],
            fg=p["accent"],
        )
        total_lbl.pack(side="right")

        canvas = tk.Canvas(
            win,
            bg=p["bg_card"],
            highlightthickness=1,
            highlightbackground=p["border"],
            bd=0,
        )
        canvas.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

        def draw_chart(_event=None):
            canvas.delete("all")
            selected_year = year_var.get()
            values = yearly_data.get(selected_year, [0.0] * 12)
            year_total = sum(values)
            total_lbl.config(text=f"Total in {selected_year}: {year_total:,.2f} EGP")

            w = max(canvas.winfo_width(), 600)
            h = max(canvas.winfo_height(), 300)

            if year_total <= 0:
                canvas.create_text(
                    w // 2,
                    h // 2,
                    text=f"No expenses recorded for {selected_year}",
                    font=("Segoe UI", 11, "bold"),
                    fill=p["fg_muted"],
                )
                return

            pad_left = 70
            pad_right = 24
            pad_top = 34
            pad_bottom = 42
            chart_w = max(100, w - pad_left - pad_right)
            chart_h = max(100, h - pad_top - pad_bottom)
            max_val = max(values)

            steps = 4
            for i in range(steps + 1):
                ratio = i / steps
                y = pad_top + chart_h - (ratio * chart_h)
                grid_val = max_val * ratio
                canvas.create_line(
                    pad_left, y, pad_left + chart_w, y, fill=p["border"], dash=(2, 3)
                )
                canvas.create_text(
                    pad_left - 10,
                    y,
                    text=f"{grid_val:,.0f}",
                    font=("Segoe UI", 8),
                    fill=p["fg_muted"],
                    anchor="e",
                )

            slot_w = chart_w / 12
            bar_w = max(14, slot_w * 0.56)
            base_y = pad_top + chart_h

            for idx, val in enumerate(values):
                cx = pad_left + idx * slot_w + slot_w / 2
                bar_h = (val / max_val) * chart_h if max_val > 0 else 0
                x1 = cx - bar_w / 2
                x2 = cx + bar_w / 2
                y1 = base_y - bar_h

                if val > 0:
                    canvas.create_rectangle(x1, y1, x2, base_y, fill=p["accent"], outline="")
                    canvas.create_text(
                        cx,
                        y1 - 10,
                        text=f"{val:,.0f}",
                        font=("Segoe UI", 8, "bold"),
                        fill=p["fg_main"],
                    )

                canvas.create_text(
                    cx,
                    base_y + 18,
                    text=months[idx],
                    font=("Segoe UI", 9, "bold"),
                    fill=p["fg_muted"],
                )

        cmb_year.bind("<<ComboboxSelected>>", draw_chart)
        canvas.bind("<Configure>", draw_chart)
        win.bind("<Escape>", lambda _e: win.destroy())

        win.update_idletasks()
        w, h = 780, 480
        x = self.view.root.winfo_rootx() + (self.view.root.winfo_width() - w) // 2
        y = self.view.root.winfo_rooty() + (self.view.root.winfo_height() - h) // 2
        win.geometry(f"{w}x{h}+{max(0, x)}+{max(0, y)}")
        draw_chart()