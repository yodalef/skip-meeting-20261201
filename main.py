"""One-line entry for the make.fun bounty."""

TEXT = "Sorry — my calendar double-booked me with a nap I scheduled during the last meeting, and the nap has seniority."
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(text)}")
    return text


def main() -> None:
    import os
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry() + "\n")
    print(entry())


if __name__ == "__main__":
    main()
