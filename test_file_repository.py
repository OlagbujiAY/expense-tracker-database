
from app.models.expense import Expense
from app.models.category import Category
from app.repositories.file_repository import FileRepository


def test_save_and_load_expenses(tmp_path):
    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")

    expense1 = Expense(5000, food, "2026-12-07")
    expense2 = Expense(2000, transport, "2026-12-07")

    repository = FileRepository()

    # Use a temporary file instead of the actual expenses.json
    repository.file_path = tmp_path / "expenses.json"

    repository.save_expenses([expense1, expense2])

    loaded_expenses = repository.load_expenses()

    assert len(loaded_expenses) == 2
    assert loaded_expenses[0].amount == 5000
    assert loaded_expenses[0].category.name == "Food"
    assert loaded_expenses[1].amount == 2000
    assert loaded_expenses[1].category.name == "Transport"


def test_load_expenses_when_file_does_not_exist(tmp_path):
    repository = FileRepository()

    repository.file_path = tmp_path / "missing_expenses.json"

    loaded_expenses = repository.load_expenses()

    assert loaded_expenses == []


def test_saved_expenses_preserve_total(tmp_path):
    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")

    expenses = [
        Expense(5000, food, "2026-12-07"),
        Expense(2000, transport, "2026-12-07")
    ]

    repository = FileRepository()
    repository.file_path = tmp_path / "expenses.json"

    repository.save_expenses(expenses)

    loaded_expenses = repository.load_expenses()

    total = sum(expense.amount for expense in loaded_expenses)

    assert total == 7000
