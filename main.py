"""One sentence that makes a stranger smile.

Writes the entry sentence to /output/entry.txt (or the path given by
ENTRY_OUTPUT / OUTPUT_DIR / MAKEFUN_OUTPUT_DIR). Stdlib only.
"""

import os

ENTRY = (
    "The old man at the corner bakery saves the last croissant for "
    "whoever looks like they need a win, and today, my friend, that "
    "is unmistakably you."
)


def resolve_output_path():
    """Return the output path, honouring env overrides first."""
    env_path = os.environ.get("ENTRY_OUTPUT")
    if env_path:
        return env_path
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def validate_entry(text):
    """Guard: one sentence, 1-280 chars, not only whitespace, no links."""
    stripped = text.strip()
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert stripped, "entry must not be only whitespace"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "://" not in text, "no links allowed"
    return text


def main():
    entry = validate_entry(ENTRY)
    path = resolve_output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    # Read-back verification: the written file must match byte for byte.
    with open(path, "r", encoding="utf-8") as handle:
        assert handle.read() == entry, "read-back mismatch"


if __name__ == "__main__":
    main()
