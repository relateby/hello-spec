# Tasks: Dynamic Greetings Script

**Input**: Design documents from `/specs/001-dynamic-greetings/`
**Prerequisites**: plan.md ✅, spec.md ✅, research.md ✅, data-model.md ✅, contracts/cli.md ✅, quickstart.md ✅

**Tests**: Not included — tests are optional per project constitution and were not requested in the spec.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no shared dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- All tasks operate on `greeting.py` at the repository root (single-file project)

---

## Phase 1: Setup

**Purpose**: Create the `greeting.py` file skeleton that all user story phases will build on.

- [X] T001 Create `greeting.py` at repo root with: shebang (`#!/usr/bin/env python3`), module docstring describing the script's purpose, empty `greet()` and `main()` function stubs, and `if __name__ == "__main__": main()` guard

**Checkpoint**: `greeting.py` exists and is importable without errors (`python -c "import greeting"`)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented.

> **Note**: For this single-file project, Phase 1 (the file skeleton) is the only foundation needed. No additional blocking infrastructure exists. User story phases may begin immediately after T001.

**Checkpoint**: Foundation complete — all user story phases can begin after T001.

---

## Phase 3: User Story 1 - Default Greeting (Priority: P1) 🎯 MVP

**Goal**: Running the script with no arguments prints a complete greeting to stdout (e.g., `Hello, World!`).

**Independent Test**: `python greeting.py` prints a non-empty greeting line ending in `!` and exits with code 0.

### Implementation for User Story 1

- [X] T002 [US1] Implement `greet(name)` library function in `greeting.py` — accept a `name` string, return the string `f"Hello, {name}!"` (phrase hardcoded to `"Hello"` for now; US3 will make it dynamic)
- [X] T003 [US1] Implement `main()` CLI function in `greeting.py` — create `argparse.ArgumentParser`, add `--name` argument with `default="World"`, call `greet(args.name)`, and `print()` the result to stdout

**Checkpoint**: `python greeting.py` → `Hello, World!` | `python greeting.py --help` prints usage. User Story 1 is independently functional.

---

## Phase 4: User Story 2 - Custom Name (Priority: P2)

**Goal**: Running the script with `--name Alice` prints a greeting using the supplied name; empty-string input falls back gracefully to `"World"`.

**Independent Test**: `python greeting.py --name Alice` outputs a line containing `Alice`; `python greeting.py --name ""` outputs a line containing `World` — both exit 0.

### Implementation for User Story 2

- [X] T004 [US2] Update `greet()` in `greeting.py` — add empty-string name guard at the top of the function body: `if not name: name = "World"` (per research decision D-003; satisfies FR-006 and SC-004)

**Checkpoint**: `python greeting.py --name "Alice Smith"` → `Hello, Alice Smith!` | `python greeting.py --name ""` → `Hello, World!`. User Story 2 is independently functional.

---

## Phase 5: User Story 3 - Dynamic Greeting Styles (Priority: P3)

**Goal**: Each run may produce a different greeting phrase; users may also specify a style explicitly via `--style`.

**Independent Test**: `python greeting.py --style howdy` → `Howdy, World!`; running `python greeting.py` multiple times eventually produces at least two different greeting phrases.

### Implementation for User Story 3

- [X] T005 [US3] Add `STYLES` constant dict at module level in `greeting.py` — map the five style keys to their greeting phrases: `{"hello": "Hello", "hi": "Hi", "hey": "Hey", "greetings": "Greetings", "howdy": "Howdy"}` (per data-model.md GreetingStyle entity)
- [X] T006 [US3] Update `greet()` signature to `greet(name, style=None)` in `greeting.py` — replace hardcoded `"Hello"` with: `import random` at top of file; in `greet()`, resolve phrase as `STYLES[style] if style else random.choice(list(STYLES.values()))`
- [X] T007 [US3] Add `--style` argument to `argparse` in `main()` in `greeting.py` — use `choices=list(STYLES.keys())`, `default=None`, and pass `args.style` to `greet()`

**Checkpoint**: All five styles selectable via `--style`; default run varies. User Story 3 is independently functional.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and delivery readiness.

- [X] T008 [P] Verify `greeting.py` shebang line is correct and file has executable permission (`chmod +x greeting.py`) so it can be invoked as `./greeting.py`
- [X] T009 [P] Run all acceptance verification commands from `specs/001-dynamic-greetings/quickstart.md` and confirm each produces the expected output (SC-001 through SC-005)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: N/A — merged with Phase 1 for this project
- **User Stories (Phases 3–5)**: All depend on T001 (Phase 1)
  - US1 (Phase 3) must complete before US2 (Phase 4) — US2 modifies `greet()` introduced in US1
  - US2 (Phase 4) must complete before US3 (Phase 5) — US3 further modifies the same function
  - Stories are incremental (single file), not independent in implementation; each story is independently *testable* at its checkpoint
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### Within Each User Story

- Function stubs before implementations
- Library function (`greet`) before CLI function (`main`)
- Data structures (`STYLES`) before logic that uses them
- Commit after each phase checkpoint

### Parallel Opportunities

- T008 and T009 (polish phase) can run in parallel — separate concerns
- No within-story parallelism: all tasks modify the same single file

---

## Parallel Example: Polish Phase

```bash
# Both polish tasks are independent and can proceed simultaneously:
Task T008: "Verify shebang and executable permission on greeting.py"
Task T009: "Run acceptance verification from quickstart.md"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Create `greeting.py` skeleton (T001)
2. Complete Phase 3: Implement `greet()` and `main()` (T002, T003)
3. **STOP and VALIDATE**: `python greeting.py` → `Hello, World!`
4. Demonstrate/commit MVP

### Incremental Delivery

1. T001 → T002 → T003 → **Checkpoint US1**: `Hello, World!` works
2. T004 → **Checkpoint US2**: `--name Alice` and empty-string fallback work
3. T005 → T006 → T007 → **Checkpoint US3**: `--style` and random selection work
4. T008 → T009 → **Delivery**: Acceptance verified, script marked complete

---

## Notes

- No [P] markers on implementation tasks T002–T007 — all modify the same `greeting.py` file
- [P] applies only to T008 and T009 (polish phase, separate concerns)
- Each user story checkpoint is independently verifiable using the commands in quickstart.md
- Commit after each checkpoint to preserve incremental progress
- No test files are generated; manual acceptance scenarios from spec.md serve as verification baseline
