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

## Fahrzeitberechnung & Idealzeit

Die **Idealzeit** ist eine reine Faustformel: Strecke geteilt durch
**80 km/h**, plus **30 Minuten Beladen** und — falls der LKW erst zum
Beladeort fahren muss — die Leerfahrt ebenfalls mit 80 km/h. Stau, Tempolimits
und Ladestopps stecken nicht drin. In der Praxis dauert eine Tour deshalb
deutlich länger — im Schnitt etwa das **1,5-Fache**, weil der LKW einen Großteil
der Zeit an der Ladesäule steht. Sobald du einen LKW auswählst, rechnet das
Spiel die echte Route mit Ladestopps und Verkehr; die Zeit heißt dann
**„bis Lieferung"** statt „Idealzeit".

Details siehe
[Routing & Lademechanik](../02-mechanics/routing-charging.md)
(„Idealzeit vs. Realzeit").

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

---

## Event-LKW (Aktionsfahrzeuge)

* **Nur das jeweilige Event zählt**: Während eines Events gelten die
  Doppel-Kilometer bzw. Doppel-Punkte nur für die Aktions-LKW dieses Events
  (z. B. die Frost-Serie während der Weihnachtsaktion) — nicht für alle
  jemals gekauften Event-Fahrzeuge.

* **Nach dem Event** sind die Aktions-LKW Sammlerstücke und können ganz
  normal als LKW weitergenutzt werden. Eine spätere Sonderverwendung ist in
  Planung, aber noch nicht entschieden (Stand: 2026-12-08).

Details siehe [Events & Sonderveranstaltungen](../04-events/index.md) und die
[Aktions-LKW](../03-vehicles/trucks/index.md).

---

## Fahrerwahl, Stammfahrer & Fahrer-Bonus

* **Stammfahrer (seit 0.22):** Ein LKW kann einem Fahrer fest zugeordnet
  werden; beim Losschicken ist dieser vorausgewählt, sofern er gerade frei
  ist.
* **Fahrer-Bonus auf der Zugmaschine (seit 0.22):** Der Bonus wirkt nicht
  auf die Fracht, sondern auf die Zugmaschine. Der Entwickler hat dazu am
  2026-12-10, 16:18 Uhr UTC in #💬-general-chat die Umfrage „Fahrer Bonus?“
  gestellt
  ([Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1580619809442500711)):
  „Zugmaschine“ (🛻) gewann mit **10 von 15 Stimmen**
  ([Ergebnis-Post](https://discord.com/channels/1544449529728860241/1544449530957922370/1580982224403169381),
  2026-12-11, 16:18 Uhr UTC).

Details siehe [Fahrer](../05-fleet/drivers.md) („Fahrerwahl & Stammfahrer“).

---

## Effizienz-Boost & „Gemeinsam kWh laden“

* Der **Effizienz-Boost** senkt den Energieverbrauch der LKW um **25 %**
  (siehe [Premium, Coins & Booster](../06-economy/premium.md)).
* Gezählt wird bei der Wochenaufgabe „Gemeinsam kWh laden“ die **wirklich
  geladene Energie** (siehe
  [Wochenaufgaben](../07-syndicates/challenges.md)). Weniger Verbrauch heißt
  also weniger kWh für die Aufgabe — dafür spart man in der Zeit Ladekosten.
  Wer gezielt auf das kWh-Ziel hinarbeitet, verzichtet deshalb besser auf den
  Boost. (Entwickler-Antwort vom 2026-12-21,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1584622199786967041).)

## Kontrollen & Spieleraktivität

Mit **Version 0.22** kommen Kontrollen gegen automatische Skripte und
Spiel-Bots:

* **Was passiert bei einer Kontrolle?** Geplant ist ein maximaler Verlust von
  **10 Minuten Echtzeit**, wenn man bei einer Kontrolle nicht online ist.
* **Wie oft gibt es Kontrollen?** Die Anzahl richtet sich nach der
  Spieleraktivität und ist nach oben begrenzt (**max. 5 pro Tag**). Wer alle
  2 Minuten einen LKW losschickt, wird nicht nennenswert gestört; wer nur ab
  und an online ist, bekommt die Kontrollen seltener.
* **Stand 2026-12-16:** Live mit 0.22 — die Verkehrskontrolle winken LKW auf
  freier Autobahn raus; ohne Online-Präsenz fährt die Tour spätestens nach knapp
  10 Minuten von selbst weiter.
* **Abfertigungsrampe (Stand 2026-12-20):** Die Rampe ist die Anti-Bot-
  Abfertigung — eine Aufgabe, die ein Mensch in Sekunden löst, ein Programm
  nicht. Seit 2026-12-19 wird deutlich seltener abgefertigt; seit der Nacht
  zum 2026-12-21 ist das freie Tor wieder klar markiert (Entwickler-Erklärung
  vom 2026-12-20,
  [Discord](https://discord.com/channels/1544449529728860241/1584179002673725450/1584179002673725450)).
  Community-Umfrage „Wie soll es mit der Rampe weitergehen?“ (2026-12-20 bis
  2026-12-23): „Fairplay mit Rampe“ gewann mit 40 von 47 Stimmen
  ([Frage](https://discord.com/channels/1544449529728860241/1584179002673725450/1584179121259286569),
  [Ergebnis](https://discord.com/channels/1544449529728860241/1584179002673725450/1585266308252180624))
  — die Rampe bleibt also mit Fairplay-Regeln.
* **Kamera bei Kontrollen (Einstellungen → „Polizeikontrolle“):** Wird ein LKW
  angehalten, schwenkt die Karte kurz vorher einmal in die 3D-Ansicht auf
  diesen LKW. Das passiert nur auf dem Karten-Reiter und nicht, solange ein
  Fenster offen ist oder du die Karte gerade selbst bewegt hast — dann
  erscheint stattdessen ein Hinweis, den du antippen kannst. Mit
  **„Nur Hinweis“** schwenkt die Karte nie von selbst. Die Einstellung gilt
  nur auf diesem Gerät.

## Fahrzeug-Statistik: gemessene Durchschnittswerte nach Fahrzeugtyp

Ein Spieler hat die In-Game-Statistik „Durchschnittswerte nach Fahrzeugtyp"
ausgewertet und am 2026-12-10 im Discord-Kanal 💡-tipps-und-tricks geteilt.
Datenbasis: 10 Fahrzeuge des Spielers; **Anz.** = wie viele Fahrzeuge des
jeweiligen Typs in die Messung eingegangen sind. Die Durchschnittswerte sind
nach Fracht-km gewichtet, sortiert nach Ø Umsatz:

| Fahrzeugtyp | Kaufpreis | Anz. | Ø Umsatz | Ø Fahrten | Ø km | Ø kWh/100 km |
| --- | --- | --- | --- | --- | --- | --- |
| [Frost 40t 2026](../03-vehicles/trucks/40t/frost-40t-2026.md) | 7'999 ★ | 1 | 2,43 Mio € | 36,0 | 61.103 | 93,8 |
| [Fjorvex FM Heavy](../03-vehicles/trucks/44t/fjorvex-fm-heavy.md) | 780'000 € | 2 | 2,40 Mio € | 24,5 | 56.178 | 109,8 |
| [AuraPod Autonomous](../03-vehicles/trucks/40t/aurapod-autonomous.md) | 620'000 € | 5 | 2,25 Mio € | 38,4 | 59.830 | 86,9 |
| [Helion Mega 900](../03-vehicles/trucks/40t/helion-mega-900.md) | 520'000 € | 2 | 2,23 Mio € | 42,5 | 56.803 | 119,7 |

Lesebeispiel: Vom Discord-Beitrag — **Ø Umsatz pro Fahrt** (in T€, absteigend):
Helion Mega 900 42,5; AuraPod Autonomous 38,4; Frost 40t 2026 36,0; Fjorvex FM
Heavy 24,5. Abgeleitet davon — ROI (Ø Umsatz pro Fahrzeug dividiert durch
Kaufpreis bzw. Marktwert, absteigend): Helion Mega 900 — € 2,23 Mio / € 520'000
≈ **4,3×**; AuraPod Autonomous — € 2,25 Mio / € 620'000 ≈ **3,6×**; Frost 40t
2026 — € 2,43 Mio / € 700'000 Marktwert ≈ **3,5×**; Fjorvex FM Heavy — € 2,40
Mio / € 780'000 ≈ **3,1×**. Einzelmessung eines Spielers, keine Garantie.
