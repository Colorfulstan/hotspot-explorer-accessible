# Demo eines Hotspot-Explorer mit Fokus auf Accessibility (WCAG AA)

Ein Gemälde mit anklickbaren Punkten: Pieter Bruegels _Die niederländischen Sprichwörter_ (1559). Jeder Punkt öffnet das Sprichwort mit Bildausschnitt, niederländischem Original und Bedeutung. Die Komponente ist mit Maus, Touch, Tastatur und Screenreader bedienbar.

**Demo:** [colorfulstan.github.io/hotspot-explorer-accessible](https://colorfulstan.github.io/hotspot-explorer-accessible/)

## Ziel

Ziel dieser Demo ist es, Barrierefreiheit praktisch zu üben und fehlendes Wissen zu füllen. Gebaut ohne UI-Bibliothek, damit die Barrierefreiheit selbst umgesetzt ist und nicht aus einer Bibliothek kommt.

## So funktioniert es

- **Ab 640 px Breite** liegen die Punkte als Buttons über dem Gemälde. Ein Punkt öffnet ein natives `<dialog>` per `command="show-modal"`, ohne eigenes JavaScript. Escape oder „Schließen“ schließen den Dialog, der Fokus geht zurück zum Punkt.
- **Unter 640 px** ersetzt eine Liste das Gemälde. Jedes Sprichwort ist ein `<details>`-Element: Der Titel ist sichtbar, Bild und Text klappen bei Bedarf auf. Die Punkte sind dort für alle ausgeblendet, nicht nur visuell.

**Warum Dialog auf dem Gemälde, Disclosure in der Liste:** Ein Punkt auf dem Gemälde öffnet einen Dialog, der Bildausschnitt und Text groß zeigt. Ein Popover direkt am Punkt wäre kleiner und schlechter lesbar. In der Liste unter 640 px gibt es kein Gemälde, dort klappt der Inhalt als Disclosure mit `<details>` direkt unter dem Titel auf.

## Barrierefreiheit

Ziel ist WCAG 2.2, Stufe AA.

| Thema | Umsetzung |
| --- | --- |
| Name und Rolle (4.1.2) | Punkte heißen wie das Sprichwort, der Dialog trägt den Titel als Namen |
| Fokus (2.4.3, 2.4.7) | Fokus startet im Dialog auf „Schließen“ und kehrt nach dem Schließen zum Punkt zurück; keine unsichtbaren Fokuspunkte |
| Kontrast von Bedienelementen (1.4.11) | Zweifarbiger Ring (weiß und schwarz), dadurch an allen Punkten der Demo mindestens 4,59:1 gegen das Gemälde |
| Zielgröße (2.5.8) | Punkte 24 × 24 px |
| Sprache (3.1.1, 3.1.2) | Seite `lang="de"`, niederländische Originale `lang="nl"` |
| Reflow (1.4.10) | Ohne horizontales Scrollen bei 320 px und bei 400 % Zoom |
| Kontrastmodus (`forced-colors`) | Fokus bleibt im Kontrastmodus von Windows erkennbar |

### So geprüft

- **Automatisch:** axe-core in Storybook auf WCAG 2.0 bis 2.2, A und AA. Mit `@storybook/addon-vitest` läuft jede Story als Test in Chromium und schlägt bei einem axe-Verstoß fehl.
- **Story-Tests** für das, was axe nicht findet: Name des Dialogs, Fokus nach dem Schließen, `lang="nl"`, ausgeblendete Punkte und sichtbarer Fokus auf kleinen Screens.
- **Von Hand:** Tastatur, NVDA mit Chrome, Breiten an jedem Breakpoint, 400 % Zoom, Kontraste und `forced-colors` in Chrome.

### Noch offen

- Fokus-Rückgabe und Fokusstil in Firefox und Safari (bisher nur Chromium)
- Abstände von Text (1.4.12)

## Technik

Vue 3 mit `<script setup>`, TypeScript, Vite, Tailwind CSS 4, Storybook 11, Vitest. Paketmanager ist pnpm.

```powershell
pnpm install
pnpm dev               # Entwicklungsserver
pnpm test --run        # Unit- und Story-Tests
pnpm storybook         # Storybook auf Port 6006
pnpm build             # Typprüfung und Build
```

Vor jedem Commit laufen ESLint, Prettier und die betroffenen Tests (Husky und lint-staged). Jeder Push auf `main` testet, baut und veröffentlicht die Demo auf GitHub Pages; schlägt ein Test fehl, wird nichts veröffentlicht.

## Daten

Die Sprichwörter in `src/data/` und die Bilder in `public/` erzeugen Python-Skripte in [`scripts/data-prep/`](scripts/data-prep/README.md). Sie lesen die Tabelle aus dem Wikipedia-Artikel und finden die Szenen per Bildabgleich im Gemälde. Die Demo zeigt eine Auswahl von 7 der 133 Sprichwörter.

## Lizenz

Der Code steht unter der [MIT-Lizenz](LICENSE). Für die Inhalte gilt eine eigene Lizenz: Die Texte aus der Wikipedia stehen unter CC BY-SA 4.0, das Gemälde ist gemeinfrei. Details unter [src/data/LICENSE.md](src/data/LICENSE.md).

## KI-Transparenz

Dieses Projekt ist eine Übung, an der ich Gelerntes zeige. Teile davon hat Claude (Anthropic) über Claude Code erzeugt. Hier steht, was von Claude stammt. Entscheidungen, Prüfung und Abnahme liegen bei mir.

| Bereich | Beitrag von Claude | Mein Anteil |
| --- | --- | --- |
| Thema | Ideen für Motive bewertet, Bruegels _Niederländische Sprichwörter_ vorgeschlagen | Thema gewählt |
| Quellen | Gemälde auf Wikimedia Commons und Sprichwort-Tabelle in der Wikipedia recherchiert, Lizenzen geprüft | Entscheidung, Wikipedia-Texte unter CC BY-SA zu übernehmen |
| Datenaufbereitung | Skripte in `scripts/data-prep/` geschrieben: Tabelle parsen, Ausschnitte per Bildabgleich im Gemälde finden, Daten und Bilder erzeugen | Schema und Stichprobe abgenommen, ein fehlendes Sprichwort im Bild gefunden |
| Daten | Positionen, Bildausschnitte, `orientation`, Labels und Szenenbeschreibungen in `src/data/proverbs.json` erzeugt bzw. geschrieben | Demo-Auswahl abgestimmt; unsichere Szenentexte sind zur Prüfung vermerkt |
| Typen | `IProverb` und `ICrop` in `src/composables/useProverbs.ts` aus den Daten abgeleitet, Doku-Kommentare zu allen Feldern | Auftrag erteilt, Ergebnis abgenommen |
| Storybook | Storybook 11 mit `@storybook/addon-a11y` eingerichtet, Viewports für die Breakpoints und 400 % Zoom, axe auf WCAG 2.2 AA eingestellt, Stories für `HotspotExplorer` | Stories und Viewports vorgegeben, Einrichtung abgenommen |
| Barrierefreiheit und Tests | Seite gegen WCAG 2.2 AA geprüft (axe und manuell), Befunde erklärt; `@storybook/addon-vitest` eingerichtet, Tests für Dialog, Fokus und kleine Screens geschrieben und geprüft, ob sie die zurückgeholten Fehler finden | Befunde selbst behoben, Tests in Auftrag gegeben |
| Deployment | Workflow für GitHub Pages geschrieben (Tests vor dem Build, Rechte nur im Deploy-Job, Actions auf Commit-SHAs festgelegt), Pages eingeschaltet | Vereinfachung beauftragt, Umsetzung freigegeben |
| README | Entwurf aus Code, TODO-Liste und Prüfergebnissen geschrieben | Auftrag erteilt, Inhalt geprüft |
| Lizenz | `src/data/LICENSE.md` geschrieben, MIT-Lizenz für den Code angelegt | Lizenzmodell entschieden |
| Projektregeln | `CLAUDE.md` mit den Regeln für die Zusammenarbeit angelegt | Regeln vorgegeben |
