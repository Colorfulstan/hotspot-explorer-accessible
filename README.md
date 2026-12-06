# Demo eines Hotspot-Explorer mit Fokus auf Accessibility (WCAG AA)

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
| Lizenz | `src/data/LICENSE.md` geschrieben | Lizenzmodell entschieden |
| Projektregeln | `CLAUDE.md` mit den Regeln für die Zusammenarbeit angelegt | Regeln vorgegeben |
