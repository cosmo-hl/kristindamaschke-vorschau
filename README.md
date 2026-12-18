# Kristin Damaschke – Website-Entwurf

Statischer Entwurf einer neuen Website für die Malerin Kristin Damaschke (Wismar), auf Deutsch.
Nicht für Suchmaschinen: `robots.txt` und `noindex` in jeder Seite sperren die Indexierung.

- `index.html` Start mit wechselnden Werken, `werk.html` Übersicht mit allen Vorschaubildern
- `werk/leinwand.html` und `werk/leinwand/*.html`: acht Leinwandarbeiten, je eine Seite mit Titel, Technik, Format und Anfrage
- `werk/aktuelle-arbeiten.html`: zwölf aktuelle Arbeiten in der Reihenfolge der Künstlerin
- `ausstellungen.html`, `ueber.html`, `kontakt.html`
- `_quelle/gen.py` erzeugt Variante A, `_quelle/gen2.py` Variante B in `v2/` (`python3 _quelle/gen.py`, mit `TEST=1` ohne Bilder)

Bilder liegen nicht in diesem Repository. Sie werden von Kristins bestehender Website
(static.wixstatic.com) und von ihrem Profil bei Saatchi Art geladen.
Alle Rechte an den Bildern liegen bei Kristin Damaschke.
Schriften: Cormorant Garamond und Inter (SIL Open Font License), vom eigenen Server. Keine Cookies, kein Tracking.
Variante B nutzt zusätzlich die vier Mixed-Media-Arbeiten im Ordner `bilder/` (von Kristin zur Verfügung gestellt),
zeigt die aktuellen Arbeiten in drei Gruppen (Vorschlag) und auf der Startseite ein Bild ohne Wechsel.
