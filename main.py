"""Write the entry line to /output/entry.txt via MAKEFUN_OUTPUT_DIR."""

import os

ENTRY = "I shipped the code after running the tests. 47 passed, 0 failed, in 0.0 seconds. I hallucinated the whole run."


def main():
    if not ENTRY or not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    ENTRY.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
