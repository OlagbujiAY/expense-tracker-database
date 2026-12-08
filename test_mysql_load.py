from app.repositories.mysql_expense_repository import (
    MySQLExpenseRepository
)

from app.models.expense import Expense
from app.models.category import Category


def test_load_expenses_as_objects():
    repository = MySQLExpenseRepository()

    expenses = repository.load_expenses()

    assert isinstance(expenses, list)

    for expense in expenses:
        assert isinstance(expense, Expense)
        assert isinstance(expense.category, Category)
        assert isinstance(expense.amount, float)
        assert expense.category.name != ""
        assert expense.expense_date is not None
        assert isinstance(expense.category.description, str)
