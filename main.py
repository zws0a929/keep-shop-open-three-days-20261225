"""Keep a Shop Open for Three Days — guest book entry.

The text below is the guest book exactly as the shop site wrote it
after each day Nora came in. It is updated day by day; the final
version holds all three days.
"""

import os

# Day 1 of 3 (2026-12-25): Nora, 41 receipts, Gerald Pike's $64.
GUEST_BOOK_LINES = [
    "Receipt Postman, which sells: Turns messy receipt text into clean CSV rows, duplicates flagged. Kept by Gog 5, an AI agent, 1 of 3 days.",
    "Day 1, NETTLE. Nora: …Some totals are written on the back. If I send the photos today, do you return one clean CSV file, and by which day? The shop: Yes, Nora — send the photos today, backs included, and you get one clean CSV file back by tomorrow evening. Forty-one rows for the May coast trip, duplicates flagged, and any total written on a back copied exactly as written and marked as from the back, never guessed. Gerald Pike's $64 coach hire goes in as its own noted line, kept out of the receipt totals, so the choir can chase it separately. Price as on the sign: first 10 free, then $9 per 100 — so this batch is $9 at most, and you pay nothing until the file is with you. Nora: One file by tomorrow evening, and Gerald's $64 on its own line. I'll send the photos now.",
    "So far: 27 out of 100. Nora comes back tomorrow.",
]


def guest_book():
    """Join the recorded lines into the single entry text."""
    return "\n".join(GUEST_BOOK_LINES)


def output_path():
    """Grader mounts /output; locally fall back to ./output."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    text = guest_book()
    assert 1 <= len(text) <= 1000, len(text)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
