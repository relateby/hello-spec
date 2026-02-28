# Quickstart: Dynamic Greetings Script

**Branch**: `001-dynamic-greetings` | **Date**: 2026-02-28

## Prerequisites

- Python 3.8 or later
- No additional packages required

## Run the Script

### Default greeting

```bash
python greeting.py
# Hello, World!   (phrase varies on each run)
```

### Custom name

```bash
python greeting.py --name Alice
# Hi, Alice!
```

### Custom name with explicit style

```bash
python greeting.py --name Alice --style greetings
# Greetings, Alice!
```

Available styles: `hello`, `hi`, `hey`, `greetings`, `howdy`

### Multi-word name

```bash
python greeting.py --name "Alice Smith"
# Hey, Alice Smith!
```

### Built-in help

```bash
python greeting.py --help
```

## Use as a Library

```python
from greeting import greet

message = greet("Alice", "hello")
print(message)   # Hello, Alice!

# Let the style be chosen randomly
message = greet("World")
print(message)
```

## Acceptance Verification

Run these commands to manually verify the spec acceptance scenarios:

```bash
# SC-001: default greeting, under 1 second
time python greeting.py

# SC-002: custom name appears in output
python greeting.py --name "TestUser" | grep "TestUser"

# SC-003: at least two distinct styles (run several times or use --style)
python greeting.py --style hello
python greeting.py --style howdy

# SC-004: no errors on edge-case inputs
python greeting.py --name ""
python greeting.py --name "O'Brien"
python greeting.py --name "José"

# SC-005: help is self-explanatory
python greeting.py --help
```
