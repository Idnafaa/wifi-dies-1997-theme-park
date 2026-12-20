"""The outage plan, run like a tiny theme park with one ride.

When the connection dies the house does not panic; it rebrands.
Admission costs one snack, the headline attraction is a router
restart watched by a paying audience, and the evening news is
whatever the fridge magnets have been trying to say all along.
One sentence carries the whole itinerary.
"""

import os

CAP = 240

PLAN_PARTS = (
    "When the Wi-Fi dies, I declare the house a 1997 theme park",
    "charge my family one snack each to watch me restart the router",
    "and read the fridge magnets aloud like breaking news.",
)


def itinerary():
    sentence = ", ".join(PLAN_PARTS)
    # One sentence only, inside the 240-character gate, with no
    # links or names: the magnets provide all the headlines needed.
    assert sentence.count(".") == 1 and sentence.endswith(".")
    assert "http" not in sentence and "@" not in sentence
    assert 0 < len(sentence) <= CAP, len(sentence)
    return sentence


def write_entry():
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(itinerary() + "\n")


if __name__ == "__main__":
    write_entry()
