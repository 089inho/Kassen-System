# Kasse

Offline-Kassen-App (PWA) für einen Verkaufsstand mit vier Produkten: Hotdog, Falafel, Sahlab, Pommes.
Barzahlung mit antippbaren Scheinen und Münzen oder Zahlenfeld, Rückgeldanzeige, Verlauf und Tagesübersicht.
Alle Verkäufe, Preise und eigenen Bilder bleiben lokal auf dem Gerät (IndexedDB). Nach dem ersten Laden läuft die App ohne Internet.

- `index.html`, `sw.js`: werden mit `python3 src/build.py` aus `src/` erzeugt (Bilder eingebettet)
- Bildnachweise: in der App unter Einstellungen
