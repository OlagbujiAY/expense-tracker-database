from app.models.expense import Expense
from app.models.category import Category
from app.repositories.file_repository import FileRepository

# Create categories
food = Category("Food", "Expenses related to meals")
transport = Category("Transport", "Transportation expenses")

# Create expenses
expense1 = Expense(5000, food, "2026-12-07")
expense2 = Expense(2000, transport, "2026-12-07")

# Create the repository
repository = FileRepository()
# Save expenses
repository.save_expenses([expense1, expense2])

# Load allexpenses
loaded_expenses = repository.load_expenses()
# Display all the loaded expenses
print("\nLOADED EXPENSES")

for expense in loaded_expenses:
    print(expense)

# Display the total loaded expenses
total = sum(expense.amount for expense in loaded_expenses)
print("\nTotal loaded expenses:", total)
