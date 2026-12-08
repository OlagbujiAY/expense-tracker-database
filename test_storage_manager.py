
from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService
from app.repositories.storage_manager import StorageManager


def test_storage_manager_file_storage(tmp_path):
    storage = StorageManager("file")

    # Use a temporary JSON file to protect real expense data
    storage.file_repository.file_path = tmp_path / "expenses.json"

    service = ExpenseService(storage)

    food = Category("Food", "Expenses related to meals")
    expense = Expense(5000, food, "2026-12-07")

    service.add_expense(expense)
    service.save_expenses()

    # Load the saved expense through a new service
    new_service = ExpenseService(storage)

    expenses = new_service.get_all_expenses()

    assert len(expenses) == 1
    assert expenses[0].amount == 5000
    assert expenses[0].category.name == "Food"
    assert new_service.get_total_expenses() == 5000


def test_storage_manager_invalid_storage_type():
    try:
        StorageManager("invalid")
    except ValueError:
        assert True
    else:
        assert False, "Expected ValueError for invalid storage type"
