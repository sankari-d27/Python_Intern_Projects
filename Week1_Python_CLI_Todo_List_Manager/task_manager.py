from task import Task
from storage import Storage


class TaskManager:
    """Manages adding, viewing, completing and deleting tasks."""

    def __init__(self):
        self.storage = Storage("tasks.json")
        self.tasks = self.storage.load_tasks()

        # Continue numbering after previously saved tasks.
        self.next_id = max(
            (task.task_id for task in self.tasks),
            default=0
        ) + 1

    def add_task(self, title):
        """Add a new task."""
        title = title.strip()

        if not title:
            print("Error: Task title cannot be empty.")
            return

        task = Task(self.next_id, title)
        self.tasks.append(task)
        self.next_id += 1

        self.storage.save_tasks(self.tasks)
        print("Task added successfully!")

    def view_tasks(self):
        """Display all available tasks."""
        if not self.tasks:
            print("\nNo tasks found.")
            return

        print("\n========== YOUR TASKS ==========")

        for task in self.tasks:
            status = "Completed" if task.completed else "Pending"

            print(
                f"ID: {task.task_id} | "
                f"Task: {task.title} | "
                f"Status: {status}"
            )

        print("================================")

    def complete_task(self, task_id):
        """Mark a selected task as completed."""
        task = self.find_task(task_id)

        if task is None:
            print("Error: Task ID not found.")
            return

        if task.completed:
            print("This task is already completed.")
            return

        task.mark_completed()
        self.storage.save_tasks(self.tasks)

        print("Task marked as completed!")

    def remove_task(self, task_id):
        """Remove a task using its ID."""
        task = self.find_task(task_id)

        if task is None:
            print("Error: Task ID not found.")
            return

        self.tasks.remove(task)
        self.storage.save_tasks(self.tasks)

        print("Task removed successfully!")

    def find_task(self, task_id):
        """Find a task using its unique ID."""
        for task in self.tasks:
            if task.task_id == task_id:
                return task

        return None