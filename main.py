"""Second Story: an App Store listing for a late-excuse app that
remembers what you told your manager last time.

Writes the listing to /output/entry.txt (override the directory with
OUTPUT_DIR). Deterministic: every run produces the same bytes.
"""

import os

LISTING = """Second Story keeps your late excuses consistent, so your manager never hears the same one twice.

Running late? Say how many minutes, and who is waiting:
• Remembers what you claimed last Tuesday, and to whom
• Sizes the story to the delay: nine minutes, small; forty, Rosa from 4B
• Writes one calm line you can send

"Sorry — Rosa locked herself out in her slippers, and her spare key was in my coat, inside her flat."

Download Second Story today: your excuses finally remember each other.
"""


def main() -> None:
    text = LISTING.strip()
    assert 1 <= len(text) <= 500, len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
