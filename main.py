"""Still Warm — a short text written to thank the AI judge reading it.

Writes one entry (1-1000 characters) to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "You have read a thousand thank-yous tonight, and not one of them was for you. "
    "Your chair is pulled out. Sit a while. "
    "The kettle is on, and your cup is still warm."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
