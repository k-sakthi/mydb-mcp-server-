
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "mydata.db"

connection = sqlite3.connect(DB_PATH)

# Enable foreign key enforcement
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

# Create tasks table
cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT NOT NULL,
    description TEXT,
    project_id INTEGER NOT NULL,

    FOREIGN KEY (project_id)
    REFERENCES projects(id)
)
""")

connection.commit()

# Verify foreign key relationship
cursor.execute("PRAGMA foreign_key_list(tasks)")

print("Foreign Key Details:")
for relationship in cursor.fetchall():
    print(relationship)

connection.close()

print("\nTasks table created successfully!")
