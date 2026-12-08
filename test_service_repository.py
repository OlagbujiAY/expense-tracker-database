from app.models.expense import Expense
from app.models.category import Category
from app.repositories.file_repository import FileRepository
from app.services.expense_service import ExpenseService

# Create the repository
repository = FileRepository()

# Clear the previous test data so that the results are predictable
repository.save_expenses([])
# Connect the repository to the service
expense_service = ExpenseService(repository)

# Create categories
food = Category("Food", "Expenses related to meals")
transport = Category("Transport", "Transportation expenses")

# Create expenses
expense1 = Expense(5000, food, "2026-12-07")
exense2 = Expense(2000, transport, "2026-12-07")

# Add allthe expenses through the service
expense_service.add_expense(expense1)
expense_service.add_expense(expense2)
# Save through the service
expense_service.save_expenses()

# Create another service using the same repository
new_service = ExpenseService(repository)

# Display the expenses loaded from storage
print("\nEXPENSES LOADED THROUGH THE SERVICE")
for expense in new_service.get_all_expenses():
    print(expense)
print("\nTotal expenses:", new_service.get_total_expenses())
