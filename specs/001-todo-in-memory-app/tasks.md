# Tasks: Todo In-Memory Python Console App

**Input**: Design documents from `/specs/001-todo-in-memory-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test tasks are included as per the project's constitution for testable design.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [X] T001 Create project directories: `src/`, `tests/`, `tests/unit`, `tests/integration`
- [X] T002 Create empty Python files with docstrings: `src/main.py`, `src/models.py`, `src/services.py`, `src/utils.py`, `tests/unit/test_services.py`, `tests/integration/test_cli.py`
- [X] T003 [P] Set up a virtual environment as described in `quickstart.md`.
- [X] T004 [P] Configure a linter (e.g., flake8 or ruff) to enforce PEP 8 standards.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [X] T005 Define the `Task` data class in `src/models.py` with `id`, `description`, and `status` fields.
- [X] T006 Initialize the main application structure and `argparse` setup in `src/main.py`.
- [X] T007 Create a `TodoService` class in `src/services.py` to manage the in-memory list of tasks.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Stories 1 & 2 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enables the core functionality of adding a task and viewing the list.

**Independent Test**: A user can run `python src/main.py add "My first task"` and then `python src/main.py view` to see the task listed with a "pending" status.

### Implementation for User Stories 1 & 2

- [X] T008 [US1] Implement the `add_task` method in the `TodoService` in `src/services.py`.
- [X] T009 [US2] Implement the `get_all_tasks` method in the `TodoService` in `src/services.py`.
- [X] T010 [P] [US1] Add the `add` command to `argparse` in `src/main.py` that calls the `add_task` service method.
- [X] T011 [P] [US2] Add the `view` command to `argparse` in `src/main.py` that calls the `get_all_tasks` service method and prints the results.

### Tests for User Stories 1 & 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T012 [P] [US1] Write a unit test in `tests/unit/test_services.py` for `TodoService.add_task`.
- [X] T013 [P] [US2] Write a unit test in `tests/unit/test_services.py` for `TodoService.get_all_tasks`.

**Checkpoint**: At this point, User Stories 1 and 2 should be fully functional and testable independently.

---

## Phase 4: User Story 3 & 4 - Update and Complete Tasks (Priority: P2)

**Goal**: Allows users to edit a task's description and mark a task as complete.

**Independent Test**: A user can add a task, update its description with the `update` command, and mark it complete with the `complete` command, verifying each step with `view`.

### Implementation for User Stories 3 & 4

- [X] T014 [US3] Implement the `update_task` method in the `TodoService` in `src/services.py`.
- [X] T015 [US4] Implement the `mark_task_as_complete` method in the `TodoService` in `src/services.py`.
- [X] T016 [P] [US3] Add the `update` command to `argparse` in `src/main.py` that calls the `update_task` service method.
- [X] T017 [P] [US4] Add the `complete` command to `argparse` in `src/main.py` that calls the `mark_task_as_complete` service method.

### Tests for User Stories 3 & 4 ⚠️

- [X] T018 [P] [US3] Write a unit test in `tests/unit/test_services.py` for `TodoService.update_task`.
- [X] T019 [P] [US4] Write a unit test in `tests/unit/test_services.py` for `TodoService.mark_task_as_complete`.

**Checkpoint**: At this point, User Stories 1, 2, 3, and 4 should all work.

---

## Phase 5: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Allows a user to remove a task from the list.

**Independent Test**: A user can add a task, then use the `delete` command to remove it, and verify with `view` that the task is gone.

### Implementation for User Story 5

- [X] T020 [US5] Implement the `delete_task` method in the `TodoService` in `src/services.py`.
- [X] T021 [P] [US5] Add the `delete` command to `argparse` in `src/main.py` that calls the `delete_task` service method.

### Tests for User Story 5 ⚠️

- [X] T022 [P] [US5] Write a unit test in `tests/unit/test_services.py` for `TodoService.delete_task`.

**Checkpoint**: All 5 core user stories should now be functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and ensure the application is robust and user-friendly.

- [X] T023 Implement user-friendly feedback messages (e.g., "Task added successfully.") for all commands in `src/main.py`.
- [X] T024 Implement robust error handling (e.g., "Task not found.") for all service methods in `src/services.py` and handle them in `src/main.py`.
- [X] T025 [P] Write integration tests in `tests/integration/test_cli.py` that use `subprocess` to run the CLI and verify the output for all user stories.
- [X] T026 [P] Run the configured linter across the entire `src/` and `tests/` directories and fix all reported issues.
- [X] T027 Final validation of all commands and scenarios listed in `quickstart.md`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion.
- **User Stories (Phases 3-5)**: Depend on Foundational phase completion. They should be implemented in priority order (P1 -> P2 -> P3).
- **Polish (Phase 6)**: Depends on all user stories being complete.

### Within Each User Story

- Tests should be written first to fail, then the implementation should make them pass.
- Service logic should be implemented before the CLI command is hooked up.

---

## Implementation Strategy

### MVP First (User Story 1 & 2 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Stories 1 & 2
4. **STOP and VALIDATE**: Test the `add` and `view` commands independently. This is the core-loop of the application.

### Incremental Delivery

1. Complete MVP (Phases 1-3).
2. Add Phase 4 (Update & Complete). Test independently.
3. Add Phase 5 (Delete). Test independently.
4. Complete Phase 6 (Polish).
