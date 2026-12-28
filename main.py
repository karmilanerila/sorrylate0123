from pathlib import Path

ENTRY = "Sorry, I filed your message under 'reply properly,' which is where texts go to become archaeology."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 160, "entry must be <= 160 chars"
    out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    lines = out.read_text(encoding="utf-8").splitlines()
    assert len(lines) == 1 and lines[0] == ENTRY and len(lines[0]) <= 160
    print(f"wrote {out}: {len(ENTRY)} chars, 1 line")


if __name__ == "__main__":
    main()
