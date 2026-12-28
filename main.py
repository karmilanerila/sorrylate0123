from pathlib import Path

ENTRY = "Sorry, I filed your message under 'reply properly,' which is where texts go to become archaeology."


def main():
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 0 < len(ENTRY) <= 160, len(ENTRY)
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path(__file__).parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"{len(ENTRY)} chars, 1 line")


if __name__ == "__main__":
    main()
