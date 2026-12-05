# Vue 3 + TypeScript + Vite

This template should help get you started developing with Vue 3 and TypeScript in Vite. The template uses Vue 3 `<script setup>` SFCs, check out the [script setup docs](https://v3.vuejs.org/api/sfc-script-setup.html#sfc-script-setup) to learn more.

Learn more about the recommended Project Setup and IDE Support in the [Vue Docs TypeScript Guide](https://vuejs.org/guide/typescript/overview.html#project-setup).

## KI-Transparenz

Dieses Projekt ist eine Übung, an der ich Gelerntes zeige. Teile davon hat Claude (Anthropic) über Claude Code erzeugt. Hier steht, was von Claude stammt. Entscheidungen, Prüfung und Abnahme liegen bei mir.

| Bereich           | Beitrag von Claude                                                                                                                     | Mein Anteil                                                                 |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| Thema             | Ideen für Motive bewertet, Bruegels _Niederländische Sprichwörter_ vorgeschlagen                                                       | Thema gewählt                                                               |
| Quellen           | Gemälde auf Wikimedia Commons und Sprichwort-Tabelle in der Wikipedia recherchiert, Lizenzen geprüft                                   | Entscheidung, Wikipedia-Texte unter CC BY-SA zu übernehmen                  |
| Datenaufbereitung | Skripte in `scripts/data-prep/` geschrieben: Tabelle parsen, Ausschnitte per Bildabgleich im Gemälde finden, Daten und Bilder erzeugen | Schema und Stichprobe abgenommen, ein fehlendes Sprichwort im Bild gefunden |
| Daten             | Positionen, Bildausschnitte, `orientation`, Labels und Szenenbeschreibungen in `src/data/proverbs.json` erzeugt bzw. geschrieben       | Demo-Auswahl abgestimmt; unsichere Szenentexte sind zur Prüfung vermerkt    |
| Lizenz            | `src/data/LICENSE.md` geschrieben                                                                                                      | Lizenzmodell entschieden                                                    |
| Projektregeln     | `CLAUDE.md` mit den Regeln für die Zusammenarbeit angelegt                                                                             | Regeln vorgegeben                                                           |
