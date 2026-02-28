# Data Model: Dynamic Greetings Script

**Branch**: `001-dynamic-greetings` | **Date**: 2026-02-28

## Entities

### Greeting

The message produced and emitted by the script.

| Field | Type | Constraints |
|-------|------|-------------|
| `phrase` | string | One of the supported greeting styles (see GreetingStyle) |
| `name` | string | Non-empty; defaults to `"World"` |

**Derived output**: `"{phrase}, {name}!"` — a single line printed to stdout.

**Relationships**: Composed of one Name and one GreetingStyle.

---

### Name

The recipient of the greeting.

| Field | Type | Constraints |
|-------|------|-------------|
| `value` | string | Non-empty; defaults to `"World"` if not supplied or if empty string is provided |

**Validation rules**:
- If absent (not supplied by user): substitute `"World"`.
- If present but empty string (`""`): substitute `"World"`.
- Otherwise: use as-is, including special characters.

---

### GreetingStyle

The phrase used to open the greeting. Determines the "dynamic" variety of the output.

| Style Key | Phrase |
|-----------|--------|
| `hello` | `Hello` |
| `hi` | `Hi` |
| `hey` | `Hey` |
| `greetings` | `Greetings` |
| `howdy` | `Howdy` |

**Selection rules**:
- If `--style` is provided and matches a known key: use that style.
- If `--style` is not provided: select randomly from all available styles.
- If `--style` is provided but unknown: emit an error to stderr and exit non-zero.

**Relationships**: Used by Greeting to compose the output phrase.

## State Transitions

The script is stateless. There are no persistent state transitions. The lifecycle is:

```
invocation → parse arguments → resolve Name → select GreetingStyle → emit Greeting → exit 0
```

Error path:

```
invocation → parse arguments → invalid --style value → emit error to stderr → exit non-zero
```
