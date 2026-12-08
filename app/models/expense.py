
from datetime import date, datetime


class Expense:
    def __init__(self, amount, category, expense_date=None):
        self.amount = float(amount)
        self.category = category

        if expense_date is None:
            self.expense_date = date.today()

        elif isinstance(expense_date, str):
            self.expense_date = date.fromisoformat(expense_date)

        elif isinstance(expense_date, datetime):
            self.expense_date = expense_date.date()

        else:
            self.expense_date = expense_date

    def __str__(self):
        return (
            f"{self.expense_date} - "
            f"{self.category} - "
            f"{self.amount:.2f}"
        )
