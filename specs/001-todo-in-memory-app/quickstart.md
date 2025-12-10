# Quickstart: Todo In-Memory Python Console App

This guide provides instructions on how to set up and run the Todo In-Memory Python Console App.

## Prerequisites

- Python 3.13+
- `uv` (for environment management, if used)

## Setup

1.  **Clone the repository**:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create a virtual environment** (optional but recommended):
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows, use `.venv\Scripts\activate`
    ```

## Running the Application

The application is run from the command line. The main entry point is `src/main.py`.

### Commands

-   **Add a task**:
    ```bash
    python src/main.py add "My new task"
    ```

-   **View all tasks**:
    ```bash
    python src/main.py view
    ```

-   **Update a task**:
    ```bash
    python src/main.py update <task-id> "My updated task description"
    ```

-   **Mark a task as complete**:
    ```bash
    python src/main.py complete <task-id>
    ```

-   **Delete a task**:
    ```bash
    python src/main.py delete <task-id>
    ```

### Example

```bash
# Add a task
$ python src/main.py add "Finish the spec for the new feature"
Task added successfully.

# View tasks
$ python src/main.py view
1: Finish the spec for the new feature [pending]

# Mark task as complete
$ python src/main.py complete 1
Task 1 marked as complete.

# View tasks again
$ python src/main.py view
1: Finish the spec for the new feature [complete]
```
