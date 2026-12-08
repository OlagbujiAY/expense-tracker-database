
#!/bin/bash

echo "Creating Expense Tracker database..."

mysql -h localhost -P 3306 -u root -p < "$(dirname "$0")/create_database.sql"

if [ $? -eq 0 ]; then
    echo "Database created successfully!"
else
    echo "Database creation failed."
    exit 1
fi
