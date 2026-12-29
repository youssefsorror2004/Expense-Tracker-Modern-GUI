class User:
    """Represents an application user."""

    def __init__(self, username, monthly_budget=0.0, user_id=1):
        self.user_id = user_id
        self.username = username.strip()
        self._monthly_budget = max(0.0, float(monthly_budget))

    @property
    def monthly_budget(self):
        return self._monthly_budget

    @monthly_budget.setter
    def monthly_budget(self, value):
        val = float(value)
        if val < 0:
            raise ValueError("Monthly budget cannot be negative.")
        self._monthly_budget = round(val, 2)
