"""Last words of a phone at 1% battery.

Prints exactly one line (under 200 characters) to stdout.
Standard library only.
"""

ENTRY = (
    "I've been at 1% for twenty minutes, so either I'm immortal or this "
    "little red bar has been lying to us both. Tell my 47 open tabs I "
    "loved them."
)


MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the competition gate: 1-200 chars, not only whitespace."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if "\n" in stripped:
        raise ValueError("entry must be a single line")
    return text


FALLBACK = "I've been at 1% for twenty minutes. Either I'm immortal or this bar is lying."


def get_entry() -> str:
    """Return the entry, falling back to a short safe line if it ever fails."""
    try:
        return validate(ENTRY)
    except ValueError:
        return validate(FALLBACK)


def main() -> int:
    print(get_entry())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
