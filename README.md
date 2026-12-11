# Pistenblick

Inoffizielle Übersichtsseite mit Webcams, Wetter und Skimaps der Skigebiete
**Laterns – Gapfohl**, **Damüls · Mellau · Faschina** und **Sonnenkopf – Klostertal**.
Responsiv für Desktop, Tablet und Handy.

## Inhalt
- Je zwei Live-Player (feratel) für Laterns und Sonnenkopf
- 16 Webcam-Standbilder aus Damüls, Mellau und Faschina, alle 5 Minuten neu geladen, mit Vollbild-Ansicht
- Wetter je Bergstation (aktuell + 4 Tage, inkl. Neuschnee) über [Open-Meteo](https://open-meteo.com/)
- Interaktive Skimaps (Intermaps)
- Eingefrorene Webcams (seit über 24 Std. kein neues Bild) werden automatisch ausgeblendet

## Eingefrorene Webcams
Die GitHub Action `.github/workflows/pages.yml` läuft alle 30 Minuten und bei jedem Push.
`scripts/check_cams.py` prüft dabei jede Webcam (Last-Modified-Header oder, falls keiner
geliefert wird, Vergleich des Bildinhalts mit dem letzten Lauf) und schreibt `status.json`.
Die Seite blendet Kameras aus, deren Bild älter als 24 Std. ist, und zeigt sie auf Wunsch
mit „Trotzdem anzeigen“ wieder an. Ohne `status.json` (z. B. lokal) wird alles angezeigt.

Einmalig nötig: **Settings → Pages → Source: „GitHub Actions“**.

## Benutzen
Einfach `index.html` im Browser öffnen, keine Abhängigkeiten, kein Build.
Lokal testen z. B. mit:

```
python -m http.server 8766
```

## Quellen anpassen
Alle Webcams, Koordinaten und Skimaps stehen im Array `AREAS` am Anfang des Skripts in `index.html`.

## Hinweis
Kein Angebot der Bergbahnen oder Tourismusverbände. Alle Bilder, Player und Karten
gehören ihren jeweiligen Betreibern und werden nur verlinkt bzw. eingebettet.
