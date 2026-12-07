
from app.repositories.file_repository import FileRepository


class StorageManager:
    def __init__(self, storage_type="file"):
        self.storage_type = storage_type.lower()

        if self.storage_type == "file":
            self.repository = FileRepository()
        else:
            raise ValueError(
                f"Unsupported storage type: {storage_type}"
            )

    def save_expenses(self, expenses):
        self.repository.save_expenses(expenses)

    def load_expenses(self):
        return self.repository.load_expenses()
