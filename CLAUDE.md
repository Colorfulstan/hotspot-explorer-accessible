# Projektregeln

- **KI-Transparenz:** Das Projekt ist eine Demo, an der ich Gelerntes zeige. Trägt Claude etwas bei (Code, Daten, Texte, Recherche, Konzepte), ergänzt es im selben Arbeitsschritt die Tabelle im Abschnitt „KI-Transparenz“ der `README.md`: was Claude beigetragen hat und was mein Anteil war (Entscheidung, Prüfung, eigene Arbeit).
- **Todos:** Offene Punkte und Prüfaufgaben kommen in `docs-internal/TODO.md` (nicht im Repository), jeweils mit was, warum und wie prüfen. Erledigtes abhaken.
- **Fragenliste zum Wiederholen:** Am Ende eines Themenblocks ergänzt Claude mit dem Skill `fragenliste` die Datei `vite-projekt-hotspot-explorer-accessible.md`, nicht erst auf Nachfrage.
- **Daten:** `src/data/` und `public/proverbs/` werden von `scripts/data-prep/` erzeugt. Änderungen an Texten oder Ausschnitten dort vornehmen und neu erzeugen, nicht die JSON-Dateien von Hand ändern.
