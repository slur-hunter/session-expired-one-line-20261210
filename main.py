import os
import sys

LINE = "Session expired. You were one click from done. That click is gone now. So is everything before it."


def main():
    # Validate the entry before writing: the gate requires exactly one
    # line of 1-199 UTF-8 chars, not whitespace-only. Refuse loudly
    # rather than silently writing an invalid entry.
    if "\n" in LINE or "\r" in LINE:
        print("error: entry must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE.encode("utf-8")) <= 199 or not LINE.strip():
        print("error: entry must be 1-199 chars, not whitespace-only",
              file=sys.stderr)
        return 1
    # An empty MAKEFUN_OUTPUT_DIR must fall back to /output: os.path.join
    # with "" would otherwise write entry.txt into the working directory.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
