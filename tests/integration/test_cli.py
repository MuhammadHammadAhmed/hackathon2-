"""Integration tests for the CLI."""

import unittest
import os
import subprocess

class TestCli(unittest.TestCase):
    """Tests for the command-line interface."""

    def setUp(self):
        """Set up for CLI tests."""
        self.test_filepath = ".test_todos_integration.pkl"
        # Ensure the test file doesn't exist before a test
        try:
            os.remove(self.test_filepath)
        except FileNotFoundError:
            pass

    def tearDown(self):
        """Clean up the test file after each test."""
        try:
            os.remove(self.test_filepath)
        except FileNotFoundError:
            pass

    def run_command(self, command):
        """Helper function to run a CLI command."""
        full_command = f"python -m src.main --filepath {self.test_filepath} {command}"
        result = subprocess.run(
            full_command, shell=True, capture_output=True, text=True
        )
        if result.returncode != 0:
            print(f"COMMAND FAILED: {full_command}")
            print(f"STDOUT: {result.stdout}")
            print(f"STDERR: {result.stderr}")
        return result

    def test_full_task_lifecycle(self):
        """Test the full lifecycle of a task: add, view, update, complete, delete."""
        # 1. Add a task
        result = self.run_command('add "A new beginning"')
        self.assertIn("Task added successfully", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 2. View the task
        result = self.run_command("view")
        self.assertIn("1: A new beginning [pending]", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 3. Update the task
        result = self.run_command('update 1 "A new description"')
        self.assertIn("Task 1 updated successfully", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 4. View the updated task
        result = self.run_command("view")
        self.assertIn("1: A new description [pending]", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 5. Mark the task as complete
        result = self.run_command("complete 1")
        self.assertIn("Task 1 marked as complete", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 6. View the completed task
        result = self.run_command("view")
        self.assertIn("1: A new description [complete]", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 7. Delete the task
        result = self.run_command("delete 1")
        self.assertIn("Task 1 deleted successfully", result.stdout)
        self.assertEqual(result.returncode, 0)

        # 8. View again to confirm deletion
        result = self.run_command("view")
        self.assertIn("No tasks found", result.stdout)
        self.assertEqual(result.returncode, 0)

if __name__ == "__main__":
    unittest.main()