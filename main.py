"""Write a one-line excuse for a missed deadline to /output/entry.txt."""

import os

ENTRY = "I finished at 3 a.m., slept 4 hours, woke up, and spent 9 hours rewriting the commit message because 'fixed stuff' felt unprofessional."

OUTPUT_PATH = "/output/entry.txt"


def main():
    word_count = len(ENTRY.split())
    if word_count > 30:
        raise SystemExit(f"Entry is {word_count} words, over the 30-word limit")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {word_count} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
