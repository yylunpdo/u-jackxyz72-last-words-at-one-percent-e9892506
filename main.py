"""Last Words at One Percent — make.fun entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
Single line, 100 characters, UTF-8, no trailing newline.
The joke: the phone kept the owner's 6 a.m. alarm alive all night,
and it rings in nine minutes — after the phone itself is gone.
"""

import os

ENTRY = "I kept your 6 a.m. alarm alive all night. It rings in nine minutes — and I won't be here to hear it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
