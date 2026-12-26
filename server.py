
from mcp.server import MCPServer

from database.crud import get_projects, add_project

mcp = MCPServer("MyData MCP")


@mcp.tool()
def list_projects() -> str:
    """Retrieve all projects stored in the SQLite database."""

    projects = get_projects()

    if not projects:
        return "No projects found in the database."

    return str(projects)


@mcp.tool()
def create_project(
    name: str,
    language: str,
    description: str,
    status: str = "Planning"
) -> str:
    """Create a new project in the SQLite database."""

    add_project(name, language, description, status)

    return f"Project '{name}' created successfully!"

from database.crud import update_project_status, delete_project


@mcp.tool()
def change_project_status(project_id: int, new_status: str) -> str:
    """Update the status of an existing project."""

    result = update_project_status(project_id, new_status)

    if result:
        return f"Project {project_id} status updated to {new_status}."

    return f"Project {project_id} not found."


@mcp.tool()
def remove_project(project_id: int) -> str:
    """Delete a project from the database."""

    result = delete_project(project_id)

    if result:
        return f"Project {project_id} deleted successfully."

    return f"Project {project_id} not found."


if __name__ == "__main__":
    mcp.run()
