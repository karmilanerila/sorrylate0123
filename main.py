"""Print the winning late-reply excuse: one specific scene, sticky detail,
last-word twist, still sendable as a real text."""

EXCUSE = "Sorry—I answered you in a dream and woke up offended you hadn't replied."


def main() -> None:
    # Brief cap is 160 characters; the chosen line is 72.
    assert len(EXCUSE) <= 160
    print(EXCUSE)


if __name__ == "__main__":
    main()
