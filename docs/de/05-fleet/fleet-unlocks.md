# Flotten-Freischaltungen: Tonnage & Frachtgruppen

Neben Ländern müssen auch **Tonnage-Klassen** und **Frachtgruppen-Lizenzen**
freigeschaltet werden, bevor entsprechende Aufträge in der
[Frachtbörse](../02-mechanics/freight-exchange.md) erscheinen und passende LKW
gekauft werden können. Beide Freischaltungen sind **dauerhaft** und kosten
[Coins (★)](../06-economy/premium.md). Die LKW selbst werden danach separat im
Shop mit € gekauft (siehe
[Fahrzeugklassen & Spezifikationen](../03-vehicles/index.md)).

---

## Tonnage-Klassen (Fahrzeugklassen)

Fünf Gewichtsklassen, fest in aufsteigender Reihenfolge — Stufen können
**nicht übersprungen** werden (z. B. nicht 18 t direkt auf 40 t; Fix in
0.20.75, siehe [Release-Protokoll](../08-references/changelog.md)):

| Stufe | Klasse | Status | Kosten |
| :--- | :--- | :--- | ---: |
| 0 | **7,5 t** — Letzte Meile | ab Spielbeginn freigeschaltet | gratis |
| 1 | **18 t** — Mittlerer Transport | Freischaltung nötig | ★1'000 |
| 2 | **26 t** — Schwerer Starraufbau | Freischaltung nötig | ★2'000 |
| 3 | **40 t** — Sattelzug | Freischaltung nötig | ★3'500 |
| 4 | **44 t** — Schwerer Sattelzug | Freischaltung nötig | ★6'000 |
| 5 | **120 t** — Schwertransport (seit 0.22) | Freischaltung nötig | Preis Stand 2026-12-16 nicht dokumentiert |

* Nach der Freischaltung erscheinen die LKW dieser Klasse im Shop und Aufträge
  dieser Nutzlast in der Börse. Die Stufen 1–4 kosten zusammen
  **★12'500**, die 120-t-Stufe zusätzlich (Preis Stand 2026-12-16 nicht
  dokumentiert).

* In der **7,5-t-Klasse** gibt es ausschließlich Standardfracht (siehe
  [Warengruppen-Verteilung](../02-mechanics/freight-exchange.md)).

* Die Beträge gelten für den Stand **2026-12-05** (im Spiel beobachtet) und
  können sich mit Updates ändern. Maßgeblich ist immer die Anzeige im Spiel.

---

## Frachtgruppen-Lizenzen (Warengruppen)

Acht Warengruppen. **Standard** ist ab Spielbeginn freigeschaltet, die übrigen
sieben werden einzeln gegen Coins freigeschaltet — **die Reihenfolge ist
beliebig**; anders als bei den Ländern richtet sich der Preis nicht nach einer
Stufe, sondern ist je Warengruppe fest:

| Warengruppe | Status | Kosten |
| :--- | :--- | ---: |
| **Standard** | ab Spielbeginn freigeschaltet | gratis |
| **Stückgut** | Lizenz nötig | ★250 |
| **Holz** | Lizenz nötig | ★300 |
| **Container** | Lizenz nötig | ★350 |
| **Tiefkühl** | Lizenz nötig | ★400 |
| **Flüssig** | Lizenz nötig | ★500 |
| **Schwerlast** | Lizenz nötig | ★600 |
| **Gefahrgut** | Lizenz nötig | ★800 |

* Jede Lizenz erhöht die Zahl sichtbarer Aufträge in der Börse — das
  Freischalten zusätzlicher Warengruppen ist der effektivste Weg zu mehr
  profitablen Aufträgen (siehe [Frachtbörse](../02-mechanics/freight-exchange.md)).
  Alle sieben Lizenzen zusammen kosten **★3'200**.

* **Saisonale Event-Fracht** (z. B. Kürbis zu Halloween, Weihnachtsware zu
  Weihnachten) braucht keine Lizenz und ist nur während des Events verfügbar —
  siehe [Sonderveranstaltungen](../04-events/index.md).

* Die Beträge gelten für den Stand **2026-12-05** (im Spiel beobachtet) und
  können sich mit Updates ändern. Maßgeblich ist immer die Anzeige im Spiel.

---

## Zusammenhang mit Ländern

Alle drei Freischaltarten wirken als unabhängige Filter auf die sichtbaren
Aufträge: Nutzlast des LKW, Warengruppen-Lizenz und Länderzugriff von Start
und Ziel (siehe [Frachtbörse](../02-mechanics/freight-exchange.md)). Länder
freischalten siehe [Länder-Freischaltungen](../08-references/country-unlocks.md).
