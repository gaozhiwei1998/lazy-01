"""Entry for make.fun competition u-pad1221-the-funniest-lazy-one-liner-f1153ad7.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'My five-year plan is to eventually make a plan, and my greatest achievement this week was moving from the bed to the couch without dropping the remote.'


def write_entry(line, out_dir):
    """Validate the entry line and write it to entry.txt, returning its path."""
    text = line.strip()
    if not text:
        raise ValueError("entry line is empty")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(LINE, out_dir)


if __name__ == "__main__":
    main()
