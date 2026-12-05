# Datenaufbereitung

Erzeugt `src/data/proverbs.json`, `src/data/proverbs.demo.json` die Ausschnitte in `public/proverbs/` und das ganze Gemälde in `public/painting/`. Die Ergebnisse liegen im Repository. Die Skripte braucht man nur, um sie neu zu erzeugen.

```powershell
pip install -r scripts/data-prep/requirements.txt
python scripts/data-prep/fetch_sources.py   # 1. Wikipedia-Tabelle parsen, Gemälde und Commons-Ausschnitte laden
python scripts/data-prep/match.py           # 2. Ausschnitte im Gemälde finden
python scripts/data-prep/assemble.py --images  # 3. JSON und Bilder schreiben
```

Für geänderte Texte oder Bildgrößen reicht Schritt 3. Er lädt nur das Gemälde (19 MB) nach `.cache/data-prep/`, falls es fehlt. Schritt 1 lädt zusätzlich gut 100 Vorschaubilder von Commons. Commons drosselt automatische Abrufe, deshalb dauert das einige Minuten.

## Dateien

| Datei | Inhalt |
| --- | --- |
| `sources/de_rows.json` | Tabelle aus dem Wikipedia-Artikel, Revision fest in `fetch_sources.py` |
| `sources/matches.json` | Position jedes Ausschnitts im Gemälde (Pixel) und Trefferwert |
| `manual/` | Ausschnitte ohne Vorlage auf Commons, von Hand aus dem Gemälde geschnitten |
| `labels.py` | kurze Labels am Punkt (eigene Texte) |
| `scenes.py` | Beschreibung der Szene, zugleich Alternativtext (eigene Texte) |

## Vorgehen

Zu fast jedem Sprichwort gibt es auf Wikimedia Commons einen Detailausschnitt (`NP-*.jpg`). `match.py` sucht ihn per normierter Kreuzkorrelation in mehreren Größen im Gemälde. Der Mittelpunkt des Treffers wird zum Hotspot. Der Bildausschnitt für die Detail-Ansicht ist 640 × 480 px um diesen Punkt, mindestens so groß wie der Treffer. Mehr Auflösung gibt das Gemälde (5649 × 4000 px) für eine einzelne Szene nicht her.

Das ganze Gemälde für den Explorer entsteht in den Breiten 640, 960, 1280, 1920 und 2560 px (`PAINTING_WIDTHS`). 2560 deckt eine Layoutbreite von 1280 CSS px bei doppelter Pixeldichte ab. Das Seitenverhältnis ist 5649 : 4000.
