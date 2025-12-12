# Tasks: 002-full-stack-todo-app

**Input**: Design documents from `/specs/002-full-stack-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, contracts/openapi.yml

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [ ] T001 Create backend directory structure: `backend/src/api`, `backend/src/models`, `backend/src/services`, `backend/tests`
- [ ] T002 Create frontend directory structure: `frontend/src/components`, `frontend/src/pages`, `frontend/src/services`, `frontend/tests`
- [ ] T003 [P] Initialize backend dependencies: Create `backend/requirements.txt` with `fastapi`, `uvicorn`, `sqlmodel`, `psycopg2-binary`
- [ ] T004 [P] Initialize frontend dependencies: Create `frontend/package.json` with `next`, `react`, `react-dom`, `@better-auth/react`

---

## Phase 2: Foundational - User Story 2 (Authentication)

**Purpose**: Core user authentication that MUST be complete before any other feature can be implemented.
**Goal**: As a new or returning user, I want to be able to sign up for an account and sign in securely.
**Independent Test**: A user can navigate to the sign-up page, create an account, be redirected to the main app, log out, and log back in.

### Implementation for User Story 2

- [ ] T005 [P] [US2] Backend: Create a middleware in `backend/src/api/security.py` to decode and validate JWTs from Better Auth.
- [ ] T006 [US2] Backend: Protect the main API router by applying the JWT middleware in `backend/src/main.py`.
- [ ] T007 [P] [US2] Frontend: Create the sign-up page at `frontend/src/pages/signup.tsx` using Better Auth components.
- [ ] T008 [P] [US2] Frontend: Create the sign-in page at `frontend/src/pages/signin.tsx` using Better Auth components.
- [ ] T009 [US2] Frontend: Create a protected layout component in `frontend/src/components/ProtectedLayout.tsx` that redirects unauthenticated users to the sign-in page.
- [ ] T010 [US2] Frontend: Create a user context provider in `frontend/src/context/UserProvider.tsx` to manage and distribute user session state.
- [ ] T011 [US2] Frontend: Wrap the main application in `frontend/src/pages/_app.tsx` with the Better Auth provider and the UserProvider.

**Checkpoint**: Foundation ready. Users can sign up, log in, and log out. Protected pages are inaccessible to unauthenticated users.

---

## Phase 3: User Story 1 - Manage Personal Todos (Priority: P1) 🎯 MVP

**Goal**: An authenticated user can view, add, update, mark complete, and delete their own tasks.
**Independent Test**: Log in as a user, create a task, see it in the list, edit its content, mark it as complete, and finally delete it.

### Implementation for User Story 1

- [ ] T012 [P] [US1] Backend: Define the `Task` and `User` models in `backend/src/models/task.py` based on `data-model.md`.
- [ ] T013 [P] [US1] Backend: Implement database session management in `backend/src/db.py`.
- [ ] T014 [US1] Backend: Implement the core business logic for task CRUD operations in `backend/src/services/task_service.py`. Ensure all queries are filtered by `user_id`.
- [ ] T015 [US1] Backend: Define the API routes for tasks (`/api/{user_id}/tasks`, etc.) in `backend/src/api/tasks.py`, following the `openapi.yml` contract.
- [ ] T016 [US1] Backend: Mount the tasks router in the main FastAPI application at `backend/src/main.py`.
- [ ] T017 [P] [US1] Frontend: Create an API client in `frontend/src/services/api.ts` with functions to fetch, create, update, and delete tasks.
- [ ] T018 [P] [US1] Frontend: Create the `TaskItem.tsx` component in `frontend/src/components/TaskItem.tsx` to display a single task with its actions (edit, delete, complete).
- [ ] T019 [P] [US1] Frontend: Create the `TaskList.tsx` component in `frontend/src/components/TaskList.tsx` to display a list of `TaskItem` components.
- [ ] T020 [P] [US1] Frontend: Create the `TaskForm.tsx` component in `frontend/src/components/TaskForm.tsx` for adding new tasks.
- [ ] T021 [US1] Frontend: Assemble the main task management UI on the index page `frontend/src/pages/index.tsx`, using the `TaskList` and `TaskForm` components. This page must be wrapped in the `ProtectedLayout`.

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently.

---

## Phase 4: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements that affect the whole application.

- [ ] T022 [P] Create a comprehensive `README.md` at the repository root with setup instructions from `quickstart.md` and an overview of the project.
- [ ] T023 [P] Add basic CSS styling to `frontend/src/styles/globals.css` for a clean, light-themed user interface.
- [ ] T024 [P] Backend: Implement logging for failed requests in `backend/src/main.py` as per `spec.md`.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Can start immediately.
- **Foundational (Phase 2 / US2)**: Depends on Setup completion. BLOCKS User Story 1.
- **User Story 1 (Phase 3)**: Depends on Foundational (Phase 2) completion.
- **Polish (Phase 4)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 2 (Authentication)**: Must be completed first.
- **User Story 1 (Todo Management)**: Depends on User Story 2. A user must be authenticated to manage tasks.

### Within Each User Story

- **Backend**: Models (`T012`) → DB Setup (`T013`) → Services (`T014`) → API Endpoints (`T015`, `T016`).
- **Frontend**: API Client (`T017`) → UI Components (`T018-T020`) → Page Assembly (`T021`).

### Parallel Opportunities

- Backend and frontend setup tasks (`T003`, `T004`) can run in parallel.
- Within a story, backend and frontend development can proceed in parallel after the API contract is firm. For example, `T012-T016` (backend) can be done in parallel with `T017-T021` (frontend).
- Component creation tasks in the frontend (`T018`, `T019`, `T020`) are largely parallelizable.

---

## Implementation Strategy

### MVP First (User Stories 2 & 1)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational (User Story 2 - Authentication).
3. **STOP and VALIDATE**: Test that user registration, login, and logout work correctly.
4. Complete Phase 3: User Story 1 (Todo Management).
5. **STOP and VALIDATE**: Test that a logged-in user can perform all task management operations.
6. Complete Phase 4: Polish.
7. Deploy/demo.
