# Expense Tracker Application

## Project Overview

The Expense Tracker is a Python-based application designed to help users record, manage, filter, and monitor their daily expenses.

The application supports three storage options:

1. **File Storage (JSON):** Stores expense records in a local JSON file.
2. **Database Storage (MySQL):** Stores expense records in a MySQL relational database.
3. **Both (JSON + MySQL):** Uses MySQL as the primary storage system and JSON as a backup.

The project demonstrates Object-Oriented Programming (OOP), modular programming, repository-based data access, database integration, and automated testing.

## Features

- Add and record expenses.
- Categorize expenses.
- Display all recorded expenses.
- Filter expenses by category.
- Filter expenses by date range.
- Calculate total expenses.
- Save expenses using JSON or MySQL.
- Export expense records to CSV.
- Update and delete expenses through the MySQL repository.
- Support for multiple storage configurations.

## Technologies Used

- Python 3.13
- Pipenv
- MySQL
- MySQL Connector/Python
- PyYAML
- JSON
- CSV
- Pytest
- Bash


## Project Structure

```text
expense-tracker-database/
|
|-- app/
|   |-- config/
|   |   |-- database_config.py
|   |   |-- database_connection.py
|   |
|   |-- models/
|   |   |-- category.py
|   |   |-- expense.py
|   |
|   |-- repositories/
|   |   |-- file_repository.py
|   |   |-- mysql_expense_repository.py
|   |   |-- storage_manager.py
|   |
|   |-- services/
|   |   |-- expense_service.py
|   |
|   |-- utils/
|
|-- data/
|-- database/
|-- exports/
|-- scripts/
|   |-- create_database.sql
|   |-- create_db.sh
|   |-- drop_database.sql
|   |-- drop_db.sh
|
|-- check_database.py
|-- main.py
|-- build.sh
|-- Pipfile
|-- Pipfile.lock
|-- .gitignore
|-- README.md
|
|-- test_category.py
|-- test_database_config.py
|-- test_database_connection.py
|-- test_expense.py
|-- test_expense_filters.py
|-- test_expense_service.py
|-- test_file_repository.py
|-- test_mysql_delete.py
|-- test_mysql_expense_repository.py
|-- test_mysql_load.py
|-- test_mysql_update.py
|-- test_service_repository.py
|-- test_storage_manager.py
```

## Requirements


Before running the application, install:

- Python 3.13
- Pipenv
- MySQL Server
- Git Bash (for running Bash scripts on Windows)

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd expense-tracker-database
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### 2. Install dependencies

```bash
pipenv install
```

### 3. Configure MySQL

Create a MySQL database and its required tables using:

```bash
bash scripts/create_db.sh
```

Alternatively, execute the SQL file manually using MySQL.

### 4. Configure database credentials

Create the file:

`app/config/database.yaml`

Use the following structure:

```yaml
database:
  host: localhost
  port: 3306
  user: root
  password: "YOUR_MYSQL_PASSWORD"
  database: expense_tracker
```

Replace `YOUR_MYSQL_PASSWORD` with your local MySQL password.

**Security:** Never upload your actual database password or `database.yaml` file to GitHub.

### 5. Run the application

```bash
pipenv run python main.py
```

## Running Automated Tests

Run the complete test suite:

```bash
pipenv run pytest -v
```

## Using the Build Script

The build script installs dependencies, runs automated tests, and starts the application.

```bash
bash build.sh
```

On Windows, run it using Git Bash.

## Database Design

The application uses two related MySQL tables:

### Categories

Stores expense categories.

- `id` – Primary key.
- `name` – Category name.
- `description` – Category description.

### Expenses

Stores individual expense records.

- `id` – Primary key.
- `amount` – Expense amount.
- `description` – Optional expense description.
- `expense_date` – Date of the expense.
- `category_id` – Foreign key referencing the categories table.

The relationship between categories and expenses is one-to-many: one category can contain multiple expenses.

## Testing

The project includes automated tests for:

- Category and expense models.
- Database configuration and connection.
- Expense filtering.
- File storage.
- MySQL repository operations.
- Expense service and storage manager.

**Current test result:** 25 tests passed.

## Author

Developed as a Python software development project demonstrating object-oriented programming, database management, modular architecture, and software testing.

