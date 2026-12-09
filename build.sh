
#!/bin/bash

echo "======================================"
echo "       EXPENSE TRACKER BUILD"
echo "======================================"

echo ""
echo "Step 1: Installing dependencies..."
pipenv install

if [ $? -ne 0 ]; then
    echo "Dependency installation failed."
    exit 1
fi

echo ""
echo "Step 2: Running automated tests..."
pipenv run pytest -v

if [ $? -ne 0 ]; then
    echo "Tests failed. Build stopped."
    exit 1
fi

echo ""
echo "Step 3: Starting Expense Tracker..."
pipenv run python main.py
