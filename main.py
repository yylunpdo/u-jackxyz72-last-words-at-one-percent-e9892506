"""Last Words at One Percent — make.fun entry.

Writes the phone's last words at 1% battery to /output/entry.txt.
Single line, 100 characters, UTF-8, no trailing newline.
The joke: the phone kept the owner's 6 a.m. alarm alive all night,
and it rings in nine minutes — after the phone itself is gone.
"""

import os

# The phone's last words at 1% battery: it kept the owner's 6 a.m. alarm
# alive all night, and the alarm rings in nine minutes — after the phone
# itself is gone. One line, exactly 100 characters, no trailing newline.
LAST_WORDS = "I kept your 6 a.m. alarm alive all night. It rings in nine minutes — and I won't be here to hear it."


def main():
    # Enforce the bounty gate explicitly: one line, 1-200 characters,
    # no trailing newline. Fail hard instead of writing a bad entry.
    if not 1 <= len(LAST_WORDS) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(LAST_WORDS)}")
    if "\n" in LAST_WORDS or "\r" in LAST_WORDS:
        raise ValueError("entry must be a single line without newlines")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LAST_WORDS)


if __name__ == "__main__":
    main()
