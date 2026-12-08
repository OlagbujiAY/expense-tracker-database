
from app.models.expense import Expense
from app.models.category import Category


def test_expense_creation():
    food = Category("Food", "Expenses related to meals")

    expense1 = Expense(5000, food, "2026-12-07")

    assert expense1.amount == 5000
    assert expense1.category.name == "Food"
    assert expense1.category.description == "Expenses related to meals"
    assert str(expense1.expense_date) == "2026-12-07"


def test_expense_string_representation():
    food = Category("Food", "Expenses related to meals")

    expense1 = Expense(5000, food, "2026-12-07")

    assert str(expense1) == "2026-12-07 - Food - 5000.00"
