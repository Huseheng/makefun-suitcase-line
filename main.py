"""One line from your suitcase after the trip: writes the entry to /output/entry.txt."""

import os

LINE = 'I left as luggage and came back as evidence: sand in my seams, a ticket stub in my pocket, and your whole summer still zipped inside me.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
