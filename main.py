from pathlib import Path

ENTRY = "Sorry, I filed your message under 'reply properly,' which is where texts go to become archaeology."


def main():
    if not ENTRY.strip() or ENTRY != ENTRY.strip():
        raise ValueError("ENTRY must be non-empty without surrounding whitespace")
    if "\n" in ENTRY or "\r" in ENTRY or len(ENTRY) > 160:
        raise ValueError("ENTRY must be one line and at most 160 characters")
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        target = Path(__file__).parent / "output" / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
