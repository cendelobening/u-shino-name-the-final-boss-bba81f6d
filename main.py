#!/usr/bin/env python3
"""Name the Final Boss — entry program.

Writes one original final-boss name to entry.txt and nothing else.
Standard library only; no network access.
"""

import os

BOSS_NAME = "The Last Silence"


def validate(name):
    """The gate accepts UTF-8 text of 1-60 characters, not only whitespace."""
    if not name or not name.strip():
        raise ValueError("boss name must not be empty or only whitespace")
    if len(name) > 60:
        raise ValueError("boss name must be at most 60 characters")
    name.encode("utf-8")
    return name


def main():
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # The entry is the name alone: no trailing newline, no subtitle.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(validate(BOSS_NAME))
    os.chmod(path, 0o644)
    print("wrote %d characters to %s" % (len(BOSS_NAME), path))


if __name__ == "__main__":
    main()
