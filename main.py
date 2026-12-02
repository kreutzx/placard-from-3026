"""Entry for Placard from 3026.

A deadpan museum wall card for the Wi-Fi router: household
shrine, three lights, and the unplug-count-to-ten ritual.
"""

import os

ENTRY_TEXT = "Object 44.7 — 'Wi-Fi Router.' Household shrine: when its three lights stopped blinking, the family gathered, unplugged it, counted slowly to ten, and prayed."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
