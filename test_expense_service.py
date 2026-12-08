
from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService


def test_add_expense():
    food = Category("Food", "Expenses related to meals")
    expense1 = Expense(5000, food, "2026-12-07")

    expense_service = ExpenseService()
    expense_service.add_expense(expense1)

    assert len(expense_service.get_all_expenses()) == 1


def test_get_all_expenses():
    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")

    expense1 = Expense(5000, food, "2026-12-07")
    expense2 = Expense(2000, transport, "2026-12-07")

    expense_service = ExpenseService()
    expense_service.add_expense(expense1)
    expense_service.add_expense(expense2)

    expenses = expense_service.get_all_expenses()

    assert len(expenses) == 2
    assert expenses[0].amount == 5000
    assert expenses[1].amount == 2000


def test_get_total_expenses():
    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")

    expense1 = Expense(5000, food, "2026-12-07")
    expense2 = Expense(2000, transport, "2026-12-07")

    expense_service = ExpenseService()
    expense_service.add_expense(expense1)
    expense_service.add_expense(expense2)

    assert expense_service.get_total_expenses() == 7000
