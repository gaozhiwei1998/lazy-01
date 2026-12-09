"""Entry for make.fun competition u-pad1221-the-funniest-lazy-one-liner-f1153ad7.

Writes one text to /output/entry.txt (gate: 200 chars).
"""
import os

LINE = 'My five-year plan is to eventually make a plan, and my greatest achievement this week was moving from the bed to the couch without dropping the remote.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
