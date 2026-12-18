# Fahrzeuge & LKW-Klassen

VoltFracht bietet fünf verschiedene Elektro-LKW-Klassen, die jeweils
für spezifische Logistikrollen im europäischen Transportnetzwerk konzipiert
sind. Alle Fahrzeuge fahren autonom, sobald sie entsandt werden — Routenplanung,
[Ladestopps](../02-mechanics/routing-charging.md) und Lieferung laufen
automatisch.

---

## Übersicht der Fahrzeugklassen

- [7,5 t](trucks/7.5t/index.md) — Leichte Distribution — Städtische
  Auslieferung & regionale Starterfahrten
- [18 t](trucks/18t/index.md) — Mittlerer Transport — Regionale Distribution &
  Eventtransport
- [26 t](trucks/26t/index.md) — Schwerer Starraufbau — Innerstädtische Logistik
  & mittlerer Transport
- [40 t](trucks/40t/index.md) — Sattelzug — Langstrecken-grenzüberschreitende
  Logistik
- [44 t](trucks/44t/index.md) — Schwerer Sattelzug —
  Langstrecken-grenzüberschreitender Schwertransport
- [120 t](trucks/120t/index.md) — Schwertransport (seit 0.22) — Zugmaschine mit
  zwei Begleitfahrzeugen, langsamer, aber besser bezahlt

Alle Fahrzeuge mit Spezifikationen und Bildern:
[LKW-Übersicht](trucks/index.md).

Sonderveranstaltungen und Event-Fahrzeuge: [Events](../04-events/index.md).

---

## Leistungsfaktoren für alle Fahrzeugklassen

Alle LKW-Klassen werden von denselben Kern-Leistungsvariablen beeinflusst:

* **Nutzlastgewicht**: Schwere Fracht erhöht den Energieverbrauch pro km
* **Topografie**: [SRTM-Höhendaten](../01-getting-started/real-world-data.md)
  beeinflussen den Akku-Verbrauch bei Steigungen und die Energierückgewinnung
  bei Gefällen. Die Steigung wird als **Mittelwert über 4 km** gemessen
  (Anzeige bis 12 %); die Höhenmeter werden über diese 4 km verteilt — der
  Gesamtenergieverbrauch bleibt dadurch unverändert.
* **Wetter**: Temperaturzyklen beeinflussen die Batterieeffizienz und den
  HVAC-Stromverbrauch
* **Ladeinfrastruktur**: Steckerverfügbarkeit und Warteschlangen beeinflussen
  die Routendauer
* **Energiekosten**: ENTSO-E-Spotpreise variieren je nach Land und
  beeinflussen die Margen
* **Geschwindigkeitsanzeige**: Die App zeigt die
  **Durchschnittsgeschwindigkeit**
  an, nicht die Höchstgeschwindigkeit — rein kosmetisch, da Dauer und Verbrauch
  bereits exakt berechnet werden.
