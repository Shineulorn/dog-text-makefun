"""Dog-text entry for make.fun.

Writes one dog-text line to /output/entry.txt.
"""
import os

# The dog reports in, gravely, like a tiny detective.
ENTRY = "Human. The cat has been staring at the wall for 20 minutes. I have alerted no one. This is between us now."
MAX_CHARS = 160


def main():
    assert 0 < len(ENTRY) <= MAX_CHARS
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
