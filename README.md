# Kasse

Offline-Kassen-App (PWA) für einen Verkaufsstand, optimiert fürs iPhone (dunkles Design mit Gold-Akzenten). Startsortiment: Hotdog, Falafel, Sahlab, Pommes, Capri-Sonne, Fanta, Cola, Spezi. Produkte sind in den Einstellungen änderbar.
Barzahlung mit antippbaren Scheinen und Münzen oder Zahlenfeld, Rückgeldanzeige, Verlauf und Tagesübersicht.
Bestellungen lassen sich direkt nach dem Kassieren oder in der Tagesübersicht löschen oder stornieren.
Alle Verkäufe, Preise und eigenen Bilder bleiben lokal auf dem Gerät (IndexedDB). Nach dem ersten Laden läuft die App ohne Internet.

- `index.html`, `sw.js`: werden mit `python3 src/build.py` aus `src/` erzeugt (Bilder eingebettet)
- Bildnachweise: in der App unter Einstellungen
