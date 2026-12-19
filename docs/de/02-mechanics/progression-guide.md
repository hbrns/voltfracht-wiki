# Eine Reise von Level 1 bis 10 - Eine subjektive Anleitung

Ein geführter Weg durch den Spielfortschritt — von der ersten Fahrt bis zur
großen Flotte. Details liegen auf den verlinkten Seiten. Aktuell ist nur
Level 1 ausformuliert, der Rest folgt Schritt für Schritt.

Lies dir das jeweilige **Level vor dem Handeln komplett durch**, um das
ganze Bild zu bekommen — die einzelnen Schritte bauen aufeinander auf.

Dieser Guide basiert auf dem Spielstand von **Version 0.22.433
(2026-12-19)**; spätere Updates können Details ändern — maßgeblich ist die
Anzeige im Spiel.

## Level 1: Start

Der beste Einstieg:

* **Gast-Konto sichern** (falls du als Gast startest): Ein Gast-Konto
  hängt nur an der Gerätesitzung — sichere es unter
  **Einstellungen → „Gast-Konto"** (E-Mail verknüpfen), sonst ist der
  Zugang bei App-Neuinstallation weg.
* **Heimatland wählen: Deutschland.** Deutschland grenzt an 9
  Nachbarländer, deshalb hast du mit deutschem Heimatdepot ab Tag eins
  Zugang zu 10 Nationen ohne Coins (Details und spätere Kosten siehe
  [Länder-Freischaltungen](../08-references/country-unlocks.md): mit
  DE-Start nur 21 Käufe für ★11'970 statt ★21'170).
* **Nicht in Deutschland zuhause?** Wähle trotzdem zuerst Deutschland
  und irgendeine deutsche Stadt — sobald das durch ist, stelle unter
  **Einstellungen** den Depot-Standort auf Land und Stadt um, die du
  wirklich willst — siehe
  [Städte- & Länder-Referenz](../08-references/cities.md). Dabei gleich
  mit erledigen: die **Firmenvorstellung** deines Unternehmens in den
  Einstellungen ausfüllen.
* **Heimatdepot-Stadt wählen.** Wähle eine Stadt mit guter
  Ladesäulen-Versorgung aus der
  [Städte- & Länder-Referenz](../08-references/cities.md) (104 Städte in
  31 Ländern). LKWs brauchen einen bekannten Standort (Depot oder
  Ladesäule), um wieder losgeschickt zu werden.
* **Erstes Fahrzeug.** Du startest mit einem einzelnen 7,5-t-E-LKW im
  Heimatdepot plus Startgeld. Die
  [7,5-t-Klasse](../03-vehicles/trucks/7.5t/index.md) ist ab Spielbeginn
  gratis freigeschaltet.
* **Sofort 2. und 3. LKW kaufen: Kanto Sprint E, €65'000.** Der
  [Kanto Sprint E](../03-vehicles/trucks/7.5t/kanto-sprint-e.md) ist der
  günstigste Shop-LKW der Klasse und mit 58 kWh/100 km der sparsamste —
  das senkt die Energiekosten pro Fahrt. 140 kWh Batterie, 241 km
  Reichweite, 100 kW Ladeleistung reichen für regionale Starter-Routen
  (80 km/h). Warte nicht auf die erste Rückfahrt: Mehrere aktive
  Fahrzeuge beschleunigen den Geldfluss von Anfang an (Empfehlung des
  Entwicklers). Alternativen:
  [Volta City 7](../03-vehicles/trucks/7.5t/volta-city-7.md) €75'000,
  [Elara eCity 7](../03-vehicles/trucks/7.5t/elara-ecity-7.md) €85'000,
  [Alpin E-D 7](../03-vehicles/trucks/7.5t/alpin-ed-7.md) €95'000 — mehr
  Reichweite (bis 313 km), aber höherer Kaufpreis und Verbrauch
  (64–68 kWh/100 km).
* **Anfängerbonus mitnehmen: +10 %** auf jede Auszahlung in den ersten
  7 Tagen — automatisch, in den Finanzprotokollen aufgeschlüsselt.
* **Geld verdienen — ohne Coins, ohne Deals.** Gib keine Coins aus und
  schließe keine [Deals](deals.md) ab. Wer echtes Geld
  ausgeben möchte: Coin-Pakete kaufen oder optional **PRO/PRO+**
  abonnieren ([Premium, Coins & Booster](../06-economy/premium.md)).
  Fokussiere dich auf lokale Fahrten in deinem Heimatland und den
  Nachbarländern und wähle Aufträge mit dem besten **€/km** (Auszahlung im
  Verhältnis zur Route-Distanz, siehe
  [Frachtbörse](freight-exchange.md)). Ziel: **€250'000 so
  schnell wie möglich** — das brauchst du für den 2. Depot-Stellplatz
  (nächster Punkt).
* **Up-Leveling: Depot erweitern.** Um das nächste Unternehmenslevel zu
  erreichen, muss das Depot erweitert werden — jeder zusätzliche
  Depot-Stellplatz erhöht dein Level direkt (z. B. kostet der 2.
  Stellplatz €250'000 und bringt dich auf Level 2). Details siehe
  [Depot & Halle](../05-fleet/depot-hall.md).

!!! info "Bekannter Bug: Halle"
    Ein in der Halle eingelagerter LKW sieht aktuell keine Aufträge —
    siehe [Frachtbörse](freight-exchange.md).

## Level 2: 4 aktive LKW & das Fahrer-System

* **Level 2 erreichen:** Depot auf den **4. Stellplatz** ausbauen (€250'000)
  — bringt dich auf Level 2 mit **4 gleichzeitig aktiven LKW** (Details
  siehe [Depot & Halle](../05-fleet/depot-hall.md)). Alle 4 Plätze sofort mit
  günstigen 7,5-t-LKW besetzen (z. B. Kanto Sprint E, €65'000).
* **Neu ab Level 2: Fahrer** (ab dem 4. Stellplatz). Der erste ist gratis,
  jeder weitere kostet 25 % mehr als der Vorgänger (€25'000 / €31'300 /
  €39'100 …). **Nur so viele Fahrer wie Stellplätze** — auf Level 2 sind das
  4: Nie fahren mehr LKW gleichzeitig, als du Stellplätze hast, und ein
  Fahrer verdient nur, während er fährt.
* **Wen einstellen:** Im Fahrermarkt (neuer Fahrer pro Stunde, Angebot
  jeweils 24 h) auf **Neigungen in `tonnage:7.5` / `cargo:standard` /
  Heimatland `country:de`** achten (Lernzeit halbiert, höheres Punkt-Limit)
  und auf **keine Abneigungen** dort (Zeit verdoppelt, Limit nur 3). Archetyp
  **Allrounder** bevorzugen (3 Neigungen, 0 Abneigungen). Hohe Startpunkte
  sind sofortiger Bonus — ein deutscher Fahrer startet mit 10 Punkten in
  `country:de` (= +10 % auf Lieferungen nach Deutschland, gratis).
* **Fahrer ausbilden: `cargo:standard`.** Jeder Auftrag wertet bis zu drei
  Qualifikationen (Tonnage, Warengruppe, Land) — 1 Punkt = +1 % auf den
  Grundpreis. Auf Level 2 triffst du mit
  **Standard** jeden einzelnen Auftrag und die Qualifikation
  bleibt auch nach dem 18-t-Umstieg gültig — daher alle frühen
  Ausbildungspunkte hier hinein (Punkt n kostet 2'000 € × n² und 0,5 h × n²;
  bei 7,5-t-Aufträgen à ~€300–600 rentieren sich nur die ersten 1–2
  Punkte). **Nur wenn die meisten Lieferungen nach Deutschland gehen:**
  stattdessen `country:de` — startet bei 10 Punkten (+10 %), ausbaubar bis
  20 Punkte (+20 %). Auf `tonnage:7.5` und Abneigungen keine Punkte
  verschwenden. Ohne Abo gibt es nur 1 Ausbildungsplatz — die Punkte laufen
  der Reihe nach. Jede Fahrt mit einem freien ausgebildeten Fahrer besetzen
  (sonst fährt der Standardfahrer, der nichts bringt).
* **Aufträge nach €/h wählen, nicht nach €/km:** Maßgeblich ist
  `€/h = Auszahlung / geschätzte Gesamtstunden des
  Einsatzes` — Gesamtstunden = Leerfahrt + Fahrzeit (im Schnitt
  **~70 km/h Spielzeit**) + **30 Spiel-Minuten Be- und 30 Entladen** (flat,
  unabhängig von Fracht) + geplante Ladestopps. Kurze regionale Relationen
  schlagen deshalb lange Hauls pro Stunde, auch wenn deren €/km niedriger
  ist (siehe [Frachtbörse](freight-exchange.md)).
* **Lokal bleiben:** Aufträge, die in der Stadt des LKW starten, haben keine
  Leerfahrt und sind damit fast immer die beste Wahl; Städte mit dem höchsten
  lokalen €/h lohnen gezieltes Hinbewegen (Details siehe
  [Routing & Laden](routing-charging.md)).
* **Keine Deals auf Level 2:** Jeder Handschlag kostet **5 Coins (★)** —
  die Coins brauchst du für Wichtigeres (z. B. die 18-t-Freischaltung), das
  Geld für den nächsten Stellplatz. Erst ab späteren Leveln lohnt sich das
  Verhandeln (Details siehe [Deals](deals.md)).
* **Ladestopps einpreisen:** Jeder Ladestopp kostet ca. **€50** und
  erhebliche Zeit; der Routenplaner setzt zwingende Stopps automatisch.
  Ladestopps und deren Kosten gehören in die €/h-Kalkulation. Belegte
  Ladesäulen (alle Stecker belegt) erzeugen Wartezeiten — die Route steuert
  dann die nächste freie Station an.
* **Coins aus Tageszielen sparen** statt früh auszugeben: Die
  [Tagesziele](the-daily-goals.md) zahlen ★ — das ist die Coin-Quelle für
  die erste Tonnage-Freischaltung (**18 t für ★1'000**, siehe
  [Flotten-Freischaltungen](../05-fleet/fleet-unlocks.md)), die mehr und
  besser zahlende Aufträge in die Börse bringt.
* Für PRO+-Abonnenten: Parallel mit der [Tour-Queue](tour-queue.md) die Kette
  pro LKW füllen, sobald der LKW ohnehin unterwegs ist.
* **Nächstes Ziel:** 5. Stellplatz (Level 3, €500'000) — die €-Kosten
  verdoppeln sich je Stellplatz, siehe
  [Depot & Halle](../05-fleet/depot-hall.md).

!!! info "€/h selbst rechnen — Rechenbeispiel"
    €/h ist in der Börse **kein** wählbarer Filter- oder Sortierwert.
    Schnelle Überschlagsrechnung pro Auftrag:

    `€/h ≈ Auszahlung ÷ (km ÷ 70 + 1 + Ladezeit)`

    (km = Strecke + Leerfahrt; +1 = 1 Spielstunde Be- und Entladen;
    Ladezeit nur bei eingeplanten Ladestopps; 70 km/h = Ø-Spielgeschwindigkeit.)

    **Beispiel** (LKW steht in der Stadt, keine Leerfahrt):

    * Auftrag A: 100 km, 450 € → 100 ÷ 70 ≈ 1,4 h + 1 h = 2,4 h →
      450 ÷ 2,4 ≈ **185 €/h** (4,50 €/km)
    * Auftrag B: 250 km, 1'000 € → 250 ÷ 70 ≈ 3,6 h + 1 h = 4,6 h →
      1'000 ÷ 4,6 ≈ **219 €/h** (4,00 €/km)

    B hat den schlechteren €/km, aber den besseren €/h — B nehmen.
    (Die Spielzeit läuft 20× schneller als Echtzeit:
    1 Spielstunde ≈ 3 echte Minuten.)

## Level 3

_Noch in Arbeit — folgt später._

## Level 4

_Noch in Arbeit — folgt später._

## Level 5

_Noch in Arbeit — folgt später._

## Level 6

_Noch in Arbeit — folgt später._

## Level 7

_Noch in Arbeit — folgt später._

## Level 8

_Noch in Arbeit — folgt später._

## Level 9

_Noch in Arbeit — folgt später._

## Level 10

_Noch in Arbeit — folgt später._

---

Referenz: [Tagesziele](the-daily-goals.md) ·
[Release-Protokoll](../08-references/changelog.md) (was wann kam).
