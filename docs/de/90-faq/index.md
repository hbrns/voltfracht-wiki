# Häufige Fragen (FAQ) & Fehlerbehebung

Hier findest du Antworten auf häufige Fragen und wie du Probleme meldest.
Laufende Server-Vorfälle und behobene Fehler dokumentieren wir im
[Release-Protokoll](../08-references/changelog.md).

---

## Fehler melden

* Im Spiel unter **Einstellungen → „Fehler melden"** (ganz unten) kannst du
  einen Fehlerbericht mit **Logfile** abschicken — fast alle behobenen Fehler
  kamen aus solchen Meldungen.

* Jede Buchung in den Finanzen hat eine **kopierbare Belegnummer** plus
  Melde-Knopf. Gib bei Problemen immer die Belegnummer an (z. B. bei
  Auszahlungsfehlern oder auffälligem Notlauf).

* Antworten des Entwicklers auf Ingame-Fehlermeldungen erscheinen direkt im
  Spiel (seit 0.18), nicht mehr per E-Mail.

---

## Fahrzeitberechnung & Idealtimer

Die angezeigte Fahrzeit basiert auf einer **Idealtimer-Annahme**:

* Durchschnittsgeschwindigkeit 70 km/h — ohne Stau, Baustellen, Ampeln
* ohne Ladestops oder Wartezeiten
* direkte Route ohne Zwischenstopps

Bei langen Strecken kann die reale Fahrzeit deutlich länger sein. Die Anzeige
ist eine optimistische Schätzung.

---

## Server-Updates, Wartung & Datenverlust

* Nach einem Server-Update solltest du die **Seite neu laden** — wer die Seite
  über ein Update hinweg offen lässt, erlebt ein automatisches Neuladen. Dabei
  geht nichts verloren: Fahrten, Aufträge und Geld liegen serverseitig.

* **Tagesziele** werden um Mitternacht festgelegt; Änderungen sind erst ab
  dann sichtbar — Berechnung siehe
  [Tagesziele](../02-mechanics/the-daily-goals.md).

* Server-Updates werden in der Regel nachts eingespielt (kurze Downtime, z. B.
  01:00 oder 03:00 Uhr). Laufende Touren sind davon nicht betroffen.

---

## Serverstörungen & Auszahlungsfehler

Typische Symptome bei serverseitigen Störungen (z. B. externer
Datenbank-Dienstleister): Auszahlungsfehler, Serverausfälle, Verzögerungen
beim Losschicken von LKW und bei [Deals](../02-mechanics/deals.md). Solche
Vorfälle werden im [Release-Protokoll](../08-references/changelog.md)
dokumentiert — inklusive
Kompensationen (z. B. Nachzahlung nach dem Deal-Bonus-Fehler vom
2026-10-27, die als eigene Buchung in den Finanzen erscheint).

Melde Auszahlungsfehler mit der Belegnummer über „Fehler melden".

---

## Ladestopp- & Ladeplanung

Verhalten und Steuerung von Ladestopps (Säulentausch, Warteschlangen,
Notlauf) sind in [Routing & Lademechanik](../02-mechanics/routing-charging.md)
beschrieben. Bekanntes Verhalten: Ist eine Säule belegt, wartet der LKW mit
Countdown, statt abzubrechen, und meldet sich, sobald sie frei wird.

---

## Auftragsfindung & Filter

Wenn du keine Aufträge findest:

* Reduziere temporär die Filter (z. B. „Nur mein Standort"), um mehr Angebote
  zu sehen.

* Prüfe, ob dein **Standort** korrekt ist — ein LKW an einer Ladesäule sieht
  mit „Nur mein Standort" die Umgebung mit.

* Prüfe, ob die nötigen **Warengruppen** und **Nachbarländer** freigeschaltet
  sind.

Details siehe
[Frachtenbörse & Frachtsysteme](../02-mechanics/freight-exchange.md)
(„Börsen-Suche & Filterwerkzeuge").
