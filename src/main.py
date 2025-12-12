"""Main entry point for the Todo application."""
import argparse
from src.services import TodoService

def main():
    """Main function to run the CLI."""
    parser = argparse.ArgumentParser(
        description="A simple command-line todo application."
    )
    parser.add_argument(
        "--filepath", type=str, default=".todos.pkl", help="The path to the todos file."
    )
    subparsers = parser.add_subparsers(
        dest="command", help="Available commands", required=True
    )

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", type=str, help="The description of the task")

    # View command
    subparsers.add_parser("view", help="View all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task's description")
    update_parser.add_argument("id", type=int, help="The ID of the task to update")
    update_parser.add_argument(
        "description", type=str, help="The new description for the task"
    )

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="The ID of the task to complete")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="The ID of the task to delete")

    args = parser.parse_args()
    
    service = TodoService(filepath=args.filepath)

    if args.command == "add":
        service.add_task(args.description)
        print("Task added successfully.")
    elif args.command == "view":
        tasks = service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                print(f"{task.id}: {task.description} [{task.status}]")
    elif args.command == "update":
        task = service.update_task(args.id, args.description)
        if task:
            print(f"Task {args.id} updated successfully.")
        else:
            print(f"Error: Task with ID {args.id} not found.")
    elif args.command == "complete":
        task = service.mark_task_as_complete(args.id)
        if task:
            print(f"Task {args.id} marked as complete.")
        else:
            print(f"Error: Task with ID {args.id} not found.")
    elif args.command == "delete":
        if service.delete_task(args.id):
            print(f"Task {args.id} deleted successfully.")
        else:
            print(f"Error: Task with ID {args.id} not found.")

if __name__ == "__main__":
    main()