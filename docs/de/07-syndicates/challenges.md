# Wöchentliche Herausforderungen & Ligen

Jede Woche erhalten Syndikate **vier verschiedene wöchentliche
Herausforderungen**, die verschiedene operative Aspekte der kombinierten
Flotten testen:

1. **Strom geladen**: Gesamt-Kilowattstunden, die über alle Bündnis-E-LKWs
   geladen werden.

2. **Gesamteinnahmen** (*Umsatz*): Kombinierte Bruttoeinnahmen in € aus
   abgeschlossenen Frachtaufträgen.

3. **Zurückgelegte Strecke** (*Kilometer*): Gesamtdistanz in km über
   europäische Straßennetze.

4. **Aufträge geliefert** (*Aufträge*): Volumen erfolgreich abgeschlossener
   Lieferverträge.

## Dynamische Flotten-Skalierung

```
Ziel = Basiswert pro LKW × Gesamt-Syndikat-LKW-Anzahl × Liga-Multiplikator
```

So erhält ein junges Syndikat mit 2 Spielern à 3 LKWs machbare Ziele im
Verhältnis zu einem vollen 10-Unternehmens-Bündnis mit 12-LKW-Flotten.

## Punkteberechnung: Ranglisten vs. Liga-Aufstieg

* **Zielprozent**: 100 % eines Ziels = 100 Punkte.
* **Übererfüllung (globale Ranglisten)**: Punkte sammeln sich über 100 %
  hinaus ohne Obergrenze (z. B. 430 % = 430 Punkte). Die Wochenpunktzahl ist
  die Summe aller vier ungekappten Prozentwerte.
* **Gekappte Aufstiegspunkte**: Für die Ligaberechnung wird jede
  Challenge auf 100 % gekappt — so dominiert nicht reines Fahrzeugvolumen.
* **Abrechnung am Wochenende**: Für Auf- und Abstieg zählt die **schwächste
  der vier Challenges**.

## Zählung der LKW für die Wochenaufgaben

Weder [Depot-Slots](../05-fleet/depot-hall.md) noch LKW in der
[Halle](../05-fleet/depot-hall.md) zählen. Gezählt werden nur einsatzbereite
LKW (bereit, fahrend oder ladend); eingelagerte und auf dem
[Marktplatz](../05-fleet/marketplace.md) inserierte LKW zählen nicht.

* **Höchster Stand der Woche** zählt (z. B. 10 LKW am Montag, 3 am Mittwoch
  eingelagert → diese Woche zählt 10).
* **Neu beigetretene Mitglieder** zählen ihre LKW nur anteilig für die
  restlichen Tage der Woche.
* **Startzeitpunkt**: Die Tagesaufgabe beginnt um Mitternacht (Ortszeit), die
  Wochenaufgabe um 0 Uhr UTC (1 Uhr nachts). Die ersten Stunden nach
  Mitternacht fließen daher nicht in die Wochenaufgabe ein — verloren geht
  nichts, gezählt wird ab einem anderen Startpunkt.

* **Seit 0.22.418**: Je Spieler zählen maximal so viele LKW wie Einsatzplätze
  (0.22: [Außendepots](../05-fleet/depot-hall.md#4-auendepots-seit-022)).
  LKWs im Außendepot zählen nur, wenn sie tatsächlich fahren können —
  rückwirkend ab der laufenden Woche.

## Podium-Wertung ab der Woche vom 2026-11-30

Ab dem **Montag, 2026-11-30** werden die Prozente mit der Liga gewichtet und
Übererfüllung über 100 % zählt gedämpft („viermal gut schlägt einmal extrem").
Ziele, Challenge-Belohnungen, Podiumspreise, Prestige sowie Auf- und Abstieg
bleiben gleich; die laufende Woche wird noch nach der bisherigen Wertung
abgerechnet.

## Die 17 Aufstiegsligen

* **Wöchentliche Abrechnung** am Ende jedes Zyklus.
* **Aufstieg & Abstieg**: Beste Syndikate steigen auf, schwächere tragen
  Abstiegsrisiko.
* **Liga-Multiplikatoren**: Höhere Ligen haben steilere Ziele, aber auch
  bessere wöchentliche Prestige-Boni, Barausschüttungen und Coin-Belohnungen.

---

Zurück zur [Syndikats-Übersicht](index.md) · [Rollen](roles.md) ·
[Tour durch Europa](tour-through-europe.md).
