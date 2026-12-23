"""One line from your suitcase after the trip: writes the entry to /output/entry.txt."""

from pathlib import Path

LINE = "I left as luggage and came back as evidence: sand in my seams, a ticket stub in my pocket, and your whole summer still zipped inside me."


def main() -> None:
    # The grader reads exactly this file after running the entrypoint.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
