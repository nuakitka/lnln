#!/bin/bash

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
fi

# Install requirements if needed
echo "Installing requirements..."
pip install -r requirements.txt

# Run the database initialization script
echo "Initializing database..."
python -m scripts.init_db

# Set execute permissions for the script
chmod +x scripts/init_db.sh
