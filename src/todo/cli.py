"""Command-line interface for the todo application.

This module handles all user interaction including menu display, input capture,
output formatting, and the main application loop.
"""

from todo.commands import (
    add_task,
    delete_task,
    toggle_complete,
    update_task,
    view_tasks,
)
from todo.storage import TaskStore


# ANSI escape codes for text formatting
BOLD = "\033[1m"
RESET = "\033[0m"

# Valid commands mapping
COMMANDS = {
    "add": "add",
    "view": "view",
    "update": "update",
    "delete": "delete",
    "toggle": "toggle",
    "exit": "exit",
    "quit": "exit",
    "help": "help",
}


def display_menu() -> None:
    """Display the main menu with attractive centered bold heading."""
    print()
    print(f"{BOLD}{'=' * 50}")
    print("|" + " " * 48 + "|")
    print("|" + "T O D O   A P P".center(48) + "|")
    print("|" + "Your Personal Task Manager".center(48) + "|")
    print("|" + " " * 48 + "|")
    print(f"{'=' * 50}{RESET}")
    print()
    print("  Commands:")
    print("  ---------")
    print("    add      -  Add a new task")
    print("    view     -  View all tasks")
    print("    update   -  Update a task")
    print("    delete   -  Delete a task")
    print("    toggle   -  Toggle task complete/incomplete")
    print("    exit     -  Exit the application")
    print()
    print("-" * 50)


def get_task_id() -> int | None:
    """Prompt for and validate a task ID.

    Returns:
        The validated task ID as int, or None if input was invalid.
    """
    try:
        user_input = input("Enter task ID: ")
        return int(user_input)
    except ValueError:
        print("Please enter a valid number.")
        return None


def handle_add(store: TaskStore) -> None:
    """Handle the Add Task operation.

    Args:
        store: The TaskStore instance to add the task to.
    """
    title = input("Enter title: ")
    description = input("Enter description (optional): ")

    success, message = add_task(store, title, description)
    print(message)


def handle_view(store: TaskStore) -> None:
    """Handle the View Tasks operation.

    Args:
        store: The TaskStore instance to retrieve tasks from.
    """
    result = view_tasks(store)
    print(result)


def handle_update(store: TaskStore) -> None:
    """Handle the Update Task operation.

    Args:
        store: The TaskStore instance containing the task.
    """
    task_id = get_task_id()
    if task_id is None:
        return

    new_title = input("Enter new title (or press Enter to keep): ")
    new_desc = input("Enter new description (or press Enter to keep): ")

    # Convert empty strings to None for "keep existing" behavior
    title_arg = new_title if new_title else None
    desc_arg = new_desc if new_desc else None

    success, message = update_task(store, task_id, title_arg, desc_arg)
    print(message)


def handle_delete(store: TaskStore) -> None:
    """Handle the Delete Task operation.

    Args:
        store: The TaskStore instance containing the task.
    """
    task_id = get_task_id()
    if task_id is None:
        return

    success, message = delete_task(store, task_id)
    print(message)


def handle_toggle(store: TaskStore) -> None:
    """Handle the Mark Complete operation.

    Args:
        store: The TaskStore instance containing the task.
    """
    task_id = get_task_id()
    if task_id is None:
        return

    success, message = toggle_complete(store, task_id)
    print(message)


def handle_help() -> None:
    """Display help information about available commands."""
    print()
    print("Available Commands:")
    print("  add      Create a new task with title and optional description")
    print("  view     Display all tasks with their status")
    print("  update   Modify an existing task's title or description")
    print("  delete   Remove a task permanently")
    print("  toggle   Toggle a task's completion status")
    print("  exit     Quit the application (also: quit)")
    print("  help     Show this help message")
    print()


def main() -> None:
    """Main application entry point.

    Creates the TaskStore and runs the interactive menu loop
    until the user chooses to exit.
    """
    store = TaskStore()

    try:
        display_menu()

        while True:
            user_input = input(">> ").strip().lower()

            if not user_input:
                continue

            # Get the canonical command
            command = COMMANDS.get(user_input)

            if command == "add":
                handle_add(store)
            elif command == "view":
                handle_view(store)
            elif command == "update":
                handle_update(store)
            elif command == "delete":
                handle_delete(store)
            elif command == "toggle":
                handle_toggle(store)
            elif command == "help":
                handle_help()
            elif command == "exit":
                print("Goodbye!")
                break
            else:
                print(f"Unknown command: '{user_input}'. Type 'help' for available commands.")

            print()  # Blank line before next prompt

    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
