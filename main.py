import os

ENTRY = (
    "Sorry, I read your text at 9:04, agreed instantly, "
    "defended you twice since, and never told the one person waiting: you."
)


def main() -> None:
    assert len(ENTRY) <= 160
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
