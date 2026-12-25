# Microlearning

Kurze Lerneinheiten, neueste zuerst. Die Seite liegt in `docs/` und wird über GitHub Pages ausgeliefert (Branch `main`, Ordner `/docs`).

## Aufbau
- `docs/einheiten.json`: Liste aller Einheiten, einzige Quelle für die Startseite
- `docs/einheiten/JJJJ-MM-TT-kurzname/`: die Einheit selbst und `vorschau.png`. Decks als PDF, Interaktives und Text als `index.html`
- `docs/assets/`: Schriften (SIL Open Font License), lokal eingebunden
- `quellen/JJJJ-MM-TT-kurzname/`: Folienquellen zu den PDFs, damit Änderungen im Verlauf lesbar sind
- `werkzeuge/`: Skripte

## Neue Einheit
1. Ordner unter `docs/einheiten/` anlegen, Vorschaubild dazu
2. Bei Decks: `python3 werkzeuge/deck_pdf.py quellen/<ordner> docs/einheiten/<ordner>/<name>.pdf`
3. Eintrag in `docs/einheiten.json` ergänzen, optional `bildlage` für den Bildausschnitt
4. `python3 werkzeuge/startseite.py`
5. Ein Commit je Einheit oder Korrektur, Push auf `main`

Persönliche Bewertungen und Lernpläne gehören nicht in dieses Repository.
