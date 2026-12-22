import json
import os

from task import Task


class Storage:
    """Handles persistent storage of tasks."""

    def __init__(self, filename="tasks.json"):
        self.filename = filename

    def save_tasks(self, tasks):
        """Save tasks to a JSON file."""
        try:
            with open(self.filename, "w", encoding="utf-8") as file:
                json.dump(
                    [task.to_dict() for task in tasks],
                    file,
                    indent=4
                )
        except OSError as error:
            print(f"Error saving tasks: {error}")

    def load_tasks(self):
        """Load tasks from JSON storage."""
        if not os.path.exists(self.filename):
            return []

        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Invalid task data format.")

            return [Task.from_dict(item) for item in data]

        except (OSError, json.JSONDecodeError, KeyError,
                TypeError, ValueError) as error:
            print(f"Error loading tasks: {error}")
            return []