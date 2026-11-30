# Syndikate & Wöchentliche Herausforderungen

In **VoltFracht** können Disponenten ihre operativen Ressourcen durch das
Bilden oder Beitreten eines **Syndikats** (*Syndikat*) bündeln. Syndikate
ermöglichen es bis zu 10 unabhängigen Speditionsunternehmen, Flottenoperationen
zu koordinieren, gemeinsame wöchentliche Herausforderungen zu meistern,
gemeinsame Bündnisschatzkammern zu verwalten und in 17 Aufstiegsligen
anzutreten.

---

## 1. Bündnisstruktur & Mitgliederrollen

Jedes Syndikat funktioniert als ein Bündnis unabhängiger Transportunternehmen,
die bei gemeinsamen Meilensteinen und Ranglistenplatzierungen zusammenarbeiten.

### Bündniskapazität

* **10-Unternehmens-Limit**: Jedes Syndikat kann maximal **10
  Speditionsunternehmen** aufnehmen.
* **Öffentliches Verzeichnis & Anträge**: Offene Syndikate sind im
  globalen Verzeichnis gelistet. Disponenten können Syndikatsstatistiken,
  Gesamtflottengröße und Mitgliederprofile vor dem Beitritt prüfen.

### Verwaltungsrollen

| Rolle | Bezeichnung im Spiel | Kernaufgaben |
| :--- | :--- | :--- |
| **Leiter** | *Leitung* | Verwaltet Mitgliedereinladungen, genehmigt Anträge, zieht ausstehende Einladungen zurück und konfiguriert Bündniseinstellungen. |
| **Schatzmeister** | *Kassenwart* | Überwacht gemeinsame Bündnissparziele (*Sparziele*), verwaltet Gemeinschaftskassen und verfolgt Mitgliederbeiträge. |
| **Mitglied** | *Mitglied* | Trägt mit Flottenkilometern, abgeschlossenen Aufträgen und Einnahmen zu wöchentlichen Herausforderungen und gemeinsamen Sparzielen bei. |

---

## 2. Wöchentliche Herausforderungen & Punkteberechnung

Jede Woche erhalten Syndikate **vier verschiedene wöchentliche
Herausforderungen**, die verschiedene operative Aspekte ihrer kombinierten
Flotten testen:

1. **Strom geladen** (*Strom geladen*): Gesamt-Kilowattstunden, die über alle
   Bündnis-E-LKWs geladen werden.
2. **Gesamteinnahmen** (*Umsatz*): Kombinierte Bruttoeinnahmen in virtuellen
   Euro (€), die durch abgeschlossene Frachtaufträge generiert werden.
3. **Zurückgelegte Strecke** (*Kilometer*): Gesamtdistanz in Kilometern, die
   über europäische Straßennetze gefahren wird.
4. **Aufträge geliefert** (*Aufträge*): Gesamtvolumen erfolgreich
   abgeschlossener Lieferverträge.

### Dynamische Flotten-Skalierung

Um fairen Wettbewerb zwischen kleinen Startups und etablierten Flotten zu
gewährleisten, skalieren wöchentliche Zielvorgaben dynamisch nach folgender
Formel:

```
Ziel = Basiswert pro LKW × Gesamt-Syndikat-LKW-Anzahl × Liga-Multiplikator
```

Dieser Skalierungsmechanismus stellt sicher, dass ein junges Syndikat mit
2 Spielern, die jeweils 3 LKWs betreiben, machbare Ziele im Verhältnis zu
einem vollen 10-Unternehmens-Bündnis mit vollbesetzten 12-LKW-Flotten erhält.

### Punkteberechnung: Ranglisten vs. Liga-Aufstieg

* **Zielprozent**: 100 % eines Herausforderungsziels ergeben 100 Punkte.
* **Übererfüllung (Globale Ranglisten)**: Punkte sammeln sich über 100 %
  hinaus ohne Obergrenze (z. B. 430 % eines Stromziels ergeben 430 Punkte).
  Die Gesamt-Wochenpunktzahl ist die Summe aller vier ungekappten Prozentwerte.
* **Gekappte Aufstiegspunkte (Liga-Platzierung)**: Für die Ligaberechnung
  wird jede Herausforderungspunktezahl auf 100 % gekappt. Dies verhindert,
  dass massive Bündnisse durch reines Fahrzeugvolumen die Aufstiegsplätze
  dominieren und hält den Liga-Wettbewerb fair.
* **Abrechnung am Wochenende**: Die Liga wird am Wochenende abgerechnet. Für
  Auf- und Abstieg zählt die **schwächste eurer vier Challenges**; der
  Fortschrittsbalken zeigt den Stand der laufenden Woche.

### Zählung der LKW für die Wochenaufgaben

Für die Wochenaufgaben zählen weder [Depot-Slots](../fleet/depot-hall.md) noch LKW in der [Halle](../fleet/depot-hall.md). Gezählt
werden nur die LKW, die du einsetzen kannst — alle, die bereit sind, fahren
oder laden. Eingelagerte LKW in der [Halle](../fleet/depot-hall.md) und LKW, die auf dem [Marktplatz](../fleet/marketplace.md)
inseriert sind, zählen nicht mit; leere Slots ebenfalls nicht.

* **Höchster Stand der Woche**: Gezählt wird der höchste Stand der Woche
  (z. B. 10 LKW am Montag, davon 3 am Mittwoch eingelagert → diese Woche
  zählt 10). So kann niemand kurz vor Schluss durch Einlagern das Ziel
  überschreiten.
* **Neu ins Syndikat mitten in der Woche**: Neue Mitglieder zählen ihre LKW
  nur anteilig für die restlichen Tage der Woche.

### Podium-Wertung ab der Woche vom 30.11.2026

Ab der Woche, die am **Montag, 30.11.2026** beginnt, wird das Podium fairer
gestaltet: Die Prozente werden mit der Liga gewichtet (höhere Ligen haben
härtere Ziele und können trotzdem ums Podium mitspielen), und Übererfüllung
über 100 % hinaus zählt gedämpft — bis 100 % zählt jedes Prozent voll, darüber
jedes weitere etwas weniger ("viermal gut schlägt einmal extrem"). Ziele,
Challenge-Belohnungen, Podiumspreise, Prestige sowie Auf- und Abstieg bleiben
gleich; die laufende Woche wird noch nach der bisherigen Wertung abgerechnet.

---

## 3. Die 17 Aufstiegsligen

Syndikate treten in einem strukturierten Ligasystem mit **17 Aufstiegs- und
Abstiegsligen** gegeneinander an.

* **Wöchentliche Abrechnung**: Liga-Platzierungen werden am Ende jedes
  wöchentlichen Zyklus bewertet.
* **Aufstieg & Abstieg**: Beste Syndikate jeder Liga steigen in die nächsthöhere
  Stufe auf, während niedriger platzierte Bündnisse Abstiegsrisiko tragen.
* **Liga-Multiplikatoren**: Höhere Ligen bieten steilere Zielmultiplikatoren,
  aber auch verbesserte wöchentliche Prestige-Boni, Barausschüttungen und
  Coin-Belohnungen für alle teilnehmenden Mitglieder.

---

## 4. Gemeinsame Sparziele & Bündnisschatzkammer (*Sparziele*)

Zusätzlich zu wettbewerbsorientierten wöchentlichen Herausforderungen können
Syndikate gemeinsame finanzielle Sparziele (*Sparziele*) einrichten:

* **Gemeinsame Beiträge**: Mitglieder können virtuelles Kapital in die
  Syndikatskasse in einer einzigen Transaktion (*Spenden in einem Rutsch*)
  einzahlen.
* **Gestaffelte Belohnungsverteilung**: Wenn ein Sparziel erreicht wird,
  werden Belohnungen (inkl. Barzahlung, Coins und Prestige-Punkte) an alle
  beitragenden Mitglieder proportional zu ihrem Anteil der Gesamtspenden
  (*Spendenanteil*) verteilt.
* **Erweiterte Schatzkammer-Kapazität**: Aktualisierte Syndikat-Funktionen
  unterstützen erweiterte Spendenobergrenzen und Echtzeit-Push-Benachrichtigungen,
  wenn Sparmeilensteine freigeschaltet oder erreicht werden.

---

## 5. Prestige — Dauerhafte Bündnis-Auszeichnung

Prestige ist die **dauerhafte** Auszeichnung eures Syndikats — anders als die
Liga, die jede Woche neu entschieden wird.

* **XP-Quellen**: Am Wochenende aus Wochen-Score und Podium, täglich aus den
  Belohnungsstufen der [Tour durch Europa](./tour-through-europe.md).
* **Stufenaufstieg**: Die Stufe steigt, sobald die XP reichen — auch mitten in
  der Woche, ohne auf das Wochenende zu warten.
* **Bonus pro Stufe**: Jede Stufe bringt allen Mitgliedern dauerhaft mehr
  Auftrags-Coins und einen weiteren Punkt für die Allianzboni.

---

## 6. Tagesziele & Streak (solo)

Neben den wöchentlichen Syndikats-Challenges gibt es **drei Tagesziele**
(Aufträge, Kilometer, geladene kWh):

* Jedes abgeschlossene Ziel zahlt Coins; alle drei zusammen ergeben einen
  Tagesbonus.
* Der Tag endet um Mitternacht in **deiner lokalen Zeitzone**.
* Nicht abgeholte Ziele werden beim nächsten Login nachgezahlt — bis zu
  sieben Tage rückwirkend. Der Tagesbonus wird nur gezahlt, wenn alle drei
  Ziele des Tages erfüllt wurden.
* Der Login-Streak erhöht die Tagesbelohnung, solange du keinen Tag auslässt.
* **Dynamische Zielanpassung**: Die Tagesziele orientieren sich an deiner
  Leistung der letzten sieben Fahrtage, liegen etwas darunter und können pro
  Tag um höchstens etwa ein Drittel steigen. Pausen allein senken das Ziel
  nicht — nur Tage mit Fahrten zählen.

---

## 7. Spendenauszahlung, Allianzboni & Aktivitätsprotokoll

* **Sparziel-Auszahlung**: Bei Erfüllung wird ein Coin-Topf
  (**Zielsumme ÷ 10.000**) unter allen Spendern verteilt: jeder bekommt
  seinen Anteil an der Zielsumme, mindestens 1 % des Topfes, die drei größten
  Spender zusätzlich +15 % / +10 % / +5 %. Unter 1.000 € Spende gibt es keine
  Auszahlung. Das Spenden-Kontingent ist pro Zeitfenster begrenzt.
* **Allianzboni**: Mit Allianz-Punkten aus Spenden schaltet der Leiter
  **dauerhafte Boni** für [Tonnagen](../vehicles/trucks.md), Warengruppen oder Länder frei. Sie gelten
  für alle Mitglieder und werden in der Börse und in der Abrechnung oben
  aufgeschlagen.
* **Kassenwart-Grenzen**: Der Kassenwart darf genau zwei Dinge — ein Sparziel
  freischalten und Allianz-Punkte auf die Boni setzen. Aufnehmen, Entfernen,
  Umbenennen und die Leitungsübergabe bleiben beim Leiter. Es gibt immer
  höchstens einen Kassenwart; jede Spenden-Entscheidung steht mit Namen im
  Aktivitätsprotokoll.
* **Aktivitätsprotokoll**: Das Syndikatsprotokoll (Beitritte, Austritte,
  abgeschlossene Challenges, wöchentliche Abrechnungen, Leitungswechsel,
  erreichte Sparziele) zeigt die letzten 10 Einträge; „Mehr laden" holt ältere.
