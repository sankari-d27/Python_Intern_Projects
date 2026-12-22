import unittest
import tempfile
import os

from task import Task
from task_manager import TaskManager


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        # Use a temporary directory to avoid modifying real task data.
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_dir = os.getcwd()
        os.chdir(self.temp_dir.name)

        self.manager = TaskManager()

    def tearDown(self):
        os.chdir(self.original_dir)
        self.temp_dir.cleanup()

    def test_add_task(self):
        self.manager.add_task("Complete Python assignment")

        self.assertEqual(len(self.manager.tasks), 1)
        self.assertEqual(
            self.manager.tasks[0].title,
            "Complete Python assignment"
        )

    def test_empty_task(self):
        self.manager.add_task("   ")

        self.assertEqual(len(self.manager.tasks), 0)

    def test_complete_task(self):
        self.manager.add_task("Study Python")
        self.manager.complete_task(1)

        self.assertTrue(self.manager.tasks[0].completed)

    def test_remove_task(self):
        self.manager.add_task("Read a book")
        self.manager.remove_task(1)

        self.assertEqual(len(self.manager.tasks), 0)

    def test_find_missing_task(self):
        self.assertIsNone(self.manager.find_task(100))


if __name__ == "__main__":
    unittest.main()