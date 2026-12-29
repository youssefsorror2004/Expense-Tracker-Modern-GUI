from database.db_connection import DatabaseConnection
from models.expense import Expense


class ExpenseRepository:
    """
    Repository Pattern:
    Separates all MySQL CRUD queries from business logic and the GUI.
    """

    def __init__(self, db_connection=None):
        self._db = db_connection or DatabaseConnection()

    def get_all(self, user_id=1):
        conn = self._db.get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT expense_id, user_id, title, category, amount, expense_date, note
                FROM expenses
                WHERE user_id = %s
                ORDER BY expense_date DESC, expense_id DESC
            """
            cursor.execute(query, (user_id,))
            rows = cursor.fetchall()
            return [
                Expense(
                    record_id=row["expense_id"],
                    user_id=row["user_id"],
                    title=row["title"],
                    category=row["category"],
                    amount=float(row["amount"]),
                    expense_date=str(row["expense_date"]),
                    note=row["note"] or "",
                )
                for row in rows
            ]
        finally:
            cursor.close()

    def insert(self, expense):
        conn = self._db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO expenses (user_id, title, category, amount, expense_date, note)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (
                expense.user_id,
                expense.title,
                expense.category,
                expense.amount,
                expense.expense_date,
                expense.note,
            )
            cursor.execute(query, values)
            conn.commit()
            expense.record_id = cursor.lastrowid
            return expense
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()

    def update(self, expense):
        conn = self._db.get_connection()
        cursor = conn.cursor()
        try:
            query = """
                UPDATE expenses
                SET title = %s, category = %s, amount = %s, expense_date = %s, note = %s
                WHERE expense_id = %s AND user_id = %s
            """
            values = (
                expense.title,
                expense.category,
                expense.amount,
                expense.expense_date,
                expense.note,
                expense.record_id,
                expense.user_id,
            )
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()

    def delete(self, expense_id, user_id=1):
        conn = self._db.get_connection()
        cursor = conn.cursor()
        try:
            query = "DELETE FROM expenses WHERE expense_id = %s AND user_id = %s"
            cursor.execute(query, (expense_id, user_id))
            conn.commit()
            return cursor.rowcount > 0
        except Exception:
            conn.rollback()
            raise
        finally:
            cursor.close()
