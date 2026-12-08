
#!/bin/bash

echo "WARNING: This will delete the Expense Tracker database."
read -p "Are you sure? (yes/no): " confirmation

if [ "$confirmation" != "yes" ]; then
    echo "Database deletion cancelled."
    exit 0
fi

mysql -h localhost -P 3306 -u root -p < "$(dirname "$0")/drop_database.sql"

if [ $? -eq 0 ]; then
    echo "Database dropped successfully!"
else
    echo "Database deletion failed."
    exit 1
fi
