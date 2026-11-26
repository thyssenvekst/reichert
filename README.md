# Website Till Reichert – Rechtsanwalt, Fachanwalt für Miet- und Wohnungseigentumsrecht

Statische Website (HTML, CSS, wenig JS), ohne Cookies, Tracking oder externe Dienste. Schriften lokal (als Data-URI, funktioniert auch per Doppelklick).
Lokal ansehen: ZIP entpacken, `index.html` öffnen oder im Ordner `python3 -m http.server` starten.
Erzeugt mit `python3 -I _werkzeuge/build.py`. Alle Seiten tragen `noindex, nofollow` – vor dem Livegang in `build.py` (Funktion `head`) entfernen.

## Seiten
`index.html` (Start), `kanzlei.html` (Kanzlei und Person), `mietrecht.html`, `wohnungseigentumsrecht.html`, `verwaltung.html` (Vermögens-, Haus- und WEG-Verwaltung), `erbrecht.html`, `arbeitsrecht.html`, `familienrecht.html`, `strafverteidigung.html`, `kontakt.html` (Kontakt und Anfahrt), `impressum.html`, `datenschutz.html`, `404.html`, dazu `sitemap.xml`, `robots.txt`.

## Quellen (a-wie-anwalt.de, abgerufen 26.11.2026)
Startseite (Kanzleitext, Bürozeiten, Kooperation, Kontakt, Tätigkeitsschwerpunkte, Notruf), /miet-und-weg-recht/ (Fachanwalt, kommunales Wohnungsunternehmen, LHM Sozialreferat, Netzwerk Architekten/Sachverständige/Techniker, Vergütungsmodelle), /arbeitsrecht/, /strafverteidigung-ordnungswidrigkeiten/ (Notruf, Verein Münchener Rechtsanwälte zur schnellen Hilfe in Strafsachen, Vermittlung von Strafverteidigern), /kontakt/, /impressum/.

## Vor Veröffentlichung von der Kanzlei zu bestätigen
1. **Abweichende Anschrift:** Die alte Datenschutzerklärung nennt als Verantwortlichen „Kanzlei am Königsplatz – Rechtsanwalt Till Reichert, Richard-Wagner-Str. 17, 80333 München“. Impressum und Kontakt nennen Karlsplatz 4, 80335 München. Die neue Website verwendet durchgehend Karlsplatz 4.
2. **Impressum unvollständig auf der alten Seite:** ergänzt wurden allgemeingültige Pflichtangaben (Berufsbezeichnung, Berufsregeln, Streitschlichtung) und die Rechtsanwaltskammer München als zuständige Kammer (bitte bestätigen). **Fehlen noch:** Berufshaftpflichtversicherung (Versicherer, Geltungsbereich, § 51 BRAO) und ggf. USt-IdNr. – nicht erfunden, bitte nachreichen.
3. **Datenschutz:** neu für eine Seite ohne Cookies/Tracking verfasst (die alte nannte Google Analytics, AdWords, Facebook). Hoster ergänzen; die alte Benennung von Till Reichert als eigener Datenschutzbeauftragter wurde nicht übernommen (Interessenkonflikt) – ggf. klären, ob ein DSB nötig ist.
4. **Vermögens-, Haus- und WEG-Verwaltung:** Die alte Seite nennt die Gebiete nur als Stichwort. Klären, ob rechtliche Beratung dazu gemeint ist oder eigene Verwaltungstätigkeit; Text ist bewusst neutral.
5. **Erbrecht und Familienrecht:** auf der alten Seite nur als Stichwort. Die kurzen Texte (Gesprächsvorbereitung, Bezug zu Immobilien/Wohnung) sind neu formuliert und sollten freigegeben werden. Ebenso der Satz zu Ordnungswidrigkeiten/Einspruchsfrist.
6. **„Team qualifizierter Rechtsanwälte“** (alte Startseite) wurde nicht übernommen, um keine Mitarbeiter oder Partner zu suggerieren; dargestellt ist nur die Kooperation mit Rechtsanwälten anderer Fachgebiete.
7. **Strafsachen:** Die alte Seite spricht von „Vermittlung“ von Strafverteidigern – so übernommen. Mitgliedschaft im Verein bitte bestätigen.
8. **Porträt:** Auf der alten Seite gibt es ein Foto (`/wp-content/uploads/2014/01/Till-Reichert.jpg`). Es wurde nicht übernommen; ein aktuelles, freigegebenes Porträt kann das Monogramm auf Start- und Kanzleiseite ersetzen.
9. Anfahrtstext (S-Bahn-Stammstrecke, U4/U5, Tram am Stachus) ist allgemeines Ortswissen – kurz prüfen.

## Schriften und Lizenzen
Source Serif 4 (Adobe) und Hanken Grotesk, SIL Open Font License 1.1 (`assets/fonts/LICENSE-*`). Keine Fotos, keine Fremdbilder.

## Prüfung (26.11.2026)
Alle 13 Seiten: interne Links, Anker, CSS/JS per Skript geprüft (keine Fehler), je eine `h1`, Telefon-/E-Mail-Links im Format `tel:+49…`/`mailto:`. Kein horizontales Scrollen bei 375, 768, 1024 px. Sichtprüfung Start (1440, 390), Mietrecht (390), Kontakt (768, 1440), Mobilmenü und Rechtsgebiete-Menü. Schriften geladen, Konsole ohne Fehler.
