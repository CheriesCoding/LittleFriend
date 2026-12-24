# Little Friend

Ein kleines virtuelles Haustier für den Browser. Eine einzige HTML-Datei, keine Installation, keine Abhängigkeiten.

## Spielen

**Lokal:** Repository herunterladen (Code, dann Download ZIP), entpacken und `index.html` per Doppelklick im Browser öffnen.

**Online mit GitHub Pages:** Im Repository unter Settings, Pages, Branch `main` und Ordner `/ (root)` wählen. Danach ist das Spiel unter `https://DEINNAME.github.io/REPONAME/` erreichbar und lässt sich auf dem Handy zum Home-Bildschirm hinzufügen.

## Spielprinzip

- Beim Start wählst du Farbe und Muster der Eischale und eines von drei Eiern. Jedes Ei enthält eine andere Art (Blobby, Mieze, Dino) mit eigenen Eigenschaften.
- Füttern, Spielen, Licht, Putzen, Medizin und Status. Das Tier lebt in Echtzeit, auch wenn die Seite geschlossen ist.
- Ohne Pflege stirbt es nach etwa einem Tag.
- Wachstum: Baby nach dem Schlüpfen, Kind nach 1 Tag, Erwachsen nach 3 Tagen.
- Der Spielstand liegt im Browser (localStorage) und gilt nur für dieses Gerät.

## Buntes Pixel-Zimmer

- Dein Tier erkundet das Zimmer selbstständig. Hinten wirkt es kleiner, vorne größer. Du kannst es auch mit einem Tipp auf den Boden zu einer Stelle schicken. Es schaut gelegentlich aus dem Fenster oder spielt mit dem Ball. Tippe auf Bett, Napf oder Ball, um die passende Pflegeaktion zu starten. Beim Füttern läuft es zum Napf und zum Schlafen ins Bett. Nach dem Minispiel spielt es noch kurz mit dem Ball. Die Pflegewerte werden sofort gespeichert; nur die Animation läuft danach. Bei Krankheit und im Schlaf bleibt es ansonsten stehen.
- Die fünf farbigen Statusbalken zeigen Hunger, Laune, Hygiene, Energie und Gesundheit. Die ursprünglichen Pflegeaktionen, Arten und Wachstumsstufen bleiben erhalten.
- Das Zimmer wechselt automatisch passend zur Jahreszeit. Weihnachten, Halloween und der jährliche Geburtstag (ab dem ersten Jahrestag) haben eigene Dekoration. Du kannst je Ereignis und Kalenderjahr ein Geschenk öffnen, in einem bebilderten Enthüllungsfenster ansehen und in der Sammlung behalten. Gesammelte Objekte haben eigene Pixelgrafiken: Little Friend holt sie gelegentlich selbst zum Spielen hervor; per Tipp auf ein Sammlungsbild kannst du das ebenfalls auslösen. Die Sammlung zeigt auch bereits vorhandene Geschenke mit Jahr und Anzahl. Geschenke und Geburtstag sind Bestandteil des lokalen Spielstands und des bestehenden Exports.
- Die Bewegungsanimation respektiert die Systemeinstellung für reduzierte Bewegung. Bestehende Spielstände werden beim Laden ergänzt, nicht zurückgesetzt.

## Freischaltbare Zimmer und Spielmünzen

- Über „Zimmer“ kannst du die Hintergründe als Vorschaubilder ansehen und wechseln. 5 Münzen pro gewonnenem Minispiel, 2 fürs Mitspielen.
- Der Blumengarten kostet 15 Spielmünzen, die Raumstation schaltet sich beim Erwachsenwerden frei. Der Weihnachtsstern und der Halloween-Kürbis schalten Winterland und Gruselwald frei, auch wenn du das Geschenk bereits in einem alten Spielstand gesammelt hattest. Das klassische Zimmer bleibt die Standardwelt; das Zuckerzimmer ist kostenlos zusätzlich verfügbar. Die Korallenbucht mit Muschel-Schlafplatz, Fischen und Perle kostet 25 Spielmünzen; die Zauberbibliothek mit Sessel, Sternenteppich und Zauberbuch wird ab Level 2 freigeschaltet. Die Welten sind komplett unterschiedlich aufgebaut: Zuckerzimmer, Blumengarten mit Teich und Hängematte, Winterlandschaft mit Iglu und Schneemann, Gruselwald mit Spukhaus sowie Raumstation mit Panoramafenster. Jede hat ein eigenes Spielobjekt (Bonbon, Schmetterling, Rakete, Schlitten, Laterne).
- Das Tier beschäftigt sich länger mit Objekten, wechselt zwischen Herumlaufen, Fenster, Spielzeug und gesammelten Geschenkobjekten. Automatische Aktivitäten wiederholen sich nicht direkt und haben eine Pause von mindestens 20 Sekunden. Coins, Zimmer und Geschenke bleiben auch beim nächsten Tier erhalten; ein bewusstes Zurücksetzen löscht den Spielstand.

## Tests

Das Spiel selbst ist weiterhin ohne Installation spielbar. Die optionalen Logik- und Canvas-Tests laufen mit Node.js und `@napi-rs/canvas`:

```sh
npm install --no-save --package-lock=false @napi-rs/canvas
node --test tests/room.test.cjs
```

Optionaler Browser-Test (Python mit Playwright und Chromium): `python tests/browser-smoke.py`. Er prüft mobile/kleine/Desktop-Ansicht, den alten Spielstand-Import, Schlüpfen, Pflege und gespeicherte Geschenke in einem frischen Testprofil.

## Entwicklermodus

7-mal schnell auf den Schriftzug LITTLE FRIEND oben auf dem Ei tippen. Dort lässt sich die nächste Phase auslösen. Der Code ist in `index.html` zwischen `DEV-START` und `DEV-ENDE` markiert und kann vor einer Veröffentlichung entfernt werden.
