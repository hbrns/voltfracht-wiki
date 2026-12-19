# Fahrer & Ausbildung (ab Version 0.19)

Mit Version 0.19 führt VoltFracht ein **Fahrer-System** ein: Disponenten
stellen E-LKW-Fahrer ein, bilden sie aus und verwalten sie. Fahrer
beeinflussen je nach Ausbildungsstand die Batterieeffizienz der Fahrzeuge,
die Umdrehzeiten und die Auftragsboni.

---

## 1. Voraussetzungen & Einstellung

* [**Depot-Level 2**](depot-hall.md) ist erforderlich, um Fahrer hinzuzufügen
  (vierter Stellplatz).

* Der **erste Fahrer ist gratis**, jeder weitere kostet 25 % mehr als der
  Vorgänger: 25'000 € für den zweiten, 31'300 € für den dritten, 39'100 € für
  den vierten.

* Jeder Fahrer hat einen **Charakter**, der die Reichweite auf seinem Gebiet
  beeinflusst:

  * **Spezialist** (teuerster)
  * **Allrounder** (mittlerer Preis)
  * **Solide** (günstigster)
* **Einweisung**: Die Fahrer-Einweisung wird nur noch angezeigt, wenn noch
  keine Fahrer eingestellt sind (ab 2026-12-02).

### Fahrermarkt

* Jede Stunde erscheint ein neuer Fahrer im Markt und bleibt 24 Stunden
  stehen.

* Der erste Fahrer wird in der Einführung kostenlos gestellt; ab dem zweiten
  lohnt es sich, den Charakter zu prüfen.

---

## 2. Ausbildung

* Jeder Fahrer kann bis zu **50 Ausbildungspunkte** erhalten; die Lernzeit
  steigt quadratisch:

  * Punkt 1: 30 Minuten, 2'000 €
  * Punkt 10: 50 Stunden, 200'000 €
* **Lieblingsgebiet**: Lernzeit halbiert.
* **Ungeliebtes Gebiet**: Lernzeit verdoppelt.
* **Coins** können verwendet werden, um Ausbildungspunkte zu überspringen.

### Ausbildungszentren

* Ausbildungspunkte können auf Ausbildungsplätzen erworben werden:
  * 1 Platz ohne Abo
  * 2 Plätze mit [PRO](../06-economy/premium.md)
  * 3 Plätze mit [PRO+](../06-economy/premium.md)
* Jede Ausbaustufe des Ausbildungszentrums fügt einen weiteren Platz hinzu und
  senkt die Lernzeit.

* **Stufe 2** kostet 5 Millionen € und 6 Stunden Bauzeit.

---

## 3. Rangsystem

Der Rang ist nur ein Name für den Ausbildungsstand und bringt selbst **keinen
Bonus** — er zählt die gekauften Ausbildungspunkte:

| Rang | Ab (Ausbildungspunkte) |
| :--- | :--- |
| Geselle | 5 |
| Profi | 12 |
| Meister | 20 |
| Legende | 30 |

Mehr Geld bringt jeder einzelne Ausbildungspunkt in der Qualifikation, in die
du ihn steckst — unabhängig davon, welcher Rang auf dem Namensschild steht.

---

## 4. Depotkapazität für Fahrer

* Jeder Stellplatz kann **3 Fahrer** beherbergen.
* Mit 4 Stellplätzen sind 12 Fahrer möglich, mit 12 Stellplätzen 36 Fahrer.

---

## 5. Fahrerwahl & Stammfahrer

* Jede Fahrt hat einen Fahrer. Ohne Wahl fährt der **Standardfahrer** — er
  kostet nichts und bringt nichts. Nach jedem Losschicken und Einreihen steht
  die Wahl wieder auf ihm; jede Etappe wird einzeln besetzt.
* Hat ein LKW einen **Stammfahrer**, ist dieser vorausgewählt — beim
  Losschicken aber nur, wenn er gerade frei ist.
* Ein angestellter Fahrer bringt Prozente auf den Grundpreis, aber nur für
  das, was der jeweilige Auftrag trifft: Tonnage, Warengruppe und Zielland.
* **Tonnagen-Boni wirken auf die Zugmaschine, nicht auf Fracht/Auftrag.**
  Zur Umfrage „Fahrer Bonus?“ vom 2026-12-10, 16:18 Uhr UTC
  ([Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1580619809442500711),
  in #💬-general-chat). Abstimmungsergebnis: „Zugmaschine“ (🛻) gewann mit
  **10 von 15 Stimmen**
  ([Ergebnis-Post](https://discord.com/channels/1544449529728860241/1544449530957922370/1580982224403169381),
  2026-12-11, 16:18 Uhr UTC) (Änderung aktiv seit 0.22, 2026-12-16).

---

## 6. Flottenübersicht (*Meine Flotte*)

Alle LKW auf einen Blick — Status (bereit, unterwegs, lädt, belädt),
Akkustand, Standort, Ziel und Routenfortschritt. Antippen öffnet die Details
mit Route, [Ladeplanung](../02-mechanics/routing-charging.md) und Verbrauch. Siehe
[Premium, Coins & Booster](../06-economy/premium.md) für PRO-/PRO+-Details zum
Ist-Verbrauch.
