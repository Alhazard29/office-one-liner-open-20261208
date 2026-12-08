"""Office one-liner entry: writes one short joke about office life to
/output/entry.txt. The joke is a fixed string; the program only writes it
out, deterministically, with no network and no input.
"""

import os

JOKE = (
    "Finance rejected my £2.80 train ticket because the receipt was "
    "'unclear'. The £4,000 away-day with the bouncy castle went through "
    "in eleven minutes — signed off by the same person."
)


def main():
    text = JOKE.strip()
    if not (1 <= len(text) <= 280) or not text.strip():
        raise SystemExit("entry text must be 1-280 non-blank characters")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
