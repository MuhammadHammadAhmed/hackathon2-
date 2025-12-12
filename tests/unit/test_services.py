"""Unit tests for the service layer."""
import unittest
import os
from src.services import TodoService

class TestTodoService(unittest.TestCase):
    """Tests for the TodoService."""

    def setUp(self):
        """Set up a new TodoService for each test, ensuring a clean state."""
        self.test_filepath = ".test_todos.pkl"
        # Ensure the test file doesn't exist before a test
        try:
            os.remove(self.test_filepath)
        except FileNotFoundError:
            pass
        self.service = TodoService(filepath=self.test_filepath)

    def tearDown(self):
        """Clean up the test file after each test."""
        try:
            os.remove(self.test_filepath)
        except FileNotFoundError:
            pass

    def test_add_task(self):
        """Test that a task can be added."""
        task = self.service.add_task("Test task")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 1)
        self.assertEqual(tasks[0], task)

    def test_get_all_tasks(self):
        """Test that all tasks can be retrieved."""
        self.service.add_task("Task 1")
        self.service.add_task("Task 2")
        tasks = self.service.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].description, "Task 1")
        self.assertEqual(tasks[1].description, "Task 2")

    def test_update_task(self):
        """Test that a task can be updated."""
        task = self.service.add_task("Initial description")
        updated_task = self.service.update_task(task.id, "New description")
        self.assertEqual(updated_task.description, "New description")
        
        # Test updating a non-existent task
        non_existent = self.service.update_task(999, "This should fail")
        self.assertIsNone(non_existent)

    def test_mark_task_as_complete(self):
        """Test that a task can be marked as complete."""
        task = self.service.add_task("Test task")
        completed_task = self.service.mark_task_as_complete(task.id)
        self.assertEqual(completed_task.status, "complete")

        # Test completing a non-existent task
        non_existent = self.service.mark_task_as_complete(999)
        self.assertIsNone(non_existent)

    def test_delete_task(self):
        """Test that a task can be deleted."""
        task = self.service.add_task("Test task to be deleted")
        self.assertEqual(len(self.service.get_all_tasks()), 1)

        result = self.service.delete_task(task.id)
        self.assertTrue(result)
        self.assertEqual(len(self.service.get_all_tasks()), 0)

        # Test deleting a non-existent task
        non_existent_result = self.service.delete_task(999)
        self.assertFalse(non_existent_result)




if __name__ == '__main__':
    unittest.main()