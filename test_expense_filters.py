from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService
# Create categories
food = Category("Food", "Expenses related to meals")
transport = Category("Transport", "Transportation expenses")
education = Category("Education", "Educational expenses")

# Create an expense service
expense_service = ExpenseService()

# Add all the expenses
expense_service.add_expense(
    Expense(5000, food, "2026-12-01")
)
expense_service.add_expense(
    Expense(2000, transport, "2026-12-03")
)

expense_service.add_expense(
    Expense(3000, food, "2026-12-05")
)
expense_service.add_expense(
    Expense(10000, education, "2026-12-07")
)

# Test category filtering
print("FOOD EXPENSES")

food_expenses = expense_service.filter_by_category("Food")

for expense in food_expenses:
    print(expense)

# Test date-range filtering
print("\nEXPENSES BETWEEN DECEMBER 1 AND DECEMBER 5")

date_expenses = expense_service.filter_by_date_range(
    "2026-12-01",
    "2026-12-05"
)

for expense in date_expenses:
    print(expense)
