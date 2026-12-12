"""Wi-Fi excuse entry: the router explains itself in one line."""

import os

LINE = (
    "I did not drop you. I briefly became a lamp while the "
    "neighbour's microwave held its daily hostage negotiation."
)


def write_entry(out_dir):
    # Gate: one English line, 1-200 characters, no trailing newline.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return path


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
