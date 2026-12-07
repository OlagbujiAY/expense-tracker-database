
from datetime import date


class Expense:
    def __init__(self, amount, category, expense_date=None):
        self.amount = float(amount)
        self.category = category
        self.expense_date = expense_date or date.today()

    def __str__(self):
        return (
            f"{self.expense_date} - "
            f"{self.category} - "
            f"{self.amount:.2f}"
        )
