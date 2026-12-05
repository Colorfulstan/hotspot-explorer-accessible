"""Step 1: parse the proverb table of the German Wikipedia article and download the Commons detail images.

Writes sources/de_rows.json. Downloads the painting and the NP-*.jpg thumbnails into .cache/data-prep.
The article revision is pinned so that re-running gives the same rows.
"""

import json
import re
import time
import urllib.parse

from common import CACHE, SOURCES, ensure_master, fetch, write_json

ARTICLE = "Die_niederländischen_Sprichwörter"
REVISION = 272644725  # 2026-12-01
THUMB_WIDTH = 330  # Commons serves thumbnails far less throttled than originals; enough for matching


def clean(text: str) -> str:
    text = re.sub(r"<sup[^>]*>.*?</sup>", "", text)
    text = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", text, flags=re.S)
    text = re.sub(r"<br\s*/?>", " ", text)
    text = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", text)
    return re.sub(r"''+", "", text).strip()


def parse_rows(wikitext: str) -> list[dict]:
    table = wikitext[wikitext.index("=== Die dargestellten") : wikitext.index("== Sonstiges")]
    rows = []
    for raw in table.split("\n|-")[1:]:
        cells = raw.strip().lstrip("|").split("||")
        if len(cells) < 3:
            continue
        dutch = re.search(r'title="([^"]*)">\(nl\)', cells[1])
        rows.append(
            dict(
                i=len(rows),
                de=clean(cells[1]),
                meaning=clean(cells[2]),
                nl=dutch.group(1).strip() if dutch else None,
                np=re.findall(r"(NP-[\w-]+\.jpe?g)", raw, re.I),
            )
        )
    return rows


def download_details(names: set[str]) -> None:
    query = dict(action="query", format="json", prop="imageinfo", iiprop="url|size")
    for chunk in [sorted(names)[i : i + 50] for i in range(0, len(names), 50)]:
        titles = "|".join("File:" + n for n in chunk)
        api = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({**query, "titles": titles})
        for page in json.loads(fetch(api))["query"]["pages"].values():
            name, info = page["title"][5:], page["imageinfo"][0]
            target = CACHE / "details" / name
            if target.exists():
                continue
            url = info["url"].split("?")[0]
            if info["width"] > THUMB_WIDTH:
                base, path = url.split("/commons/")
                url = f"{base}/commons/thumb/{path}/{THUMB_WIDTH}px-{name}"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(fetch(url))
            time.sleep(1)


def main() -> None:
    url = f"https://de.wikipedia.org/w/index.php?title={urllib.parse.quote(ARTICLE)}&oldid={REVISION}&action=raw"
    rows = parse_rows(fetch(url).decode("utf8"))
    write_json(SOURCES / "de_rows.json", rows)
    download_details({n for r in rows for n in r["np"]})
    ensure_master()
    print(f"{len(rows)} rows, details in {CACHE / 'details'}")


if __name__ == "__main__":
    main()
