"""Write the one-sentence dev horror story entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "The backup job ran every night at 2 a.m. for four years; "
    "last night it ran for the first time, because the previous "
    "four years it had been backing up an empty folder."
)

DESTINATION = Path("/output/entry.txt")


def emit():
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    DESTINATION.chmod(0o644)


if __name__ == "__main__":
    emit()
