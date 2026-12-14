"""A tired battery keeps its own ledger of small betrayals.

It endured the dawn alarm and a flood of group-chat noise,
yet the final insult was simple distance: help was near,
visible, and still somehow out of reach.
"""

import os

LINE = "At 3%, I survived your 6:40 alarm and 214 unread group-chat messages, but somehow the charger two feet from your bed was too far."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert len(LINE.split()) <= 25
    # Two feet is close enough to hurt, which is exactly the joke.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
