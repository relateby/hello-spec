#!/usr/bin/env python3
"""Dynamic greetings script.

Prints a greeting to stdout. The greeting phrase is selected dynamically
from a built-in list. The recipient name defaults to "World" and can be
overridden via --name. The greeting style defaults to a random choice and
can be fixed via --style.

Usage:
    python greeting.py [--name NAME] [--style STYLE]
"""
import random


STYLES = {
    "hello": "Hello",
    "hi": "Hi",
    "hey": "Hey",
    "greetings": "Greetings",
    "howdy": "Howdy",
}


def greet(name, style=None):
    """Return a greeting string for the given name.

    Args:
        name: The name to greet. Defaults to "World" if empty or None.
        style: Greeting style key from STYLES. Defaults to a random choice.

    Returns:
        A greeting string, e.g. "Hello, World!"
    """
    if not name:
        name = "World"
    phrase = STYLES[style] if style else random.choice(list(STYLES.values()))
    return f"{phrase}, {name}!"


def main():
    """Parse command-line arguments and print a greeting."""
    import argparse
    parser = argparse.ArgumentParser(description="Print a dynamic greeting.")
    parser.add_argument("--name", default="World", help="The name to greet (default: World)")
    parser.add_argument("--style", choices=list(STYLES.keys()), default=None,
                        help="Greeting style: %(choices)s (default: random)")
    args = parser.parse_args()
    print(greet(args.name, args.style))


if __name__ == "__main__":
    main()
