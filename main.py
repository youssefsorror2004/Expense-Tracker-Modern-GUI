import tkinter as tk
from database.db_connection import DatabaseConnection
from database.expense_repository import ExpenseRepository
from services.expense_manager import ExpenseManager
from controllers.expense_controller import ExpenseController
from views.main_view import MainView


def main():
    root = tk.Tk()

    db = DatabaseConnection()
    repository = ExpenseRepository(db)
    manager = ExpenseManager(repository, user_id=1)
    view = MainView(root)
    controller = ExpenseController(manager, view)

    controller.initialize()

    def on_close():
        db.close()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", on_close)
    root.mainloop()


if __name__ == "__main__":
    main()
