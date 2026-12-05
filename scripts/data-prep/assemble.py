"""Step 3: build src/data/proverbs.json, the demo selection and the detail crops in public/proverbs.

Inputs: sources/de_rows.json (texts from Wikipedia), sources/matches.json (positions), labels.py and scenes.py
(own texts). Run with --images to (re)write the crops and the full painting in public/painting; without it only
the JSON files are written.
"""

import re
import sys
import unicodedata

from PIL import Image

from common import REPO, SOURCES, ensure_master, read_json, write_json
from labels import LABELS
from scenes import SCENES

# Row 33 has no image in the German table; the English table puts it into NP-5.
# Row 70 has no detail on Commons; its position comes from a screenshot in manual/.
DETAIL_OVERRIDE = {33: "NP-5.jpg", 70: "auge-der-schere.png"}
# The German table gives "." resp. the Dutch text of a different proverb.
DUTCH_OVERRIDE = {5: None, 60: None}
# Gänse, Pfeilerbeißer, Fladen, Feuer fressen, Ofen, Licht im Korb, blauer Mantel
DEMO_ROWS = [129, 1, 109, 113, 42, 52, 9]

CROP_W, CROP_H = 640, 480  # painting px, 4:3; a proverb covers ~350 px, so 640 is the most it gives without upscaling
WIDTHS = (320, 480, 640)
# Full painting for the explorer: up to 1280 CSS px layout width at 2x density
PAINTING_WIDTHS = (640, 960, 1280, 1920, 2560)
# Label orientation: "left" when the label would run past 98 % of the width. Estimate: ~7.7 px per character
# at 14 px font on a 1024 px wide painting, plus a gap between dot and label.
LABEL_PCT_PER_CHAR = 0.75
DOT_GAP_PCT = 2


def slug(text: str) -> str:
    text = text.lower()
    for umlaut, ascii_ in (("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss")):
        text = text.replace(umlaut, ascii_)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")


def tidy(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def as_title(text: str) -> str:
    text = tidy(text)
    return text[:-1] if text.endswith(".") else text


def as_sentence(text: str) -> str:
    text = tidy(text)
    return text if text.endswith((".", "?", "!")) else text + "."


def main() -> None:
    rows = read_json(SOURCES / "de_rows.json")
    matches = read_json(SOURCES / "matches.json")
    master = Image.open(ensure_master())
    width, height = master.size
    with_images = "--images" in sys.argv
    out_dir = REPO / "public" / "proverbs"
    out_dir.mkdir(parents=True, exist_ok=True)

    def pct(value: float, total: int) -> float:
        return round(value / total * 100, 2)

    proverbs, by_row = [], {}
    for row in rows:
        i = row["i"]
        match = matches[DETAIL_OVERRIDE.get(i) or row["np"][0]]
        cx, cy = match["x"] + match["w"] / 2, match["y"] + match["h"] / 2
        cw = max(CROP_W, match["w"], match["h"] * CROP_W / CROP_H)
        ch = cw * CROP_H / CROP_W
        x0 = min(max(cx - cw / 2, 0), width - cw)
        y0 = min(max(cy - ch / 2, 0), height - ch)
        label = LABELS[i]
        x = pct(cx, width)
        entry = dict(
            id=slug(label),
            label=label,
            title=as_title(row["de"]),
            original=DUTCH_OVERRIDE[i] if i in DUTCH_OVERRIDE else (as_title(row["nl"]) if row["nl"] else None),
            content=as_sentence(row["meaning"]),
            scene=SCENES[i],
            x=x,
            y=pct(cy, height),
            orientation="left" if x + DOT_GAP_PCT + len(label) * LABEL_PCT_PER_CHAR > 98 else "right",
            crop=dict(x=pct(x0, width), y=pct(y0, height), width=pct(cw, width), height=pct(ch, height)),
        )
        if entry["id"] in (p["id"] for p in proverbs):
            raise ValueError(f"duplicate id {entry['id']}")
        proverbs.append(entry)
        by_row[i] = entry
        if with_images:
            crop = master.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch)))
            for w in WIDTHS:
                resized = crop.resize((w, round(w * CROP_H / CROP_W)), Image.LANCZOS)
                resized.save(out_dir / f"{entry['id']}-{w}.webp", quality=78, method=6)

    if with_images:
        painting_dir = REPO / "public" / "painting"
        painting_dir.mkdir(parents=True, exist_ok=True)
        for w in PAINTING_WIDTHS:
            resized = master.resize((w, round(w * height / width)), Image.LANCZOS)
            resized.save(painting_dir / f"painting-{w}.webp", quality=78, method=6)

    write_json(REPO / "src" / "data" / "proverbs.json", proverbs)
    write_json(REPO / "src" / "data" / "proverbs.demo.json", [by_row[i] for i in DEMO_ROWS])
    print(f"{len(proverbs)} proverbs, {sum(p['orientation'] == 'left' for p in proverbs)} with label on the left")


if __name__ == "__main__":
    main()
