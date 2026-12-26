
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "mydata.db"


# CREATE
def add_project(name, language, description, status):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO projects
        (name, language, description, status)
        VALUES (?, ?, ?, ?)
    """, (name, language, description, status))

    project_id = cursor.lastrowid

    connection.commit()
    connection.close()

    print(f"Project added! ID: {project_id}")
    return project_id


# READ
def get_projects():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM projects")

    projects = cursor.fetchall()

    connection.close()

    for project in projects:
        print(project)

    return projects


# UPDATE
def update_project_status(project_id, new_status):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE projects
        SET status = ?
        WHERE id = ?
    """, (new_status, project_id))

    connection.commit()

    print(f"Rows updated: {cursor.rowcount}")

    connection.close()


# DELETE
def delete_project(project_id):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        DELETE FROM projects
        WHERE id = ?
    """, (project_id,))

    connection.commit()

    print(f"Rows deleted: {cursor.rowcount}")

    connection.close()


if __name__ == "__main__":

    # CREATE
    project_id = add_project(
        "My First MCP",
        "Python",
        "Learning MCP development",
        "Active"
    )

    print("\n--- READ ---")
    get_projects()

    print("\n--- UPDATE ---")
    update_project_status(project_id, "Completed")

    print("\n--- READ AFTER UPDATE ---")
    get_projects()

    print("\n--- DELETE ---")
    delete_project(project_id)

    print("\n--- FINAL DATABASE ---")
    get_projects()
