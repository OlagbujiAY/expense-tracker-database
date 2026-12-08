from app.repositories.file_repository import FileRepository
from app.repositories.mysql_expense_repository import MySQLExpenseRepository

class StorageManager:

    def __init__(self, storage_type="file"):

        self.storage_type = storage_type.lower()

        self.file_repository = None
        self.database_repository = None

        # Track all expenses already saved to MySQL.
        self.saved_expense_ids = set()

        if self.storage_type == "file":

            self.file_repository = FileRepository()

        elif self.storage_type == "database":

            self.database_repository = MySQLExpenseRepository()

        elif self.storage_type == "both":

            self.file_repository = FileRepository()
            self.database_repository = MySQLExpenseRepository()

        else:
            raise ValueError(
                f"Unsupported storage type: {storage_type}"
            )

    def load_expenses(self):

        if self.storage_type == "file":

            expenses = self.file_repository.load_expenses()

        elif self.storage_type == "database":

            expenses = self.database_repository.load_expenses()

            # These expenses already exist in MySQL.
            self.saved_expense_ids = {
                id(expense) for expense in expenses
            }

        else:

            # In both mode, MySQL is the primary source.
            expenses = self.database_repository.load_expenses()

            # If MySQL is empty, recover existing JSON records.
            if not expenses:
                expenses = self.file_repository.load_expenses()

            else:
                self.saved_expense_ids = {
                    id(expense) for expense in expenses
                }

        return expenses

    def save_expenses(self, expenses):

        if self.storage_type == "file":

            self.file_repository.save_expenses(expenses)

        else:

            # Save only expenses that have not already been
            # inserted into MySQL during this application session.
            for expense in expenses:

                expense_id = id(expense)

                if expense_id not in self.saved_expense_ids:

                    success = self.database_repository.save_expense(
                        expense
                    )

                    if success:
                        self.saved_expense_ids.add(expense_id)

            if self.storage_type == "both":

                # Keep the JSON file as a backup.
                self.file_repository.save_expenses(expenses)
