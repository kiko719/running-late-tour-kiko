import os
import sys

LINE = "A toddler pressed every elevator button, so I got the guided tour of twelve floors I don't live on."


def validate(line):
    """Competition rules: 1-200 chars, ASCII, single line, no padding."""
    if not (1 <= len(line) <= 200):
        return "invalid length: %d (need 1-200)" % len(line)
    if not line.isascii():
        return "invalid format: not ASCII"
    if "\n" in line or "\r" in line:
        return "invalid format: must be a single line"
    if line != line.strip():
        return "invalid format: leading/trailing whitespace"
    return None


def main():
    error = validate(LINE)
    if error:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(LINE)
    with open(path, "r", encoding="ascii", newline="") as f:
        data = f.read()
    if data != LINE:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
