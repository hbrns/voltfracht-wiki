# Fahrzeugklassen & Spezifikationen

VoltFracht bietet fünf verschiedene Elektro-LKW-Klassen, die jeweils für
spezifische Logistikrollen in europäischen Transportnetzwerken konzipiert sind.
Alle Fahrzeuge operieren autonom, sobald sie entsandt werden. Die Routenplanung,
[Ladestopps](../mechanics/routing-charging.md) und Lieferausführung werden automatisch abgewickelt.

---

## Übersicht der Fahrzeugklassen

| Klasse | Bruttogewicht | Ideale Rolle | Hinweise |
| :--- | :--- | :--- | :--- |
| **7,5 t** | 7,5 Tonnen | Leichte Distribution | Städtische Auslieferung & regionale Starterfahrten |
| **18 t** | 18 Tonnen | Mittlerer Transport | Regionale Distribution & Eventtransport |
| **26 t** | 26 Tonnen | Schwerer Starraufbau | Innerstädtische Logistik & mittlerer Transport |
| **40 t** | 40 Tonnen | Sattelzug | Langstrecken-Grenzüberschreitende Logistik |
| **44 t** | 44 Tonnen | Schwerer Sattelzug | Langstrecken-Grenzüberschreitender Schwertransport |

---

## Klassenspezifische Eigenschaften

### 7,5 t – Leichte Distribution

* **Primärer Einsatz**: Ideal für neue Disponenten und städtische Operationen
* **Vorteile**: Niedrigere Anschaffungskosten, bessere Energieeffizienz pro Tonne
* **Am besten für**: Lokale Lieferungen, kurze regionale Routen
* **Freischaltung**: Ab Start mit Standard-Frachtlizenzen verfügbar

### 18 t – Mittlerer Transport

* **Primärer Einsatz**: Regionaler Transport und Event-spezifische Fracht
* **Vorteile**: Ausgewogenes Verhältnis von Kapazität und Betriebskosten
* **Am besten für**: Innerstädtische Routen, Event-Fracht (z. B. Kürbisse während Halloween)
* **Freischaltung**: Erfordert Tonnage-Klassen-Upgrade

### 26 t – Schwerer Starraufbau

* **Primärer Einsatz**: Zwischenstädtischer Transport
* **Vorteile**: Höhere Nutzlastkapazität für mittlere Distanzen
* **Am besten für**: Stadt-zu-Stadt-Logistik, mittlere Distanzfahrten
* **Freischaltung**: Erfordert Tonnage-Klassen-Upgrade

### 40 t – Sattelzug

* **Primärer Einsatz**: Langstrecken-Grenzüberschreitender Transport
* **Vorteile**: Hohe Frachtvolumina für internationale Routen
* **Hinweis**: Bei Kürbis-Fracht während Halloween-Special erhält er dieselbe
  18 t-Auszahlung (kein Vorteil gegenüber kleineren Klassen)
* **Freischaltung**: Erfordert Tonnage-Klassen-Upgrade

### 44 t – Schwerer Sattelzug

* **Primärer Einsatz**: Maximale Kapazität für Langstrecken-Transport
* **Vorteile**: Größte Nutzlast für grenzüberschreitenden Schwertransport
* **Am besten für**: Schwerlastlogistik, maximale Einnahmen bei Langstrecken
* **Hinweis**: Bei Kürbis-Fracht während Halloween-Special erhält er dieselbe
  18 t-Auszahlung (kein Vorteil gegenüber kleineren Klassen)
* **Freischaltung**: Erfordert Tonnage-Klassen-Upgrade

---

## Leistungsfaktoren für alle Fahrzeugklassen

Alle LKW-Klassen werden von denselben Kern-Leistungsvariablen beeinflusst:

* **Nutzlastgewicht**: Schwere Fracht erhöht den Energieverbrauch pro km
* **Topografie**: [SRTM-Höhendaten](../getting-started/real-world-data.md) beeinflussen den Akku-Verbrauch bei Steigungen
  und die Energierückgewinnung bei Gefällen. Die Steigung wird nicht punktuell gemessen, sondern als **Mittelwert über 4 km**
  (Anzeige bis 12 %); die Höhenmeter werden über diese 4 km verteilt — der Gesamtenergieverbrauch bleibt dadurch unverändert.
* **Wetter**: Temperaturzyklen beeinflussen die Batterieeffizienz und den
  HVAC-Stromverbrauch
* **Ladeinfrastruktur**: Steckerverfügbarkeit und Warteschlangen beeinflussen
  die Routendauer
* **Energiekosten**: ENTSO-E-Spotpreise variieren je nach Land und beeinflussen
  die Margen
* **Geschwindigkeitsanzeige**: Die App zeigt die **Durchschnittsgeschwindigkeit**
  an, nicht die Höchstgeschwindigkeit — rein kosmetisch, da Dauer und Verbrauch
  bereits exakt berechnet werden.

---

Limitierte Fahrzeuge:
[Sonderveranstaltungen & Limitierte Fahrzeuge](./special-events.md).
