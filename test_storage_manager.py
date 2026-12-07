
from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService
from app.repositories.storage_manager import StorageManager

# Select file storage
storage_manager = StorageManager("file")

# Connect storage manager to expense service
expense_service = ExpenseService(storage_manager)

# Create a category
food = Category("Food", "Expenses related to meals")

# Create an expense
expense1 = Expense(5000, food, "2026-12-07")

# Add expense
expense_service.add_expense(expense1)

# Save expense
expense_service.save_expenses()

# Load expenses through a new service
new_service = ExpenseService(storage_manager)

# Display loaded expenses
print("\nEXPENSES LOADED THROUGH STORAGE MANAGER")

for expense in new_service.get_all_expenses():
    print(expense)

print("\nTotal expenses:", new_service.get_total_expenses())
