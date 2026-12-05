"""Shared paths and helpers for the data-prep scripts."""

import json
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
SOURCES = HERE / "sources"  # committed: parsed table and match results
MANUAL = HERE / "manual"  # committed: detail images located by hand
CACHE = REPO / ".cache" / "data-prep"  # not committed: painting and Commons thumbnails

MASTER = CACHE / "master.jpg"
MASTER_URL = (
    "https://upload.wikimedia.org/wikipedia/commons/7/7e/"
    "Pieter_Brueghel_the_Elder_-_The_Dutch_Proverbs_-_Google_Art_Project.jpg"
)
USER_AGENT = "hotspot-explorer-data-prep/1.0 (one-off data preparation)"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf8"))


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n": LF on Windows too, as Prettier expects
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8", newline="\n")


def fetch(url: str, retries: int = 6) -> bytes:
    """GET with a polite User-Agent; waits on 429 (Wikimedia throttles originals hard) and network errors."""
    for _ in range(retries):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            return urllib.request.urlopen(request, timeout=60).read()
        except urllib.error.HTTPError as error:
            if error.code != 429:
                raise
            time.sleep(min(int(error.headers.get("Retry-After") or 10), 60))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(15)
    raise RuntimeError(f"giving up on {url}")


def ensure_master() -> Path:
    if not MASTER.exists():
        MASTER.parent.mkdir(parents=True, exist_ok=True)
        MASTER.write_bytes(fetch(MASTER_URL))
    return MASTER
