# Kasse

Offline-Kassen-App (PWA) für einen Verkaufsstand, optimiert fürs iPhone (dunkles Design mit Gold-Akzenten). Startsortiment: Hotdog, Falafel, Sahlab, Pommes, Lahmacun, Capri-Sonne, Fanta, Cola, Spezi. Beliebig viele Produkte lassen sich in den Einstellungen anlegen, ändern und entfernen; die Kacheln ordnen sich automatisch in 2 oder 3 Spalten an und die Übersicht scrollt, wenn es viele werden.
Barzahlung mit antippbaren Scheinen und Münzen oder Zahlenfeld, Rückgeldanzeige, Verlauf und Tagesübersicht.
Bestellungen lassen sich direkt nach dem Kassieren oder in der Tagesübersicht löschen oder stornieren.
Alle Verkäufe, Preise und eigenen Bilder bleiben lokal auf dem Gerät (IndexedDB). Nach dem ersten Laden läuft die App ohne Internet.

- `index.html`, `sw.js`: werden mit `python3 src/build.py` aus `src/` erzeugt (Bilder eingebettet)
- Produktbilder: vom Verkaufsstand bereitgestellt (`src/img`, freigestellte Bilder als WebP, Fotos als JPEG)
