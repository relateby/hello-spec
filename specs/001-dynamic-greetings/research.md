# Research: Dynamic Greetings Script

**Branch**: `001-dynamic-greetings` | **Date**: 2026-02-28

## Decisions

### D-001: CLI Argument Parsing

**Decision**: Use `argparse` from the Python standard library.

**Rationale**: `argparse` is the idiomatic Python CLI argument parser. It is part of the standard library (no extra dependency), automatically generates `--help` output (satisfying SC-005), handles missing arguments with user-friendly error messages (supporting FR-006), and accepts `--name` and `--style` as named arguments.

**Alternatives considered**:
- `sys.argv` directly — simpler but requires manual error handling, no auto `--help`.
- `click` (third-party) — more ergonomic for complex CLIs but introduces an external dependency, violating the constitution's "no dependencies beyond the standard library" rule.

---

### D-002: Dynamic Greeting Implementation

**Decision**: The script holds a fixed dict of named greeting styles (`hello`, `hi`, `hey`, `greetings`, `howdy`). When no `--style` is provided, one is selected at random using `random.choice`. When `--style` is provided, the named style is used.

**Rationale**: Random selection on each invocation is the simplest implementation of "dynamic" behavior — it requires only a list and `random.choice`, no user state, and no additional abstractions. Exposing `--style` as an optional override satisfies User Story 3's acceptance scenario for selectable styles and makes the behavior deterministic when needed (e.g., for testing).

**Alternatives considered**:
- Random-only (no `--style` flag) — simpler but makes output non-deterministic, harder to test predictably and the spec implies style selection is desirable.
- Enum class for styles — adds a class where a plain dict suffices; rejected per Principle III (Simplicity).
- External data file for phrases — unnecessary indirection for five static strings.

---

### D-003: Empty / Missing Name Handling

**Decision**: `argparse` `default="World"` covers the missing-name case. An explicit guard converts an empty-string argument (`--name ""`) back to `"World"` inside `greet()`.

**Rationale**: `argparse` handles the absent-argument case natively. The empty-string case (`--name ""`) is valid shell syntax and must be handled explicitly to satisfy FR-006 and SC-004. A single `if not name: name = "World"` line is the minimal fix.

**Alternatives considered**:
- Raising an error on empty string — technically valid but contradicts FR-006 ("gracefully fall back").
- Validator function — over-engineered for a single guard condition.

---

### D-004: Testing Approach

**Decision**: No test file is created in this feature; testing is deferred per the constitution ("Tests are optional per project policy").

**Rationale**: The constitution explicitly marks tests as optional. The script's logic is simple enough that the manual acceptance scenarios in the spec serve as the verification baseline. A test file can be added later if/when the project adopts pytest.

**Alternatives considered**:
- Inline doctest — lightweight but couples tests to docstrings; adds noise for minimal gain on a five-line function.
- pytest unit test file — the right choice if tests are adopted; not required now.

---

### D-005: Special Characters in Names

**Decision**: Pass special characters through unchanged. No sanitization.

**Rationale**: The script writes to stdout only; there is no shell execution, database write, or HTML rendering that would create a security or correctness concern. Passing `"Alice O'Brien"` or `"José"` verbatim to `print()` produces the correct output without any additional handling.

**Alternatives considered**:
- Character stripping — would silently corrupt valid names; rejected.
- Encoding normalization — unnecessary for stdout output.
