"""In-memory task storage.

This module provides the TaskStore class for managing tasks in memory.
Tasks are stored in a dictionary for O(1) lookup by ID.
"""

from todo.models import Task


class TaskStore:
    """In-memory storage for Task objects.

    Manages a collection of tasks with CRUD operations and ID generation.
    Deleted IDs are recycled and reused for new tasks.

    Attributes:
        _tasks: Internal dictionary mapping task IDs to Task objects.
        _available_ids: Set of IDs that have been deleted and can be reused.
        _next_id: Counter for generating new IDs when no recycled IDs available.
    """

    def __init__(self) -> None:
        """Initialize an empty task store."""
        self._tasks: dict[int, Task] = {}
        self._available_ids: set[int] = set()
        self._next_id: int = 1

    def add(self, task: Task) -> None:
        """Add a task to the store.

        Args:
            task: The Task object to store.
        """
        self._tasks[task.id] = task

    def get(self, task_id: int) -> Task | None:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task.

        Returns:
            The Task object if found, None otherwise.
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            A list of all Task objects in the store.
        """
        return list(self._tasks.values())

    def delete(self, task_id: int) -> bool:
        """Remove a task by its ID.

        The deleted ID is added to the pool of available IDs for reuse.

        Args:
            task_id: The unique identifier of the task to delete.

        Returns:
            True if the task was found and deleted, False otherwise.
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            self._available_ids.add(task_id)
            return True
        return False

    def next_id(self) -> int:
        """Generate the next available task ID.

        Reuses deleted IDs first (smallest available), then generates new ones.

        Returns:
            The next available ID for a new task.
        """
        if self._available_ids:
            # Reuse the smallest available ID
            reused_id = min(self._available_ids)
            self._available_ids.remove(reused_id)
            return reused_id

        current_id = self._next_id
        self._next_id += 1
        return current_id
