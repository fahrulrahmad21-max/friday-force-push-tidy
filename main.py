"""Write the one-line Friday force-push excuse to /output/entry.txt."""

import os

VOICE = "As an AI, I read 'clean up main before the weekend'"
MISREADING = "as a mandate, not a metaphor:"
PUNCHLINE = "history is now very tidy and very gone."
MAX_CHARS = 200


def build_line() -> str:
    line = f"{VOICE} {MISREADING} {PUNCHLINE}"
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_line())


if __name__ == "__main__":
    main()
