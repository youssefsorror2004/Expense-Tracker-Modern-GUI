from models.expense import Expense


class ExpenseManager:
    """
    Business logic layer for managing expenses.
    Uses three data structures:
    - List (`_expenses`): stores loaded Expense objects in display order.
    - Dictionary (`_expense_by_id`): O(1) lookup by expense_id, plus category totals.
    - Stack (`_undo_stack`): LIFO history for undoing the most recent add/delete action.
    """

    def __init__(self, repository, user_id=1):
        self._repository = repository
        self.user_id = user_id
        self._expenses = []          # List
        self._expense_by_id = {}     # Dictionary
        self._undo_stack = []        # Stack (LIFO)

    def load_expenses(self):
        """Reload all expenses from MySQL and rebuild in-memory structures."""
        self._expenses = self._repository.get_all(self.user_id)
        self._expense_by_id = {exp.record_id: exp for exp in self._expenses}
        return list(self._expenses)

    def get_all_expenses(self):
        return list(self._expenses)

    def get_expense_by_id(self, expense_id):
        """Fast O(1) lookup using the dictionary index."""
        return self._expense_by_id.get(expense_id)

    def add_expense(self, title, category, amount, expense_date, note="", record_undo=True):
        expense = Expense(
            title=title,
            category=category,
            amount=amount,
            expense_date=expense_date,
            note=note,
            user_id=self.user_id,
        )
        expense.validate()
        saved = self._repository.insert(expense)
        self._expenses.insert(0, saved)
        self._expense_by_id[saved.record_id] = saved

        if record_undo:
            self._undo_stack.append({"action": "add", "expense": saved})
        return saved

    def update_expense(self, expense_id, title, category, amount, expense_date, note=""):
        existing = self.get_expense_by_id(expense_id)
        if existing is None:
            raise ValueError(f"Expense #{expense_id} was not found.")

        updated = Expense(
            record_id=expense_id,
            user_id=self.user_id,
            title=title,
            category=category,
            amount=amount,
            expense_date=expense_date,
            note=note,
        )
        updated.validate()
        self._repository.update(updated)

        # Update both in-memory structures
        self._expense_by_id[expense_id] = updated
        for idx, item in enumerate(self._expenses):
            if item.record_id == expense_id:
                self._expenses[idx] = updated
                break
        return updated

    def delete_expense(self, expense_id, record_undo=True):
        existing = self.get_expense_by_id(expense_id)
        if existing is None:
            raise ValueError(f"Expense #{expense_id} was not found.")

        self._repository.delete(expense_id, self.user_id)
        self._expense_by_id.pop(expense_id, None)
        self._expenses = [e for e in self._expenses if e.record_id != expense_id]

        if record_undo:
            self._undo_stack.append({"action": "delete", "expense": existing})
        return existing

    def undo_last_action(self):
        """Pop the most recent action from the stack and reverse it."""
        if not self._undo_stack:
            return None

        last = self._undo_stack.pop()
        action = last["action"]
        exp = last["expense"]

        if action == "add":
            self.delete_expense(exp.record_id, record_undo=False)
            return f"Undid adding '{exp.title}'."
        if action == "delete":
            self.add_expense(
                title=exp.title,
                category=exp.category,
                amount=exp.amount,
                expense_date=exp.expense_date,
                note=exp.note,
                record_undo=False,
            )
            return f"Restored deleted expense '{exp.title}'."
        return None

    def filter_expenses(self, keyword="", category="All"):
        keyword_clean = keyword.strip().lower()
        results = []
        for exp in self._expenses:
            if category and category != "All" and exp.category != category:
                continue
            if keyword_clean:
                haystack = f"{exp.title} {exp.category} {exp.note}".lower()
                if keyword_clean not in haystack:
                    continue
            results.append(exp)
        return results

    def calculate_total(self, expenses=None):
        items = self._expenses if expenses is None else expenses
        return round(sum(exp.amount for exp in items), 2)

    def calculate_category_totals(self):
        """Return a dictionary mapping each category to its total spending."""
        totals = {}
        for exp in self._expenses:
            totals[exp.category] = round(totals.get(exp.category, 0.0) + exp.amount, 2)
        return totals
