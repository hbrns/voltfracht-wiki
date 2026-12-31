# Frachtenbörse & Frachtsysteme

Die **Aufträge**-Frachtenbörse ist der zentrale Marktplatz, auf dem
Disponenten Logistikverträge in ganz Europa bewerten und annehmen.

---

## Auftragsmechanik & Verfügbarkeit

Jeder auf der Börse gelistete Vertrag zeigt Nutzlastanforderungen,
Frachttyp, Abfahrt, Ziel, Entfernung und finanzielle Erträge.

* **Unabhängige Auftragslisten**: Seit Update 0.17 wird ein Auftrag nach
  Annahme nur noch aus der eigenen Börsenansicht entfernt, wodurch das
  "Wegschnappen" von Aufträgen durch andere verhindert wird.

* **Anfängerauszahlungsbonus**: Neue Unternehmen erhalten einen +10 %-Bonus
  auf die Basissätze für ihre ersten 7 Tage.

* **PRO-Mitgliedervorteile**: Aktive [PRO](../06-economy/premium.md)-Abonnenten
  erhalten einen
  +25 %-Punktebonus für abgeschlossene Fahrten.

* **Verfügbarkeitsanzeige**: Der Balken am unteren Rand eines Auftrags zeigt,
  wie lange dieser noch verfügbar bleibt; Preis, Coins und Boni stehen rechts.
  Ein 7,5-t-Auftrag bleibt 4–8 Spielstunden (12–24 Minuten echt), schwerere
  8–16 Spielstunden (24–48 Minuten echt); der Pool erneuert sich etwa alle
  halbe Stunde.

* **Aktionswaren**: Event-Fracht (z. B.
  [Halloween-Kürbisse](../04-events/index.md)) ist während der
  laufenden Aktion ohne Freischaltung fahrbar.

* **Auftragspool**: Der serverseitige Pool umfasst 3'500 Aufträge (zuvor
  3'000), damit auch kleinere Speditionen genug Auswahl haben.

* **Syndikats-Touren**: Tägliche Syndikat-Touren erscheinen direkt im Reiter
  **Aufgaben → Syndikat** (alle 20 Etappen mit Freischalt-Hinweis) — sie
  müssen nicht in der Börse gesucht werden. Details siehe
  [Syndikate & Wöchentliche Herausforderungen](../07-syndicates/challenges.md).

### Bonus-Berechnungsweise

Deal-Prozente, Syndikatsbonus und Fahrerbonus rechnen jeweils auf den
**Grundpreis** des Auftrags (den Betrag, der in der Börse steht) und werden
nebeneinander addiert, nicht aufeinander aufgeschlagen. Ladekosten verkleinern
die Basis nicht.

**Beispiel:** Auftrag 10'000 € + Deal 20 % (2'000 €) + Syndikat 5 % (500 €) +
Fahrer 3 % (300 €) = **12'800 €**.

Ist der Booster **„doppelte Einnahmen"** aktiv, wird der Grundpreis verdoppelt
— die Boni rechnen aber weiterhin auf den ursprünglichen Grundpreis. Im Beleg
erscheint jeder Bonus als eigene Zeile.

---

## Die drei Auftragsfilter

Sichtbare Aufträge in deiner Frachtenbörse werden durch drei unabhängige
Filterkriterien gesteuert:

1. **Nutzlastkapazität**: Die [Tonnageklasse](../03-vehicles/index.md) deines LKWs
   muss zum Auftrag passen.

2. **Frachtgruppenlizenz**: Du musst über die Lizenz für den Frachttyp verfügen.
3. **Länderzugriff**: Sowohl Start als auch Ziel müssen in freigeschalteten
   Nationen liegen.

---

## Tonnage-Klassen

Fahrzeuge und Frachtverträge fallen in sechs primäre Gewichtsklassen:

**Klasse · Bruttogewicht · Ideale Einsatzrolle**

- **7,5 t** — Leichte Distribution — Städtische Auslieferung & regionale
  Starterfahrten

- **18 t** — Mittlerer Transport — Regionale Distribution & Eventtransport
- **26 t** — Schwerer Starraufbau — Innerstädtische Logistik & mittlerer
  Transport

- **40 t** — Sattelzug — Langstrecken-Grenzüberschreitende Logistik
- **44 t** — Schwerer Sattelzug — Langstrecken-Grenzüberschreitender
  Schwertransport

- **120 t** — Schwertransport (seit 0.22) — Zugmaschine mit zwei
  Begleitfahrzeugen, langsamer, aber besser bezahlt

---

## Frachtkategorien & Lizenzen

Das Freischalten zusätzlicher Frachtlizenzen ist der effektivste Weg, um die
Anzahl verfügbarer profitabler Aufträge zu erhöhen:

* **Standardfracht**: Standardmäßig für alle Startflotten freigeschaltet.
* **Container**: Containertransport.
* **Allgemeine Fracht**: Allgemeiner Frachttransport.
* **Gefahrgut**: Spezialisierter Gefahrguttransport.
* **Flüssigfracht**: Tankwagenlogistik für Flüssigfracht.
* **Maschinen**: Maschinentransport.
* **Kühlfracht**: Temperaturkontrollierter Transport.
* **Holz**: Spezialisierter Holztransport.
* **Saisonale & Event-Fracht**: Zeitlich begrenzte Fracht wie
  Halloween-Kürbisse.

---

## Auftragsgarantie pro Standort (Stand: November 2026)

Der Server prüft in jedem Takt, ob an jedem Standort eines aktiven Spielers
je Nutzlastklasse eine kurze und eine weite Tour liegt — ist die Börse nicht
voll, je zwei. Fehlt etwas, legt er sofort nach.

Eine leere Auftragsliste hat daher fast immer einen der drei Filter als
Ursache, nicht den allgemeinen Pool:

* Die Garantie gilt pro Stadt und Tonnageklasse, nicht pro Spieler. Stehen
  dort mehrere LKW anderer Spieler, teilen sie sich dieselben Aufträge.

* Ab 18 t zählt jede Warengruppe als „vorhanden", auch wenn du sie noch
  nicht freigeschaltet hast — die Garantie ist dann erfüllt, deine gefilterte
  Liste bleibt aber leer.

* Kurze Touren gehen in die vier nächsten Städte; die können im Ausland
  liegen und werden gefiltert, wenn das Land nicht freigeschaltet ist.

* Gewertet wird der Ort, an dem der LKW als Nächstes frei wird (Ziel der
  laufenden Fahrt oder Ende der Tourkette). Ein LKW an einer Ladesäule hat
  keinen Standort der zählt.

* Beispiel Dänemark: nur zwei Städte im Spiel; von Kopenhagen aus sind zwei
  der vier nächsten Nachbarn schwedisch — das Freischalten Schwedens öffnet
  also die halbe Nachbarschaft und damit die fehlende Rückfracht.

---

## Verteilung der Warengruppen (Stand: 2026-11-11)

| Warengruppe | Anteil 7,5 t | Anteil ab 18 t | Anteil über alle Aufträge |
| :--- | :--- | :--- | :--- |
| Standard | 100 % | 42 % | 62,3 % |
| Stückgut | 0 % | 16 % | 10,4 % |
| Holz | 0 % | 9 % | 5,9 % |
| Container | 0 % | 8 % | 5,2 % |
| Kühlgut | 0 % | 8 % | 5,2 % |
| Flüssig | 0 % | 6 % | 3,9 % |
| Maschinen | 0 % | 6 % | 3,9 % |
| Gefahrgut | 0 % | 5 % | 3,3 % |

In der 7,5-t-Klasse gibt es nur Standardfracht, daher weichen die
Prozentsätze „über alle Aufträge" dort ab.

---

## Vergütung pro Warengruppe (Stand: Mitte November 2026)

Basissatz pro Tonnenkilometer und Coin-Multiplikator je Warengruppe:

| Warengruppe | Fahrzeugtyp | Basissatz | Coins |
| :--- | :--- | :--- | :--- |
| Standard | 7,5 t (Einstiegsfahrzeug) | 0,52 €/t-km | ×1,0 (Basis) |
| Gefahrgut | — | 1,05 €/t-km | ×1,8 |
| Schwertransport | 120-t-Zug | ≈ 1,52 €/t-km (2,4 × 44 t) | ×1,6 |
| Maschinen | Tieflader | 0,88 €/t-km | ×1,6 |
| Flüssig | Tanker | 0,85 €/t-km | ×1,5 |
| Kühlgut | Kühlkoffer | 0,78 €/t-km | ×1,4 |
| Container | — | 0,64 €/t-km | ×1,2 |
| Schüttgut (ab 0.23) | Kipper | 0,62 €/t-km | ×1,25 |
| Holz | — | 0,60 €/t-km | ×1,3 |
| Stückgut | Koffer | 0,58 €/t-km | ×1,1 |

*Quelle: Entwickler-Post vom 2026-11-28,
  #💡-tipps-und-tricks,
  [Discord](https://discord.com/channels/1544449529728860241/1554384402182705222/1570169413213098135).*  
*Schwertransport und Schüttgut (ab 0.23): Entwickler, 2026-12-31.
  Schwertransport zahlt das 2,4-Fache eines typischen 44-t-Auftrags derselben
  Strecke (häufigkeitsgewichteter Warengruppen-Schnitt ≈ 0,635 €/t-km), also
  ≈ 1,52 €/t-km; die Begleitkosten (6 €/km) gehen als eigene Zeile ab.*

---

## Börsen-Suche & Filterwerkzeuge

Disponenten können die Auftragssuche mit integrierten Filterwerkzeugen
verfeinern:

* **Mehrfachauswahl-Tonnage**: Filtere Aufträge nach exakter Fahrzeugklasse.
* **Mehrfachauswahl-Frachtgruppenfilter**: Zeige mehrere freigeschaltete
  Frachttypen an.

* **Standortnähe**: Zeige Aufträge in der Nähe deines LKWs an.
* **Entfernung**: Sortiere Aufträge nach Entfernung zwischen Start und Ziel.
* **Ertrags-Rendite-Sortierung**: Sortiere Aufträge nach Auszahlungssumme.

---

## LKW-Auswahl in der Börse (Stand 0.22.410, 2026-12-16)

Die Regeln, nach denen die Börse die Auftragsliste aufbaut und LKW zuweist
(vom Entwickler konsolidiert, Stand 0.22.410):

### A. Woran die Liste hängt

* **R1 – Eine Auswahl oder alle.** Die Liste gilt entweder für **einen**
  ausgewählten LKW oder, ohne Auswahl, für alle freien LKW. Es gibt nur eine
  Auswahl; die zuletzt getroffene gilt.

* **R2 – Wie ein LKW ausgewählt wird.** Über den LKW-Wähler im Auftrag, über
  „Passende Aufträge finden" in der Flotte, über die Karte oder über ein
  Kettenziel im LKW-Fenster. Jeder LKW lässt sich wählen, auch einer, der
  nicht passt.

* **R3 – Die Auswahl steht als Filter.** Ein ausgewählter LKW erscheint als
  Filter in der Filterzeile, ganz vorn direkt nach „Passend|Alle", z. B.
  „#6 Helion Mega 900 ×"; bei einer Kette „#6 … · ab München".

* **R4 – Wann die Auswahl endet.** Ein Wechsel anderer Filter lässt die
  Auswahl stehen. Sie endet mit dem × am Filter, mit „Filter aufheben", beim
  Losschicken genau dieses LKW oder wenn er nicht mehr wählbar ist, etwa weil
  seine Kette voll ist.

* **R5 – Mit Auswahl.** „Passend" heißt: Diesen Auftrag kann er tragen.
  „Nähe" zählt ab seinem Standort oder, wenn er eine Kette hat, ab dem Ende
  seiner Kette. „Nur mein Standort" heißt: sein Ort bzw. das Kettenende.

* **R6 – Ohne Auswahl.** „Passend" und „Nur mein Standort" werden zusammen
  und je LKW geprüft. Ein Auftrag erscheint, wenn dort ein freier LKW ohne
  Kette steht, der ihn tragen kann. Mit PRO+ zählt auch ein LKW, dessen Kette
  dort endet und der noch einen freien Kettenplatz hat. Bei „Alle" statt
  „Passend" reicht irgendein freier LKW am Ort. „Nähe" zählt je Auftrag ab
  dem nächsten passenden freien LKW.

* **LKW in der Halle:** Ein in der [Halle](../05-fleet/depot-hall.md)
  eingelagerter LKW sieht keine Aufträge — erst nachdem er ausgefahren ist,
  werden Aufträge an seinem aktuellen Standort angezeigt.
  *(Bekannter Bug, Stand App 0.22.433 vom 2026-12-19: von Spielern gemeldet
  ([Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1583782210132246528)),
  Entwickler: „So wie es gerade ist, war es jedenfalls auch nicht gewollt“ —
  Balancing-Fix angekündigt
  ([Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1583793452460806179),
  2026-12-19, 10:29 Uhr UTC).)*

* **Ausnahme 120 t (Schwertransport, seit Update 2026-12-20):** Die Börse zeigt
  Schwertransporte mit 120 t auch dann an, wenn der Schwerlastzug in der Halle
  steht oder woanders ist (Entwickler: „Danke für den Anstoß!“
  [Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1585233973779501150),
  2026-12-23).

### B. Welcher LKW fährt

* **R7 – Keine Vorauswahl.** Ohne Antippen wählt die App weder einen LKW
  noch einen Auftrag. Auch beim Wechsel des LKW wird kein Auftrag
  vorausgewählt; die Liste passt sich nur an.

* **R8 – Ohne Auswahl fährt der LKW, der auf der Karte steht.** Jede
  Auftragskarte nennt ihren LKW, z. B. „#4 Göteborg · ~310 km" oder
  „LKW vor Ort". Wer die Karte antippt, bekommt genau diesen LKW. Passt
  irgendwo ein freier LKW, nennt die Karte ihn. „#n · Kettenende Stadt" steht
  nur, wenn kein freier LKW passt.

* **R9 – Mit Auswahl fährt immer dieser LKW.** Eine Ersatzwahl gibt es
  nicht. Wird im LKW-Fenster ein anderer LKW gewählt, ist er die neue
  Auswahl. Passt der markierte Auftrag nicht zu ihm, wird der Auftrag
  abgewählt. Die Liste springt dabei nicht.

* **R10 – Kettenziele wählt die Börse nie selbst.** Nennt eine Karte ein
  Kettenende, wählt das Antippen keinen LKW. Der Knopf zeigt dann
  „LKW wählen".

* **R11 – Der Knopf nennt den Grund.** Mögliche Texte: „Alle Einsatzplätze
  unterwegs", „Kein passender LKW frei", „Kein freier LKW", „LKW zu klein".

### C. Filter, Sortierung und Fahrer

* **R12 – Filter aufheben.** „Filter aufheben" setzt alles zurück: alle
  Filter, die LKW-Auswahl und „Passend" auf „Alle".

* **R13 – Standardfahrer.** Jeder Auftrag und jeder Kettenplatz beginnt mit
  dem Standardfahrer.

* **R14 – Sortierung.** Sortiert werden kann nach Verdienst, Nähe, Distanz und
  €/km, jeweils auf- oder absteigend. €/km ist genau die Zahl auf der Karte,
  mit Syndikats-, Deal- und Starterbonus. „Verdienst“ rechnet dagegen (Stand
  2026-12-29) nur Lohn − Begleitkosten, ohne Boni — ab 0.23 Lohn + Bonus −
  Begleitkosten wie €/km (Entwickler,
  [Discord](https://discord.com/channels/1544449529728860241/1587557879479795963/1587577576803672115)).
  Etappen einer Tour bleiben immer oben. Auf schmalen Handys lässt sich die
  Filterzeile waagerecht wischen; „€/km" liegt dann rechts.

* **R15 – Grüne Zeile auf der Karte.** Die grüne Zeile mit dem Bezugs-LKW
  steht nur da, wenn kein LKW ausgewählt ist.
