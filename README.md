# Pistenblick

Inoffizielle Übersichtsseite mit Webcams, Wetter und Skimaps der Skigebiete
**Laterns – Gapfohl**, **Damüls** und **Sonnenkopf – Klostertal**.
Responsiv für Desktop, Tablet und Handy.

## Inhalt
- Live-Player (feratel) für Laterns und Sonnenkopf
- 8 Webcam-Standbilder aus Damüls, alle 5 Minuten neu geladen, mit Vollbild-Ansicht
- Wetter je Bergstation (aktuell + 4 Tage, inkl. Neuschnee) über [Open-Meteo](https://open-meteo.com/)
- Interaktive Skimaps (Intermaps)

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
Die Walserland-Webcam ist nur über `http` erreichbar und wird auf `https`-Seiten
(z. B. GitHub Pages) vom Browser blockiert.
