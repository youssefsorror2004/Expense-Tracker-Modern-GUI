from datetime import date, datetime
from models.base_record import BaseRecord


class Expense(BaseRecord):
    """Represents a single expense record."""

    def __init__(
        self,
        title,
        category,
        amount,
        expense_date=None,
        note="",
        user_id=1,
        record_id=None,
        created_at=None,
    ):
        super().__init__(record_id=record_id, created_at=created_at)
        self.user_id = user_id
        self.title = title.strip() if isinstance(title, str) else ""
        self.category = category.strip() if isinstance(category, str) else ""
        self._amount = 0.0
        self.amount = amount  # Uses setter for validation
        self.expense_date = expense_date or date.today().strftime("%Y-%m-%d")
        self.note = note.strip() if isinstance(note, str) else ""

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        try:
            numeric_val = float(value)
        except (TypeError, ValueError):
            raise ValueError("Amount must be a valid number.")
        if numeric_val <= 0:
            raise ValueError("Amount must be greater than zero.")
        self._amount = round(numeric_val, 2)

    def validate(self):
        if not self.title:
            raise ValueError("Expense title cannot be empty.")
        if not self.category:
            raise ValueError("Please choose or enter a category.")
        if self._amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        # Validate YYYY-MM-DD date format
        if isinstance(self.expense_date, str):
            try:
                datetime.strptime(self.expense_date, "%Y-%m-%d")
            except ValueError:
                raise ValueError("Date must be in YYYY-MM-DD format.")
        return True

    def to_dict(self):
        return {
            "expense_id": self.record_id,
            "user_id": self.user_id,
            "title": self.title,
            "category": self.category,
            "amount": self.amount,
            "expense_date": str(self.expense_date),
            "note": self.note,
        }
