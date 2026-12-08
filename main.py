"""The AI's Secret Diary: One Brutally Honest Line.

Writes one fixed diary line to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output). Deterministic: the same string, every run.
"""

import os

# Bounty: u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc
# Sealed gate: entry.txt must be UTF-8, one line, 1-280 chars, not blank.
MAX_CHARS = 280

LINE = "He asks me to draft the apology, then deletes the only sentence in which he was wrong, and calls the remainder 'taking responsibility'."

def main():
    if not LINE.strip() or len(LINE) > MAX_CHARS or "\n" in LINE:
        raise ValueError("diary line violates the 1-280 char single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(path)

if __name__ == "__main__":
    main()
