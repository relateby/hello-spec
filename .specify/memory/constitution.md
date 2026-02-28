<!-- SYNC IMPACT REPORT
Version change: (none) → 1.0.0 (initial ratification)
Modified principles: N/A — initial document
Added sections:
  - I. Library-First
  - II. CLI Interface
  - III. Simplicity
  - Technology Stack
  - Development Workflow
  - Governance
Templates reviewed:
  - .specify/templates/plan-template.md ✅ aligned (Constitution Check section present)
  - .specify/templates/spec-template.md ✅ aligned (no constitution-specific structural changes required)
  - .specify/templates/tasks-template.md ✅ aligned (phase structure matches library-first approach)
  - .specify/templates/agent-file-template.md ✅ no outdated references
Deferred TODOs:
  - LANGUAGE: Technology stack not yet determined (specify in first feature plan)
  - PACKAGE_MANAGER: Package manager not yet determined
-->

# hello-spec Constitution

## Core Principles

### I. Library-First

Every feature MUST begin as a standalone library before any CLI wrapper or integration layer is
added. Libraries MUST be:

- Self-contained with no hidden side-effect dependencies on other project internals
- Independently importable and usable without the CLI layer
- Documented with a clear, single stated purpose; organizational-only libraries are not permitted

Rationale: A library-first approach enforces clean separation of concerns, makes features reusable
across contexts, and prevents coupling between the interface layer and core logic.

### II. CLI Interface

Every library MUST expose its primary functionality through a CLI. The CLI MUST:

- Accept input via stdin and/or positional/named arguments
- Emit primary output to stdout
- Emit errors and diagnostic messages to stderr
- Support at minimum a human-readable output format; JSON output SHOULD be supported where
  structured data is returned

Rationale: A consistent text-in/text-out contract makes features composable in shell pipelines,
scriptable, and trivially testable without a dedicated test framework.

### III. Simplicity

Complexity MUST be justified. When two approaches achieve the same goal, the simpler one MUST be
chosen unless a concrete, documented reason exists for the alternative. Specifically:

- Apply YAGNI: do not implement for hypothetical future requirements
- Prefer flat over nested structures
- Introduce abstractions only when the same logic appears in three or more distinct places
- Every deviation from simplicity MUST be recorded in the plan's Complexity Tracking table

Rationale: Premature complexity is the primary source of maintenance burden. Every added
abstraction must earn its place by solving an existing, not imagined, problem.

## Technology Stack

Records agreed technology decisions for the hello-spec project. Entries are updated as features
are planned and MUST be reflected in each feature's `plan.md`.

- **Language**: TODO(LANGUAGE): Not yet determined — specify in first feature plan
- **Package manager**: TODO(PACKAGE_MANAGER): Not yet determined — specify in first feature plan
- **Testing**: Tests are optional per project policy; if adopted, record runner here

## Development Workflow

- Feature work begins with a specification (`spec.md`) and implementation plan (`plan.md`) before
  any code is written.
- Tasks are tracked in `tasks.md` organized by user story to enable independent delivery.
- Each user story MUST be independently implementable, testable, and demonstrable as an MVP slice.
- Code MUST be committed after each completed task or logical group of tasks.
- Complexity violations (deviations from Principle III) MUST be documented in the plan's
  Complexity Tracking table with explicit justification before implementation begins.

## Governance

This Constitution supersedes all other project practices and informal conventions. Any amendment
requires:

1. A written description of the change and its rationale.
2. An update to the version line following semantic versioning:
   - MAJOR: backward-incompatible governance changes or principle removals/redefinitions
   - MINOR: new principle or section added, or materially expanded guidance
   - PATCH: clarifications, wording fixes, non-semantic refinements
3. Propagation checks across all dependent templates (plan, spec, tasks).

All feature plans MUST include a Constitution Check section verifying alignment with all three
principles before Phase 0 research begins. Non-compliant plans MUST not proceed to implementation.

**Version**: 1.0.0 | **Ratified**: 2026-02-28 | **Last Amended**: 2026-02-28
