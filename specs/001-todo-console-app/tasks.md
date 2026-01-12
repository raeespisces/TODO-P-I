---

description: "Task list for In-Memory Python Todo Console Application implementation"
---

# Tasks: In-Memory Python Todo Console Application

**Input**: Design documents from `/specs/001-todo-console-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as specified in the constitution requiring TDD approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python 3.13+ project with UV package manager
- [X] T003 [P] Create src directory structure: models/, services/, cli/, lib/
- [X] T004 [P] Create tests directory structure: unit/, integration/, contract/
- [X] T005 Create pyproject.toml with project metadata and dependencies

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 [P] Create Task model in src/models/task.py with ID, title, description, status attributes
- [X] T007 [P] Create TaskService in src/services/task_service.py with in-memory storage using dictionary
- [X] T008 [P] Create utility functions in src/lib/utils.py for input validation and formatting
- [X] T009 Create basic CLI structure in src/cli/main.py with command parsing
- [X] T010 Create basic test structure for unit tests in tests/unit/
- [X] T011 [P] Set up pytest configuration for testing

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks with a title and description

**Independent Test**: Can be fully tested by adding a new task and verifying it appears in the task list, delivering the core value of task management.

### Tests for User Story 1 (TDD approach) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T012 [P] [US1] Unit test for Task model validation in tests/unit/models/test_task.py
- [X] T013 [P] [US1] Unit test for TaskService add_task method in tests/unit/services/test_task_service.py
- [X] T014 [P] [US1] Contract test for add command in tests/contract/test_cli_contract.py

### Implementation for User Story 1

- [X] T015 [US1] Implement Task model validation for required fields and length limits in src/models/task.py
- [X] T016 [US1] Implement add_task method in TaskService with ID generation in src/services/task_service.py
- [X] T017 [US1] Implement add command parsing in CLI main.py
- [X] T018 [US1] Connect add command to TaskService in src/cli/main.py
- [X] T019 [US1] Add error handling for missing title in src/cli/main.py and src/services/task_service.py
- [X] T020 [US1] Add success message display for task creation in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1)

**Goal**: Enable users to view all tasks with their status indicators

**Independent Test**: Can be fully tested by adding tasks and then listing them, delivering visibility into the user's task list.

### Tests for User Story 2 (TDD approach) ⚠️

- [X] T021 [P] [US2] Unit test for TaskService list_tasks method in tests/unit/services/test_task_service.py
- [X] T022 [P] [US2] Contract test for list command in tests/contract/test_cli_contract.py

### Implementation for User Story 2

- [X] T023 [US2] Implement list_tasks method in TaskService in src/services/task_service.py
- [X] T024 [US2] Implement list command parsing in CLI main.py
- [X] T025 [US2] Connect list command to TaskService in src/cli/main.py
- [X] T026 [US2] Format task display with ID, status, title, and description in src/cli/main.py
- [X] T027 [US2] Handle empty task list case with appropriate message in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete to track progress

**Independent Test**: Can be fully tested by marking tasks as complete/incomplete and verifying the status changes, delivering the value of progress tracking.

### Tests for User Story 3 (TDD approach) ⚠️

- [X] T028 [P] [US3] Unit test for TaskService mark_complete method in tests/unit/services/test_task_service.py
- [X] T029 [P] [US3] Unit test for TaskService mark_incomplete method in tests/unit/services/test_task_service.py
- [X] T030 [P] [US3] Contract test for complete command in tests/contract/test_cli_contract.py
- [X] T031 [P] [US3] Contract test for incomplete command in tests/contract/test_cli_contract.py

### Implementation for User Story 3

- [X] T032 [US3] Implement mark_complete method in TaskService in src/services/task_service.py
- [X] T033 [US3] Implement mark_incomplete method in TaskService in src/services/task_service.py
- [X] T034 [US3] Implement complete command parsing in CLI main.py
- [X] T035 [US3] Implement incomplete command parsing in CLI main.py
- [X] T036 [US3] Connect complete command to TaskService in src/cli/main.py
- [X] T037 [US3] Connect incomplete command to TaskService in src/cli/main.py
- [X] T038 [US3] Add error handling for invalid task IDs in src/cli/main.py and src/services/task_service.py

**Checkpoint**: All user stories implemented so far should be independently functional

---

## Phase 6: User Story 4 - Update Existing Task (Priority: P2)

**Goal**: Enable users to update existing tasks to modify titles or descriptions

**Independent Test**: Can be fully tested by updating a task and verifying the changes are reflected, delivering the value of task modification.

### Tests for User Story 4 (TDD approach) ⚠️

- [X] T039 [P] [US4] Unit test for TaskService update_task method in tests/unit/services/test_task_service.py
- [X] T040 [P] [US4] Contract test for update command in tests/contract/test_cli_contract.py

### Implementation for User Story 4

- [X] T041 [US4] Implement update_task method in TaskService in src/services/task_service.py
- [X] T042 [US4] Implement update command parsing in CLI main.py
- [X] T043 [US4] Connect update command to TaskService in src/cli/main.py
- [X] T044 [US4] Add validation for required fields in update operation in src/services/task_service.py
- [X] T045 [US4] Add error handling for invalid task IDs in src/cli/main.py and src/services/task_service.py

**Checkpoint**: All user stories implemented so far should be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P3)

**Goal**: Enable users to delete tasks that are no longer needed to keep the task list clean

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the list, delivering the value of task cleanup.

### Tests for User Story 5 (TDD approach) ⚠️

- [X] T046 [P] [US5] Unit test for TaskService delete_task method in tests/unit/services/test_task_service.py
- [X] T047 [P] [US5] Contract test for delete command in tests/contract/test_cli_contract.py

### Implementation for User Story 5

- [X] T048 [US5] Implement delete_task method in TaskService in src/services/task_service.py
- [X] T049 [US5] Implement delete command parsing in CLI main.py
- [X] T050 [US5] Connect delete command to TaskService in src/cli/main.py
- [X] T051 [US5] Add error handling for invalid task IDs in src/cli/main.py and src/services/task_service.py
- [X] T052 [US5] Add confirmation prompt for delete operation in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T053 [P] Documentation updates in README.md with setup and usage instructions
- [X] T054 Code cleanup and refactoring across all modules
- [X] T055 [P] Additional unit tests in tests/unit/ to improve coverage
- [X] T056 [P] Integration tests in tests/integration/ to test CLI flow
- [X] T057 Error handling improvements across all modules
- [X] T058 [P] Input validation improvements in src/lib/utils.py
- [X] T059 Run quickstart.md validation to ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with other stories but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task: "Unit test for Task model validation in tests/unit/models/test_task.py"
Task: "Unit test for TaskService add_task method in tests/unit/services/test_task_service.py"
Task: "Contract test for add command in tests/contract/test_cli_contract.py"

# Launch all implementation tasks for User Story 1 together:
Task: "Implement Task model validation for required fields and length limits in src/models/task.py"
Task: "Implement add_task method in TaskService with ID generation in src/services/task_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence