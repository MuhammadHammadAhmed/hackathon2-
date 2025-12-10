# Research: Todo In-Memory Python Console App

**Purpose**: Resolve ambiguities from the implementation plan's Technical Context section before detailed design.

## 1. CLI Argument Parsing Library

**Decision**: Use `argparse` for command-line argument parsing.

**Rationale**:
- `argparse` is part of the Python standard library, requiring no external dependencies. This aligns with the "In-Memory Simplicity" principle by minimizing the project's footprint.
- It is robust enough to handle the 5 core commands (add, view, update, delete, mark-complete) and their arguments.
- For a simple CLI application, the overhead of learning and integrating a third-party library like `click` or `typer` is not justified.

**Alternatives considered**:
- **`click`**: A popular third-party library that uses decorators. It offers a cleaner syntax but adds an external dependency.
- **`typer`**: Built on top of `click`, providing modern Python type hints for CLI arguments. It also adds a dependency.

## 2. Python Testing Framework

**Decision**: Use `unittest` for the testing framework.

**Rationale**:
- `unittest` is the standard testing framework included with Python. It requires no additional installation.
- It provides all the necessary tools (test cases, assertions, test discovery) to write effective unit tests for the application's logic.
- Adhering to the standard library is consistent with the project's current phase of simplicity.

**Alternatives considered**:
- **`pytest`**: A powerful and popular third-party testing framework. It has a more concise syntax and a rich ecosystem of plugins. However, for the initial phase, its advanced features are not necessary and it would introduce a dependency.
