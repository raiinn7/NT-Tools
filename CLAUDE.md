# Regeln für die Lernwebsites

Diese Datei gilt für alle vier Repos: Lernportal, Lernarena, NT-Tools und Mathematik-Tools.
Die Websites laufen auf Vercel und werden von einer Schweizer Oberstufenklasse benutzt (Schülerlaptops mit Microsoft Edge, teils Smartphones).

## Zusammenarbeit

- Antworte auf Deutsch, einfach und ohne unnötige Fachbegriffe. Technische Schritte (Zweige, Pull Requests, Vercel) kurz erklären.
- Dateien ohne Rückfrage lesen und bearbeiten, direkt loslegen.
- Texte in Schweizer Schreibweise (ss statt ß).
- Klassenstufen heissen «1./2./3. Oberstufe», nicht «7./8./9. Klasse».
- Farben: Mathe blau, NT grün, Lernarena rot-orange.
- NT-Kapitel: Auf der Übersichtsseite steht unter jedem Kapiteltitel das Fachgebiet: Technik, Biologie, Physik oder Chemie («Allgemein» nur bei Kapitel 1 der 1. Oberstufe). Gilt für jedes neue Kapitel in allen Stufen. Ist das Fachgebiet unklar: nachfragen, nicht raten.
- Bilder zum Beschriften: Markierpunkte ganz am äusseren Ende der Beschriftungslinie, nicht auf dem Objekt.
- Bilder überarbeiten, die schon Beschriftungen haben: immer genau die gleichen Texte wie im ursprünglichen Bild verwenden, und jede Beschriftungslinie zeigt auf die identische Stelle. Nichts umbenennen, weglassen oder dazuschreiben, auch keine Sätze unter dem Bild. Wirkt eine Beschriftung fachlich falsch: nicht still ändern, sondern melden.
- Nie Passwörter oder Schlüssel in den Code schreiben. Sie stehen in den Vercel-Umgebungsvariablen.

## Schlanker Ablauf

Ziel: gute Qualität mit möglichst wenig Verbrauch. Nichts doppelt lesen, prüfen oder berichten.

- **Klein** (Farben, Beschriftungen, ein Knopf, ein einzelner Text, kleine Korrektur): direkt erledigen, selbst kurz anschauen. Kein Team, kein Prüf-Agent.
- **Normal** (neues Spiel, neuer Trainer, neue Kategorie): selbst in der Sitzung programmieren und testen, danach **eine** Runde mit einem Prüf-Agenten (Aufwand «medium»).
- **Schwierig** (Live-Verbindung, Lobby, Login, Speichern, unklare Ursache, schon einmal misslungen): zuerst Ursache oder Plan mit Aufwand «xhigh» erarbeiten, dann umsetzen, danach eine Runde mit einem Prüf-Agenten (Aufwand «high»).
- **Fragensätze:** siehe unten. Ein einzelner geänderter Text ist «klein», wird aber am Themenblatt kontrolliert.

Diese Datei ist der ausdrückliche Auftrag, Agenten so einzusetzen und den Aufwand so zu setzen. Mehr Agenten oder Runden nur, wenn die Lehrperson es verlangt.

**Sitzungen:** Pro Auftrag eine frische Sitzung. Kurz darauf noch etwas am gleichen Auftrag: gleiche Sitzung. Am nächsten Tag oder bei einem neuen Thema: neue Sitzung.

**Lesen:** Nur die Dateien und Abschnitte öffnen, die der Auftrag braucht. Agenten bekommen im Auftrag genau gesagt, welche Dateien und welches Themenblatt sie lesen sollen.

**Berichten:** Ein kurzer Bericht am Schluss: was gemacht wurde, was offen ist. Keine Zwischenberichte, nichts mehrfach zusammenfassen.

## Unterlagen: Themenblätter

Die Unterlagen liegen im privaten Google Drive der Lehrperson, nicht auf GitHub (die Repos sind öffentlich). Aufbau: Ordner «NT-Tools» → «1. Oberstufe» / «2. Oberstufe» / «3. Oberstufe» → Kapitel → Dossier und Themenblätter.

- Ein Themenblatt fasst ein Unterkapitel auf 1 bis 2 Seiten zusammen: Lernziele, Zusammenfassung, Fachbegriffe, wichtige Aussagen, Seitenzahlen im Dossier. Beispiel: «1.3 Mikroskopieren».
- **Zuerst nur das Themenblatt des betroffenen Unterkapitels lesen.** Das ganze Dossier nur öffnen, wenn das Blatt eine Frage offen lässt, und dann nur die genannten Seiten.
- Kommt ein neues Dossier dazu: einmal lesen, Themenblätter gleich aufgebaut anlegen, im richtigen Ordner ablegen.
- Dossiers, Themenblätter und längere Abschnitte daraus nie ins Repo legen.

## Fragensätze: höchste Qualität

Die Fragen bestimmen direkt, was die SuS lernen. Fachliche Richtigkeit geht vor Tempo und Menge. Lieber weniger, dafür gute Fragen.

**Beim Erstellen**

- Vom Themenblatt, Dossier oder den Lernzielen ausgehen, die die Lehrperson liefert. Fehlt die Grundlage, danach fragen. Nichts erfinden.
- Fachbegriffe genau so verwenden wie im Lehrmittel.
- Alle Lernziele abdecken und nicht nur Begriffe abfragen, sondern auch Verstehen und Anwenden.
- Sprache für die Oberstufe (Realschule): kurze Sätze, eine Sache pro Frage, keine doppelten Verneinungen.
- Falsche Antworten sollen typische Denkfehler aufgreifen, aber eindeutig falsch sein. Die richtige Antwort darf nicht durch Länge, Wortlaut oder Grammatik auffallen.

**Danach prüft ein separater Agent mit Aufwand «xhigh» den Inhalt, einmal.** Werden die gleichen Fragen auf mehreren Websites gebraucht (NT-Tools und Lernarena), gilt diese eine Prüfung für alle. Nur neue oder geänderte Fragen prüfen, nicht den ganzen Bestand. Der Agent bekommt die Fragen und das Themenblatt, aber nicht die Überlegungen des Erstellers. Er kontrolliert jede dieser Fragen einzeln, keine Stichproben:

1. Er löst die Frage zuerst selbst, ohne die hinterlegte Lösung anzusehen, und vergleicht erst dann.
2. Ist die Lösung fachlich richtig und stimmt sie mit den Unterlagen überein?
3. Ist genau das richtig, was als richtig hinterlegt ist? Könnte eine falsche Antwort auch stimmen, auch wenn das Spiel sie aus anderen Karten zieht?
4. Ist die Frage verständlich, stufengerecht und ohne Schreibfehler?
5. Passen Bild, Markierung und Erklärung zur Frage?
6. Gibt es Doppelte oder Lernziele ohne Frage?

Im Schlussbericht alle fachlich unsicheren Fragen einzeln auflisten, damit die Lehrperson entscheidet. Nie eine unsichere Frage stillschweigend übernehmen.

## Qualitätskontrolle: ohne Aufforderung

1. Selbst testen und gefundene Fehler beheben.
2. Bei «normal» und «schwierig» danach **einen** separaten Prüf-Agenten starten. Er bekommt nur die Beschreibung, was funktionieren soll, und wie man die Seite lokal startet. Er erfährt nicht, was der Programmierer schon geprüft hat oder wo er Fehler vermutet.
3. Der Prüf-Agent testet im echten Browser, ändert keinen Code und meldet nur echte Fehler, die er zweimal auslösen konnte. Keine Geschmacksfragen und keine Verbesserungsideen. Unsicheres meldet er kurz als Verdacht.
4. Gemeldete Fehler nachstellen, beheben und **selbst** kontrollieren. Keine zweite Runde. Ausnahme: Bei «schwierig» prüft der gleiche Agent die behobenen Fehler einmal nach.

### Übersichtlichkeit und Bedienung

Ziel: clean, übersichtlich und ohne Erklärung bedienbar, für SuS und Lehrperson. Darauf achtet, wer programmiert, selbst; der Prüf-Agent macht dazu keine Vorschlagsliste. In neuen Ansichten direkt umsetzen:

- **Keine unnötigen Texte:** keine Erklärungen, die niemand braucht, keine Wiederholungen, keine technischen Hinweise.
- **Keine unnötigen Felder und Knöpfe:** nichts doppelt, lieber eine gute Voreinstellung.
- **Klare Darstellung:** logische Reihenfolge, genug grosse Schrift (vor allem am Beamer), gleiche Abstände, einheitliche Knöpfe, wenig Scrollen, Wichtiges nicht unter dem Bildrand.
- **Kurze Wege:** wenige Klicks bis zum Spielstart, immer klar, was als Nächstes zu tun ist.

Hinweise zu Datenschutz, Sicherheit, Datenverlust und Fehlern nie als unnötig entfernen. Fällt an bestehenden Ansichten etwas stark auf, höchstens in einem Satz im Schlussbericht erwähnen.

### Umfang

- Änderung an einer bestehenden Funktion: diese Funktion und was direkt davon abhängt.
- Neues Spiel oder neuer Trainer: das Neue bis zum Endbildschirm durchspielen, nicht die ganze Website.
- Änderung an gemeinsamem Code (Verbindung, Login, Speichern): jedes Spiel, das ihn benutzt, einmal durchspielen.

### Dabei mitprüfen, soweit betroffen

- Grössen 1366x768 (Schülerlaptop) und 390x844 (Handy), bei Beamer-Ansichten auch 1920x1080
- richtige und falsche Antworten, Punkte und Endstand
- Seite neu laden, Zurück-Taste, Doppelklick, leere und sehr lange Eingaben, Umlaute
- Live-Spiele mit einer Lehrperson und mehreren SuS in getrennten Browserfenstern, inklusive verspätetem Beitritt und Verlassen
- Fehlermeldungen in der Browserkonsole und fehlende Bilder

Nur lokal testen, nie gegen die Live-Seite. Das Schulnetz lässt sich nicht nachstellen: Bei Änderungen an der Verbindung immer an einen kurzen Test auf einem Schülerlaptop erinnern.
