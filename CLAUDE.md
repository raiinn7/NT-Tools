# Regeln für die Lernwebsites

Diese Datei gilt für alle vier Repos: Lernportal, Lernspiele (Lernarena), NT-Tools und Mathematik-Tools.
Die Websites laufen auf Vercel und werden von einer Schweizer Oberstufenklasse benutzt (Schülerlaptops mit Microsoft Edge, teils Smartphones).

## Zusammenarbeit

- Antworte auf Deutsch, einfach und ohne unnötige Fachbegriffe. Technische Schritte (Zweige, Pull Requests, Vercel) kurz erklären.
- Dateien ohne Rückfrage lesen und bearbeiten, direkt loslegen.
- Texte in Schweizer Schreibweise (ss statt ß).
- Klassenstufen heissen «1./2./3. Oberstufe», nicht «7./8./9. Klasse».
- Farben: Mathe blau, NT grün, Lernarena rot-orange.
- Bilder zum Beschriften: Markierpunkte ganz am äusseren Ende der Beschriftungslinie, nicht auf dem Objekt.
- Nie Passwörter oder Schlüssel in den Code schreiben. Sie stehen in den Vercel-Umgebungsvariablen.

## Aufwand selbst einschätzen

Die Lehrperson lässt die Sitzung normalerweise auf Aufwand «Hoch» (high) laufen und möchte nicht jedes Mal umstellen. Schätze jede Aufgabe selbst ein:

- **Klein** (Farben, Beschriftungen der Oberfläche, ein einzelner Knopf; nie Fragensätze): direkt und ohne Umwege erledigen, keinen Agenten starten.
- **Normal** (neue Spielvariante, neuer Trainer, klar beschriebener Fehler): selbst in der Sitzung programmieren.
- **Fragensätze** (neue oder geänderte Fragen, Antworten, Erklärungen): immer wie eine schwierige Aufgabe behandeln, siehe «Fragensätze». Auch bei einer einzelnen Frage.
- **Schwierig** (Live-Verbindung, Lobby, Login, Speichern, Fehler mit unklarer Ursache, etwas ist schon einmal misslungen): einen Agenten mit Aufwand «xhigh» die Ursache oder den Plan erarbeiten lassen, danach umsetzen.
- Der Prüf-Agent läuft mit Aufwand «medium», bei schwierigen Aufgaben mit «high».

Diese Datei ist der ausdrückliche Auftrag, den Aufwand für Agenten so zu setzen. Wenn «Sehr hoch» für die ganze Sitzung sinnvoller wäre, zu Beginn in einem Satz sagen. Im Schlussbericht in einem Satz erwähnen, welche Einschätzung gewählt wurde.

## Fragensätze: höchste Qualität

Die Fragen bestimmen direkt, was die SuS lernen. Fachliche Richtigkeit geht vor Tempo und Menge. Lieber weniger, dafür gute Fragen.

**Beim Erstellen**

- Vom Lehrmittel, Dossier oder den Lernzielen ausgehen, die die Lehrperson liefert. Fehlt die Grundlage, danach fragen. Nichts erfinden.
- Fachbegriffe genau so verwenden wie im Lehrmittel.
- Alle Lernziele abdecken und nicht nur Begriffe abfragen, sondern auch Verstehen und Anwenden.
- Sprache für die Oberstufe (Realschule): kurze Sätze, eine Sache pro Frage, keine doppelten Verneinungen.
- Falsche Antworten sollen typische Denkfehler aufgreifen, aber eindeutig falsch sein. Die richtige Antwort darf nicht durch Länge, Wortlaut oder Grammatik auffallen.

**Danach prüft ein separater Agent mit Aufwand «xhigh» den Inhalt**, zusätzlich zum Test im Browser. Er bekommt die Fragen und die Unterlagen, aber nicht die Überlegungen des Erstellers. Er kontrolliert jede Frage einzeln, keine Stichproben:

1. Er löst die Frage zuerst selbst, ohne die hinterlegte Lösung anzusehen, und vergleicht erst dann.
2. Ist die Lösung fachlich richtig und stimmt sie mit den Unterlagen überein?
3. Ist genau das richtig, was als richtig hinterlegt ist? Könnte eine falsche Antwort auch stimmen, auch wenn das Spiel sie aus anderen Karten zieht?
4. Ist die Frage verständlich, stufengerecht und ohne Schreibfehler?
5. Passen Bild, Markierung und Erklärung zur Frage?
6. Gibt es Doppelte oder Lernziele ohne Frage?

Im Schlussbericht alle fachlich unsicheren Fragen einzeln auflisten, damit die Lehrperson entscheidet. Nie eine unsichere Frage stillschweigend übernehmen.

## Qualitätskontrolle: nach jeder Programmierung, ohne Aufforderung

1. Selbst testen und gefundene Fehler beheben.
2. Danach einen separaten Agenten als Qualitätskontrolle starten. Er bekommt nur die Beschreibung, was funktionieren soll, und wie man die Seite lokal startet. Er erfährt nicht, was der Programmierer schon geprüft hat oder wo er Fehler vermutet.
3. Der Prüf-Agent spielt im echten Browser alles bis zum Endbildschirm durch, ändert keinen Code und meldet nur Fehler, die er zweimal auslösen konnte. Unsicheres meldet er separat als Verdacht.
4. Gemeldete Fehler selbst nachstellen, beheben und vom Prüf-Agenten nochmals kontrollieren lassen. Höchstens drei Runden, danach offene Punkte melden.
5. Kurzer Bericht: was getestet wurde, was behoben wurde, was offen ist und was nicht geprüft werden konnte.

### Übersichtlichkeit und Bedienung

Ziel: clean, übersichtlich und ohne Erklärung bedienbar, für SuS und Lehrperson. Der Prüf-Agent beurteilt jede betroffene Ansicht auf Screenshots und meldet auch:

- **Unnötige Texte:** Erklärungen, die niemand braucht, Wiederholungen, technische Hinweise. Jeder Text muss beim Bedienen helfen, sonst weg oder kürzer.
- **Unnötige Felder und Knöpfe:** alles, was selten gebraucht wird, doppelt vorkommt oder sich mit einer guten Voreinstellung erledigt.
- **Schlechte Darstellung:** überladene Ansichten, unklare Reihenfolge, zu kleine Schrift (vor allem am Beamer), ungleiche Abstände, uneinheitliche Knöpfe, unnötiges Scrollen, Wichtiges unter dem Bildrand.
- **Umständliche Wege:** Wie viele Klicks braucht es bis zum Spielstart? Ist sofort klar, was als Nächstes zu tun ist?

Jeder Vorschlag nennt Ansicht, Problem und konkrete Lösung (bei Texten: alter Text und neuer Text oder «streichen»), sortiert nach Nutzen. Höchstens zehn pro Durchgang, keine reinen Geschmacksfragen. Hinweise zu Datenschutz, Sicherheit, Datenverlust und Fehlern nie als unnötig einstufen.

In der eigenen neuen Arbeit setzt Claude solche Verbesserungen direkt um. Vorschläge zu bestehenden Ansichten kommen in den Schlussbericht, und die Lehrperson entscheidet.

### Umfang

- Nur Farbe oder Beschriftung der Oberfläche geändert: kein Prüf-Agent, kurz selbst anschauen.
- Kleine Änderung an einer Funktion: Prüf-Agent testet diese Funktion und was direkt davon abhängt.
- Neues Spiel, neuer Trainer oder Änderung an gemeinsamem Code (Verbindung, Login, Fragensätze, Speichern): alles durchspielen.

### Immer mitprüfen

- Grössen 1366x768 (Schülerlaptop) und 390x844 (Handy), bei Beamer-Ansichten auch 1920x1080
- richtige und falsche Antworten, Punkte und Endstand
- Seite neu laden, Zurück-Taste, Doppelklick, leere und sehr lange Eingaben, Umlaute
- Live-Spiele mit einer Lehrperson und mehreren SuS in getrennten Browserfenstern, inklusive verspätetem Beitritt und Verlassen
- Fehlermeldungen in der Browserkonsole und fehlende Bilder

Nur lokal testen, nie gegen die Live-Seite. Das Schulnetz lässt sich nicht nachstellen: Bei Änderungen an der Verbindung immer an einen kurzen Test auf einem Schülerlaptop erinnern.
