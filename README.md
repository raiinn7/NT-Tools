# NT-Tools

Lern- und Übungstools für Natur und Technik, gegliedert nach Lehrmittel und Kapitel.

```
index.html            Startseite: NaTech 7, 8, 9
natech-7/             NaTech 7 (1. Oberstufe)
  kapitel-1/          Naturwissenschaften erkunden – NT Lerntrainer
  kapitel-2/          Den Körper analysieren – NT Lerntrainer
  kapitel-3/ … 5/
natech-8/             NaTech 8 (2. Oberstufe)
natech-9/             NaTech 9 (3. Oberstufe)
```

Die Lernspiele (Quiz Live, Memory) sind im eigenen Repository «Lernspiele».

## Lehrerversion (`/lehrperson/`, mit Passwort)
Unter `/lehrperson/` liegt eine Kopie der Startseite und der Lerntrainer. Dort sind alle Stufen sofort freigeschaltet, und der Fortschritt wird getrennt gespeichert (`lp_…`).
Die Lerntrainer erkennen das am Pfad `/lehrperson/`. Bei Änderungen an einem Lerntrainer die Datei auch nach `lehrperson/…` kopieren (gleicher Pfad).
Geschützt wird `/lehrperson/` von `middleware.js` (Vercel Routing Middleware). Das Passwort steht nicht im Code, sondern in der Vercel-Umgebungsvariable `LEHRER_PASSWORD` (gleicher Name wie bei den Lernspielen).

## Aufgaben: pro Runde 10 aus einem grösseren Vorrat
Jede Stufe 1–3 hat in `CATS` einen Aufgabenvorrat (`pool`) mit mindestens 20 Aufgaben. Pro Runde werden 10 gezogen, zuerst solche, die auf diesem Gerät noch nicht vorkamen (`zieheAufgaben`).
Aufbau: `pool: () => [[Anzahl, [[Kennwort, () => Aufgabe], …]], …]`. Die Anzahlen ergeben zusammen 10. Aufgaben mit gleichem Kennwort kommen in einer Runde nur einmal vor.

## Bilder (`bilder/`)
Die Bilder sind selbst gezeichnet und liegen als SVG in `bilder/kapitel-N/`. Nach einer Änderung im Hauptordner ausführen:
```
node bilder/einbauen.mjs
```
Das Skript baut die Bilder in die Lerntrainer ein und kopiert diese auch nach `lehrperson/`. Die Gefahrensymbole (GHS) in Kapitel 6 sind die amtlichen Zeichen.
