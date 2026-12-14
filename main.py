"""One line in the voice of a phone battery at 3%, written to entry.txt."""

import os

LINE = "At 3%, I survived your 6:40 alarm and 214 unread group-chat messages, but somehow the charger two feet from your bed was too far."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    assert LINE.strip()
    assert "\n" not in LINE and "\r" not in LINE
    LINE.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
