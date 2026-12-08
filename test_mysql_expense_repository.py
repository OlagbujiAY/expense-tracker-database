from datetime import date

from app.models.expense import Expense
from app.repositories.mysql_expense_repository import (
    MySQLExpenseRepository
)

def test_save_and_retrieve_expense():
    repository = MySQLExpenseRepository()

    # Record all the existing IDs so we can identify our test record.
    existing_ids = {
        item["id"] for item in repository.get_all_expenses()
    }

    test_amount = 987654.32
    test_date = date(2026, 12, 8)

    expense = Expense(
        amount=test_amount,
        category="Food",
        expense_date=test_date
    )

    try:
        saved = repository.save_expense(expense)

        assert saved is True, "Expense was not saved to MySQL."

        expenses = repository.get_all_expenses()

        test_records = [
            item for item in expenses
            if item["id"] not in existing_ids
            and float(item["amount"]) == test_amount
            and item["category"] == "Food"
            and item["expense_date"] == test_date
        ]

        assert len(test_records) == 1

        saved_expense = test_records[0]

        assert float(saved_expense["amount"]) == test_amount
        assert saved_expense["category"] == "Food"
        assert saved_expense["expense_date"] == test_date

    finally:
        # Remove only the test record created by this test.
        expenses = repository.get_all_expenses()

        for item in expenses:
            if (
                item["id"] not in existing_ids
                and float(item["amount"]) == test_amount
                and item["category"] == "Food"
                and item["expense_date"] == test_date
            ):
                repository.delete_expense(item["id"])
