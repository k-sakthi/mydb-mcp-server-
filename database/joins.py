
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "mydata.db"

connection = sqlite3.connect(DB_PATH)
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

# Join projects and tasks
cursor.execute("""
SELECT
    projects.id,
    projects.name,
    tasks.task_name
FROM projects
LEFT JOIN tasks
ON projects.id = tasks.project_id
""")

results = cursor.fetchall()

print("\nPROJECTS AND THEIR TASKS")
print("-" * 50)

for row in results:
    project_id, project_name, task_name = row

    print(f"Project ID: {project_id}")
    print(f"Project: {project_name}")
    print(f"Task: {task_name}")
    print("-" * 50)

connection.close()
