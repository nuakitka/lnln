#!/usr/bin/env python3
"""
Database initialization and migration script.
Run this script to create the database and apply migrations.
"""
import os
import sys
import subprocess
from pathlib import Path
from dotenv import load_dotenv

def run_command(command):
    """Run shell command and print output."""
    print(f"Running: {command}")
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error executing command: {command}")
        print(f"Error: {e.stderr}")
        return False

def create_database():
    """Create database if it doesn't exist."""
    # Load environment variables
    from app.core.config import settings
    
    # Extract database connection details
    db_url = settings.database_url
    
    # Create database using createdb command
    # This requires PostgreSQL client tools to be installed
    db_name = db_url.split('/')[-1].split('?')[0]  # Extract database name from URL
    
    # Create the database if it doesn't exist
    create_db_cmd = f'psql -U postgres -tc "SELECT 1 FROM pg_database WHERE datname = \'{db_name}\'" | grep -q 1 || createdb -U postgres {db_name}'
    return run_command(create_db_cmd)

def run_migrations():
    """Run database migrations using Alembic."""
    return run_command("alembic upgrade head")

def main():
    # Load environment variables
    env_path = Path('.') / '.env'
    if env_path.exists():
        load_dotenv(dotenv_path=env_path)
    
    print("Starting database initialization...")
    
    # Create database
    if not create_database():
        print("Failed to create database. Make sure PostgreSQL is running and credentials are correct.")
        sys.exit(1)
    
    print("Database created or already exists.")
    
    # Run migrations
    print("Running migrations...")
    if not run_migrations():
        print("Failed to run migrations.")
        sys.exit(1)
    
    print("Database initialization completed successfully!")

if __name__ == "__main__":
    main()
