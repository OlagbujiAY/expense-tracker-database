import csv
from datetime import date

from app.models.expense import Expense
from app.models.category import Category
from app.services.expense_service import ExpenseService
from app.repositories.storage_manager import StorageManager


def select_storage():

    print("\n========== EXPENSE TRACKER ==========")
    print("Choose your storage option:")
    print("1. File Storage (JSON)")
    print("2. Database Storage (MySQL)")
    print("3. Both (JSON + MySQL)")

    choice = input("\nEnter your choice: ").strip()

    storage_options = {
        "1": "file",
        "2": "database",
        "3": "both"
    }

    if choice not in storage_options:
        print("Invalid choice. Please try again.")
        return select_storage()

    return storage_options[choice]


def add_expense(expense_service):

    print("\n========== ADD EXPENSE ==========")

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        category_name = input("Enter category: ").strip()

        if not category_name:
            print("Category cannot be empty.")
            return

        expense_date = input(
            "Enter date (YYYY-MM-DD): "
        ).strip()

        expense_date = date.fromisoformat(expense_date)

        category = Category(category_name)

        expense = Expense(
            amount,
            category,
            expense_date
        )

        expense_service.add_expense(expense)

        print("\nExpense added successfully!")

    except ValueError:
        print("Invalid amount or date. Please try again.")


def filter_by_category(expense_service):

    print("\n========== FILTER BY CATEGORY ==========")

    category_name = input(
        "Enter category to filter: "
    ).strip()

    if not category_name:
        print("Category cannot be empty.")
        return

    expenses = expense_service.filter_by_category(
        category_name
    )

    if not expenses:
        print("No expenses found for this category.")
        return

    print(f"\nExpenses under {category_name}:")

    for expense in expenses:
        print(expense)

    total = sum(expense.amount for expense in expenses)

    print(f"\nCategory total: {total:.2f}")


def filter_by_date_range(expense_service):

    print("\n========== FILTER BY DATE RANGE ==========")

    try:
        start_date = input(
            "Enter start date (YYYY-MM-DD): "
        ).strip()

        end_date = input(
            "Enter end date (YYYY-MM-DD): "
        ).strip()

        start_date = date.fromisoformat(start_date)
        end_date = date.fromisoformat(end_date)

        if start_date > end_date:
            print("Start date cannot be later than end date.")
            return

        expenses = expense_service.filter_by_date_range(
            start_date,
            end_date
        )

        if not expenses:
            print("No expenses found within this date range.")
            return

        print(
            f"\nExpenses from {start_date} to {end_date}:"
        )

        for expense in expenses:
            print(expense)

        total = sum(expense.amount for expense in expenses)

        print(f"\nTotal expenses within this period: {total:.2f}")

    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")



def show_expenses(expense_service):

    print("\n========== ALL EXPENSES ==========")

    expenses = expense_service.get_all_expenses()

    if not expenses:
        print("No expenses available.")
        return

    for expense in expenses:
        print(expense)

    print("\nTotal expenses: {:.2f}".format(
        expense_service.get_total_expenses()
    ))

def save_expenses(expense_service):

    print("\n========== SAVE EXPENSES ==========")

    try:
        expense_service.save_expenses()
        print("All expenses saved successfully!")

    except Exception as error:
        print(f"Unable to save expenses: {error}")


def export_to_csv(expense_service):

    print("\n========== EXPORT TO CSV ==========")

    expenses = expense_service.get_all_expenses()

    if not expenses:
        print("No expenses available to export.")
        return

    try:
        from pathlib import Path

        export_directory = Path("exports")
        export_directory.mkdir(exist_ok=True)

        csv_file = export_directory / "expenses.csv"

        with open(csv_file, "w", newline="", encoding="utf-8") as file:

            writer = csv.writer(file)

            writer.writerow(["Date", "Category", "Amount"])

            for expense in expenses:
                writer.writerow([
                    expense.expense_date,
                    expense.category.name,
                    expense.amount
                ])

        print(f"Expenses exported successfully to: {csv_file}")

    except OSError as error:
        print(f"Unable to export expenses: {error}")



def main():

    storage_type = select_storage()

    storage_manager = StorageManager(storage_type)

    expense_service = ExpenseService(storage_manager)

    print("\nWelcome to your Expense Tracker!")

    print(
        f"Loaded {len(expense_service.get_all_expenses())} "
        f"expenses successfully."
    )

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add expense")
        print("2. Show all expenses")
        print("3. Filter by category")
        print("4. Filter by date range")
        print("5. Save expenses")
        print("6. Export to CSV")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_expense(expense_service)

        elif choice == "2":
            show_expenses(expense_service)

        elif choice == "3":
            filter_by_category(expense_service)

        elif choice == "4":
            filter_by_date_range(expense_service)

        elif choice == "5":
            save_expenses(expense_service)

        elif choice == "6":
            export_to_csv(expense_service)

        elif choice == "7":
            save_expenses(expense_service)
            print("Expenses saved. Goodbye!")
            break

        else:
            print("This feature will be implemented next.")


if __name__ == "__main__":
    main()

