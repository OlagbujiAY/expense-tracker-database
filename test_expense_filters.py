
from datetime import date

from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService


def create_expense_service():
    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")
    education = Category("Education", "Educational expenses")

    expense_service = ExpenseService()

    expense_service.add_expense(Expense(5000, food, "2026-12-01"))
    expense_service.add_expense(Expense(2000, transport, "2026-12-03"))
    expense_service.add_expense(Expense(3000, food, "2026-12-05"))
    expense_service.add_expense(Expense(10000, education, "2026-12-07"))

    return expense_service


def test_filter_by_category():
    expense_service = create_expense_service()

    food_expenses = expense_service.filter_by_category("Food")

    assert len(food_expenses) == 2
    assert all(expense.category.name == "Food" for expense in food_expenses)


def test_filter_by_category_is_case_insensitive():
    expense_service = create_expense_service()

    food_expenses = expense_service.filter_by_category("food")

    assert len(food_expenses) == 2


def test_filter_by_date_range():
    expense_service = create_expense_service()

    date_expenses = expense_service.filter_by_date_range(
        date(2026, 12, 1),
        date(2026, 12, 5)
    )

    assert len(date_expenses) == 3
    assert sum(expense.amount for expense in date_expenses) == 10000
