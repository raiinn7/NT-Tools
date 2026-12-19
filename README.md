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
