from datetime import date

from app.models.expense import Expense
from app.repositories.mysql_expense_repository import (
    MySQLExpenseRepository
)


def test_delete_expense():
    repository = MySQLExpenseRepository()

    existing_ids = {
        item["id"] for item in repository.get_all_expenses()
    }

    test_amount = 987655.43
    test_date = date(2026, 12, 8)

    expense_id = None

    try:
        # Create a test expense.
        expense = Expense(
            amount=test_amount,
            category="Food",
            expense_date=test_date
        )

        saved = repository.save_expense(expense)

        assert saved is True

        # Find the newly created expense.
        expenses = repository.get_all_expenses()

        test_records = [
            item for item in expenses
            if item["id"] not in existing_ids
            and float(item["amount"]) == test_amount
            and item["category"] == "Food"
            and item["expense_date"] == test_date
        ]

        assert len(test_records) == 1

        expense_id = test_records[0]["id"]

        # Delete the test expense.
        deleted = repository.delete_expense(expense_id)

        assert deleted is True

        # Confirm the expense no longer exists.
        remaining_expenses = repository.get_all_expenses()

        remaining_ids = {
            item["id"] for item in remaining_expenses
        }

        assert expense_id not in remaining_ids

    finally:
        # Safety cleanup if the test fails before deletion.
        if expense_id is not None:
            repository.delete_expense(expense_id)
