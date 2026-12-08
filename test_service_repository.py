
from app.models.expense import Expense
from app.models.category import Category
from app.repositories.file_repository import FileRepository
from app.services.expense_service import ExpenseService


def test_service_saves_and_loads_expenses(tmp_path):
    repository = FileRepository()
    repository.file_path = tmp_path / "expenses.json"

    food = Category("Food", "Expenses related to meals")
    transport = Category("Transport", "Transportation expenses")

    expense1 = Expense(5000, food, "2026-12-07")
    expense2 = Expense(2000, transport, "2026-12-07")

    expense_service = ExpenseService(repository)

    expense_service.add_expense(expense1)
    expense_service.add_expense(expense2)

    expense_service.save_expenses()

    # Create a new service to test loading from the saved file
    new_service = ExpenseService(repository)

    loaded_expenses = new_service.get_all_expenses()

    assert len(loaded_expenses) == 2
    assert loaded_expenses[0].amount == 5000
    assert loaded_expenses[1].amount == 2000
    assert new_service.get_total_expenses() == 7000


def test_service_starts_empty_when_repository_has_no_data(tmp_path):
    repository = FileRepository()
    repository.file_path = tmp_path / "empty_expenses.json"

    expense_service = ExpenseService(repository)

    assert expense_service.get_all_expenses() == []
    assert expense_service.get_total_expenses() == 0
