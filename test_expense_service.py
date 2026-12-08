from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService

# Create the categories
food = Category("Food", "Expenses related to meals")
transport = Category("Transport", "Transportation expenses")
# Create the expenses
expense1 = Expense(5000, food, "2026-12-07")
expense2 = Expense(2000, transport, "2026-12-07")
# Create the expense service
expense_service = ExpenseService()
# Add all the expenses
expense_service.add_expense(expense1)
expense_service.add_expense(expense2)

# Display all the expenses
print("ALL EXPENSES")

for expense in expense_service.get_all_expenses():
    print(expense)
# Display the total
print("Total expenses:", expense_service.get_total_expenses())
