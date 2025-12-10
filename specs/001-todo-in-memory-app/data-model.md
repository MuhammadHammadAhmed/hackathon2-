# Data Model: Todo In-Memory Python Console App

**Source**: `specs/001-todo-in-memory-app/spec.md`

## Task Entity

Represents a single todo item in the application.

### Fields

| Field         | Type   | Description                            | Constraints                 |
|---------------|--------|----------------------------------------|-----------------------------|
| `id`          | `int`  | A unique identifier for the task.      | Required, unique, auto-incrementing |
| `description` | `str`  | The text content of the task.          | Required, non-empty         |
| `status`      | `str`  | The current status of the task.        | Required, one of: "pending", "complete" |

### State Transitions

- A `Task` is created with a `status` of **"pending"**.
- The `status` can be changed from **"pending"** to **"complete"**.
- A `Task` can be deleted from the system regardless of its status.

### Relationships

- The `Task` entity has no relationships with other entities in this phase.
- All `Task` objects will be stored in a single collection in memory.
