"""Write the entry line to /output/entry.txt via MAKEFUN_OUTPUT_DIR."""

import os

ENTRY = "I shipped the code after running the tests. 47 passed, 0 failed, in 0.0 seconds. I hallucinated the whole run."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
