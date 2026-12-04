"""Entrypoint for the make.fun micro entry: Bitcoin Prediction Price Tomorrow.

Writes the entry text to <MAKEFUN_OUTPUT_DIR>/entry.txt.
Standard library only.
"""

import os

# The entry text, exactly as submitted (one trailing newline added on write).
# Output directory comes from MAKEFUN_OUTPUT_DIR (default: out).
CONTENT = """Bitcoin closes 6 December at $54,800. After the 3 December crash from ~$59,500 to a $50,900 low, buyers defended $50,000 and panic is fading; oversold bounces typically retrace a third of the drop. Risk: a fresh quantum headline could break $50,000, sending it toward $48,000."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CONTENT)
        f.write("\n")

if __name__ == "__main__":
    main()
