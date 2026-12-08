
from datetime import date


class ExpenseService:
    def __init__(self, repository=None):
        self.repository = repository

        if self.repository:
            self.expenses = self.repository.load_expenses()
        else:
            self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)
        return expense

    def get_all_expenses(self):
        return self.expenses

    def get_total_expenses(self):
        return sum(expense.amount for expense in self.expenses)

    def filter_by_category(self, category_name):
        return [
            expense for expense in self.expenses
            if expense.category.name.lower() == category_name.lower()
        ]

    def filter_by_date_range(self, start_date, end_date):
        if isinstance(start_date, str):
            start_date = date.fromisoformat(start_date)

        if isinstance(end_date, str):
            end_date = date.fromisoformat(end_date)

        return [
            expense for expense in self.expenses
            if start_date <= expense.expense_date <= end_date
        ]

    def save_expenses(self):
        if self.repository is None:
            raise ValueError("No storage repository has been configured.")

        self.repository.save_expenses(self.expenses)
