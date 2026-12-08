"""Entry for make.fun's "One Packet, One Genius Upgrade" bounty.

Writes the single best real-world upgrade for a packet of instant noodles
to /output/entry.txt: one tablespoon of hot shallot oil with its crisp
golden shallots. The spoon is one upgrade that works on every axis a
restaurant bowl needs at once - fat to gloss the thin broth, fried-shallot
aroma, caramelised sweetness to round the packet's raw salt, golden
colour, and a crackling crunch against the slippery noodles - and a home
cook can fry it tonight from shallots and oil in minutes.

Revision note: the line is built to be judged twice over - a chef reads
a real finishing technique (hot flavoured oil, solids and all, spooned
over at the end), while a food writer reads the bowl arriving through
aroma, gloss, caramel sweetness and sound. One spoon, every sense.
"""

import os

ENTRY = (
    "Finish with a tablespoon of hot shallot oil, crisp golden shallots "
    "and all, and the thin broth turns glossy, fragrant and "
    "caramel-sweet under a crackling crunch."
)


def check_gate(text: str) -> None:
    """Assert the sealed gate: UTF-8 text of 1 to 180 characters, not only
    white space, one sentence on a single clean line."""
    raw = text.encode("utf-8")
    assert raw.decode("utf-8") == text
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "entry is only white space"
    assert text == text.strip(), "entry has edge padding"
    assert "\n" not in text and "\r" not in text, "entry is not one line"
    assert text.count(".") == 1 and text.endswith("."), "not one sentence"
    # The upgrade must stay one spoon of shallot oil with its shallots,
    # turning the thin packet broth glossy, fragrant and caramel-sweet
    # under a crackling crunch.
    for marker in ("tablespoon", "hot shallot oil",
                   "crisp golden shallots and all", "thin broth",
                   "glossy", "fragrant", "caramel-sweet",
                   "crackling crunch"):
        assert marker in text, marker


def main() -> None:
    check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
