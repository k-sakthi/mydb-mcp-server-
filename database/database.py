
import sqlite3
from pathlib import Path

# Locate the database directory
BASE_DIR = Path(__file__).resolve().parent

# Define the database file
DB_PATH = BASE_DIR / "mydata.db"

# Connect to the database
connection = sqlite3.connect(DB_PATH)

# Create a cursor
cursor = connection.cursor()

# Create projects table
cursor.execute("""
CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    language TEXT NOT NULL,
    description TEXT,
    status TEXT DEFAULT 'Planning',
    github_url TEXT,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
)
""")

# Save changes
connection.commit()

# Close connection
connection.close()

print("Database and projects table created successfully!")
