"""Step 2: find each detail image in the painting (multi-scale normalized cross-correlation via FFT).

Writes sources/matches.json: position and size of every detail in painting pixels, plus the match score.
Already matched files are skipped, so delete an entry to match it again.
"""

import numpy as np
from PIL import Image

from common import CACHE, MANUAL, SOURCES, ensure_master, read_json, write_json

WORK_WIDTH = 1200  # painting is matched at this width; plenty for unique positions, fast enough
SCALES = np.geomspace(0.3, 12, 60)  # detail px -> painting px; thumbnails come from originals of very different sizes


def gray(image: Image.Image) -> np.ndarray:
    return np.asarray(image.convert("L"), dtype=np.float64)


def ncc(image: np.ndarray, template: np.ndarray) -> np.ndarray:
    th, tw = template.shape
    template = template - template.mean()
    t_norm = np.sqrt((template**2).sum())
    h, w = image.shape
    shape = (h + th, w + tw)
    spectrum = np.fft.rfft2(image, shape) * np.conj(np.fft.rfft2(template, shape))
    numerator = np.fft.irfft2(spectrum, shape)[: h - th + 1, : w - tw + 1]
    s1 = np.pad(image.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    s2 = np.pad((image**2).cumsum(0).cumsum(1), ((1, 0), (1, 0)))

    def box(s):
        return s[th:, tw:] - s[:-th, tw:] - s[th:, :-tw] + s[:-th, :-tw]

    variance = box(s2) - box(s1) ** 2 / (th * tw)
    return numerator / (np.sqrt(np.maximum(variance, 1e-6)) * t_norm)


def locate(painting: np.ndarray, factor: float, detail: Image.Image) -> dict:
    best = (-1.0, 0, 0, 0, 0)
    for scale in SCALES:
        w, h = round(detail.width * scale * factor), round(detail.height * scale * factor)
        if w < 12 or h < 12 or w > painting.shape[1] // 2 or h > painting.shape[0] // 2:
            continue
        result = ncc(painting, gray(detail.resize((w, h), Image.LANCZOS)))
        y, x = np.unravel_index(result.argmax(), result.shape)
        if result[y, x] > best[0]:
            best = (float(result[y, x]), x / factor, y / factor, w / factor, h / factor)
    score, x, y, w, h = best
    return dict(score=round(score, 3), x=round(x), y=round(y), w=round(w), h=round(h))


def main() -> None:
    master = Image.open(ensure_master())
    factor = WORK_WIDTH / master.width
    painting = gray(master.resize((WORK_WIDTH, round(master.height * factor)), Image.LANCZOS))
    path = SOURCES / "matches.json"
    matches = read_json(path) if path.exists() else {}
    details = sorted((CACHE / "details").glob("NP-*.jp*g")) + sorted(MANUAL.glob("*.png"))
    for file in details:
        if file.name in matches:
            continue
        matches[file.name] = locate(painting, factor, Image.open(file).convert("RGB"))
        print(file.name, matches[file.name], flush=True)
        write_json(path, dict(sorted(matches.items())))


if __name__ == "__main__":
    main()
