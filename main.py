"""Late Again: Funniest One-Line Excuse.

Writes one original, funny excuse for being late to work to /output/entry.txt.
"""
import os

LINE = "Sorry I'm late \u2014 I got stuck behind a hearse and it felt rude to overtake the dead."

# The gate allows 1-159 characters; fail loudly in development rather than
# shipping an entry the sealed scorer would mark invalid.
assert 1 <= len(LINE) <= 159, f"entry line is {len(LINE)} chars, must be 1-159"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
