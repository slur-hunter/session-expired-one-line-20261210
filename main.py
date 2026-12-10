import os
import sys

LINE = "The site logged you out one click from done. That click is gone now. So is everything before it."

def main():
    # Validate the line before writing: exactly one line, 1-199 UTF-8
    # chars, not whitespace-only. Fail loudly instead of writing an
    # invalid entry that would score Valid 0.
    if "\n" in LINE or "\r" in LINE:
        sys.stderr.write("error: line must be a single line\n")
        return 1
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        sys.stderr.write("error: line must be 1-199 chars, not blank\n")
        return 1
    if len(LINE.encode("utf-8")) != 96:
        sys.stderr.write("error: line must be 96 bytes\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0

if __name__ == "__main__":
    sys.exit(main())
