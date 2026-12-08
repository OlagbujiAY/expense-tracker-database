from datetime import date

from app.repositories.mysql_expense_repository import (
    MySQLExpenseRepository
)
from app.models.expense import Expense
from app.models.category import Category


def test_update_expense():
    repository = MySQLExpenseRepository()

    existing_ids = {
        item["id"] for item in repository.get_all_expenses()
    }

    original_amount = 987653.21
    updated_amount = 987654.32

    original_date = date(2026, 12, 8)
    updated_date = date(2026, 12, 7)

    expense_id = None

    try:
        # Create a test expense.
        expense = Expense(
            amount=original_amount,
            category=Category("Food"),
            expense_date=original_date
        )

        saved = repository.save_expense(expense)

        assert saved is True

        # Identify the newly inserted test expense.
        expenses = repository.get_all_expenses()

        test_records = [
            item for item in expenses
            if item["id"] not in existing_ids
            and float(item["amount"]) == original_amount
            and item["category"] == "Food"
            and item["expense_date"] == original_date
        ]

        assert len(test_records) == 1

        expense_id = test_records[0]["id"]

        # Update the test expense.
        updated_expense = Expense(
            amount=updated_amount,
            category=Category("Food"),
            expense_date=updated_date
        )

        success = repository.update_expense(
            expense_id,
            updated_expense
        )

        assert success is True

        # Verify the updated record.
        expenses = repository.get_all_expenses()

        updated_record = next(
            item for item in expenses
            if item["id"] == expense_id
        )

        assert float(updated_record["amount"]) == updated_amount
        assert updated_record["category"] == "Food"
        assert updated_record["expense_date"] == updated_date

    finally:
        # Delete only the test expense.
        if expense_id is not None:
            repository.delete_expense(expense_id)
