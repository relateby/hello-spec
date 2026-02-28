# CLI Contract: greeting.py

**Branch**: `001-dynamic-greetings` | **Date**: 2026-02-28

## Invocation

```
greeting.py [--name NAME] [--style STYLE] [--help]
```

## Arguments

| Argument | Type | Required | Default | Description |
|----------|------|----------|---------|-------------|
| `--name NAME` | string | No | `World` | The name to greet. Empty string falls back to `World`. |
| `--style STYLE` | string | No | random | Greeting style key. One of: `hello`, `hi`, `hey`, `greetings`, `howdy`. |
| `--help` / `-h` | flag | No | — | Print usage and exit 0. |

## Output Contract

### stdout

On success, exactly one line is written to stdout:

```
{Phrase}, {Name}!
```

**Examples**:

```
Hello, World!
Hi, Alice!
Greetings, Alice Smith!
```

### stderr

On error, a human-readable message is written to stderr. Nothing is written to stdout.

**Example** (unknown `--style` value):

```
greeting.py: error: argument --style: invalid choice: 'sup' (choose from hello, hi, hey, greetings, howdy)
```

## Exit Codes

| Code | Meaning |
|------|---------|
| `0` | Success — greeting printed to stdout |
| `2` | Argument error — `argparse` exits with code 2 on invalid arguments |

## Constraints

- No stdin is consumed.
- No files are read or written.
- No network access.
- Output is always a single line terminated by a newline character.
- Script is independently executable: `python greeting.py` or `python3 greeting.py`.
- The `greet(name, style)` function is importable for use as a library: `from greeting import greet`.
