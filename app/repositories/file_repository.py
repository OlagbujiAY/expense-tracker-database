
import json
from pathlib import Path

from app.models.expense import Expense
from app.models.category import Category


class FileRepository:
    def __init__(self):
        project_root = Path(__file__).resolve().parents[2]
        self.file_path = project_root / "data" / "expenses.json"

    def save_expenses(self, expenses):
        data = []

        for expense in expenses:
            data.append({
                "amount": expense.amount,
                "category": expense.category.name,
                "description": expense.category.description,
                "date": str(expense.expense_date)
            })

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        print("Expenses saved successfully!")

    def load_expenses(self):
        if not self.file_path.exists():
            return []

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        expenses = []

        for item in data:
            category = Category(
                item["category"],
                item["description"]
            )

            expense = Expense(
                item["amount"],
                category,
                item["date"]
            )

            expenses.append(expense)

        return expenses
