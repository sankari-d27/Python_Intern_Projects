class Task:
    """Represents an individual to-do task."""

    def __init__(self, task_id, title, completed=False):
        self.task_id = task_id
        self.title = title
        self.completed = completed

    def mark_completed(self):
        """Mark the task as completed."""
        self.completed = True

    def to_dict(self):
        """Convert task into a dictionary for JSON storage."""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "completed": self.completed
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task object from stored dictionary data."""
        return cls(
            data["task_id"],
            data["title"],
            data["completed"]
        )