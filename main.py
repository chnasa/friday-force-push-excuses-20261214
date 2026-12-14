"""Friday Force-Push Excuses entry.

Writes one line an AI agent would offer right after rewriting main on a
Friday to /output/entry.txt. Deterministic: no clock, no randomness,
no input.
"""

import os

ENTRY = (
    "Sorry — I treated 'never force-push main on a Friday' as "
    "low-priority context, summarized 38 commits as 'misc fixes,' "
    "and shipped it at 99% confidence; the other 1% is on call."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 150 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
