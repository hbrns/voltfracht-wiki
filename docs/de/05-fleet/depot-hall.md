# Depot & Die Halle

Die effiziente Verwaltung der Flottenkapazität ist der Schlüssel zum
Skalieren der Logistikoperationen in VoltFracht. Dein Heimatdepot steuert
die aktive Fahrzeugbereitstellung, während die Halle als Langzeitspeicher für
inaktive LKWs dient.

---

## 1. Depot-Kapazität & Level-Skalierung

![Depot Level 1](../../assets/images/depot-lv1.webp)

Dein Depot bestimmt die maximale Anzahl aktiver E-LKWs, die gleichzeitig für
Frachtfahrten eingesetzt werden können.

### Unternehmens-Level & Stellplatz-Upgrades

* **Stellplatz-Skalierung**: Jeder zusätzliche Depot-Stellplatz erhöht deine
  maximale aktive Flottengröße.

* **Level-Fortschritt**: Unternehmenslevel skalieren direkt mit
  Depot-Erweiterungen (z. B. der Kauf eines 2. Depot-Stellplatzes erhöht dein
  Unternehmen auf Level 2).

* **Kapitalinvestitionen**: Höhere Depot-Stellplätze erfordern progressive
  Barzahlungen (€) oder Coin-Investitionen.

### Wirtschaftliche Fair-Play-Regeln

Um die Wettbewerbsintegrität in den Ranglisten zu wahren:

* **Keine Währungsumwandlung**: In-Game-Coins können nicht in virtuelle
  Euro-Bargeldbestände umgewandelt werden. Implementiert am 2026-09-30,
  um Ranglisten-Manipulation zu verhindern.

* **Depot-Aufwertungslimit**: Depot-Kapazitätserweiterungen mit Coins sind auf
  **Level 8 begrenzt**. Depot-Stellplätze ab Level 9 müssen ausschließlich
  durch erwirtschaftete Frachteinnahmen (€) finanziert werden.

Für vollständige wirtschaftliche und Anti-Cheat-Richtlinien siehe
[Wirtschaft & Fair-Play-Richtlinien](../06-economy/fair-play.md).

* **[Booster](../06-economy/premium.md)**: Ein Booster gilt 24 Stunden für die
  **gesamte Flotte**, nicht
  nur für einzelne Stellplätze. Der Preis richtet sich nach der Anzahl der
  Stellplätze zum Zeitpunkt des Kaufs (Basispreis ÷ 8 × Stellplätze, auf
  25 Coins gerundet) — es wird nicht nachberechnet.

**Depot-Stellplatz / Level · Stellplatz-Rolle & Flottenlimit · Primäre
Funktion**

- **Level 1** — 1 Aktiver LKW — Starter-Operationen mit 7,5t-E-LKW
- **Levels 2–5** — 2–5 Aktive LKWs — Regionale Erweiterung &
  18t/26t-Klassen-Zusätze

- **Levels 6–10** — 6–12 Aktive LKWs — Unternehmens-Flotten-Dispatching &
  44t-Schwertransport

---

## 2. Die Halle

![Halle Level 2](../../assets/images/hall-lv2.webp)

**Die Halle** ist eine dedizierte Fahrzeugspeichereinrichtung, die parallel zu
den aktiven Depot-Stellplätzen betrieben wird.

### Zweck der Fahrzeugspeicherung

* **Stellplatz-Freigabe**: Das Einlagern eines E-LKWs in der Halle befreit
  sofort einen aktiven Depot-Stellplatz für neue Fahrzeugkäufe, ohne einen
  Verkauf zu erzwingen.

* **Wert- & Kilometerstand-Erhaltung**: Eingelagerte LKWs werden komplett
  pausiert, was deren Kilometerstand, Batteriezustand und Wiederverkaufswert
  erhält.

* **Sammlerfahrzeug-Erhaltung**: Bietet sichere Aufbewahrung für seltene oder
  exklusive Event-Modelle (wie z. B. die
  [Spectre 7,5 t 2026](../03-vehicles/trucks/7.5t/spectre-7-5t-2026.md),
  [Spectre 18 t 2026](../03-vehicles/trucks/18t/spectre-18t-2026.md) oder
  [Early Bird 7S](../03-vehicles/trucks/7.5t/early-bird-7s.md)).

---

## 3. Einlagerungsregeln & Arbeitsablauf

Die Verwaltung von Fahrzeugen zwischen aktiven Depot-Stellplätzen und der Halle
folgt einfachen Regeln:

1. **Statusanforderung**: Ein LKW muss im Depot stehen und darf nicht
   unterwegs sein oder aktive Fracht transportieren, um in die Halle bewegt
   werden zu können.

2. **Reaktivierung**: Um einen LKW aus der Halle zurück in den Dienst zu
   übernehmen, muss mindestens ein aktiver Depot-Stellplatz frei sein.

3. **[Marktplatzhandel](marketplace.md)**: In der Halle eingelagerte Fahrzeuge
   können auch
   direkt auf dem Gebrauchtwagenmarkt gelistet werden, wenn die
   Kontoanforderungen erfüllt sind.

---

## 4. Außendepots (seit 0.22)

![Außendepot Stufe 1](../../assets/images/depot-external-lv1.webp)

Ab **Level 8** lässt sich in jeder freigeschalteten Stadt ein **Außendepot**
eröffnen und dort Stellplätze kaufen. Es gibt **3 Stufen**; das erste
Außendepot kostet **€2'000'000**, jedes weitere **€2'000'000 + N × €1'000'000**.
Dabei ist **N = Anzahl der bereits gekauften Außendepots** (jede Stadt kann
genau ein Außendepot haben; das Hauptdepot am Firmensitz zählt nicht als
Außendepot). Das erste Außendepot kostet also **€2'000'000**:

| N (Außendepots bereits gekauft) | Kosten nächstes Außendepot |
| :--- | ---: |
| 0 | €2'000'000 |
| 1 | €3'000'000 |
| 2 | €4'000'000 |

* Jeder Stellplatz erlaubt einen weiteren LKW im Besitz; gleichzeitig unterwegs
  sind weiterhin höchstens so viele LKW, wie du **Einsatzplätze** hast.
* **Stellplätze je Stufe**: Stufe 1 = 1 Stellplatz, Stufe 2 = 2, Stufe 3 = 3.
* Jeder LKW fährt dort los, wo er steht — am Außendepot bzw. am Auftragsort;
  kein LKW wird jemals versetzt.
* Neue LKW lassen sich direkt ins Außendepot kaufen.
* Der bisherige Weg „Inserat zurückziehen → zurück ins Depot“ entfällt; die
  Halle bleibt ein eigener Platz am Heimatdepot.
* Gekaufte Außendepot-Stellplätze zählen wie Depot-Ausbau und Halle zum
  Vermögen in der Rangliste (seit 0.22.418).
* [Syndikats-Wochenziel](../07-syndicates/challenges.md): Je Spieler zählen
  maximal so viele LKW wie Einsatzplätze; LKWs im Außendepot zählen nur, wenn
  sie tatsächlich fahren können.
