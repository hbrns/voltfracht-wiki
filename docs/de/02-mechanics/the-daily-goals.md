# Tagesziele

Wie deine Tagesziele berechnet werden und welche Regeln seit Dezember 2026
gelten.

---

## 1. Festlegung der Tagesziele

* Tagesziele werden **um Mitternacht** festgelegt; Änderungen sind erst ab dann
  sichtbar.

## 2. Berechnung des Gewinnziels

* Das Gewinnziel beträgt **80 % deines Durchschnitts** der letzten Woche —
  gerechnet über die Tage, an denen du gespielt hast.

* Tage ohne Spiel zählen absichtlich **nicht** mit, damit nach einer Pause
  niemand unzulässig kleine Ziele bekommt.

## 3. Änderung ab 2026-12-03

* **Starke Tage zählen weniger**: Einzelne besonders starke Tage (z. B. am
  Wochenende) ziehen das Ziel nicht mehr für die ganze Woche nach oben.

* **Verfehlte Ziele**: Wenn du ein Ziel verfehlst oder an einem Tag gar nicht
  spielst, steigt das Ziel am nächsten Tag **nicht weiter**. Sinken kann es
  weiterhin.

* Beides gilt für **alle Tagesziele**, nicht nur für das Gewinnziel.

---

Details und Historie siehe [Release-Protokoll](../08-references/changelog.md).

---

## 4. Tagesziele & Streak (solo)

* Es gibt **vier Tagesziele** (Aufträge, Kilometer, geladene kWh und
  Ausbildung — das Ausbildungsziel kam mit 0.22 hinzu); jedes zahlt Coins,
  alle zusammen den Tagesbonus.
* **Ausbildungsziel:** die Stunden, in denen auf einem Ausbildungsplatz eine
  Ausbildung läuft (je Platz ab Level 4 sechs Stunden, auf Level 1–2 drei,
  auf Level 3 vier) — Details siehe
  [Fahrer & Ausbildung](../05-fleet/drivers.md) (Entwickler, 2026-12-28,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1587124162135335044)).
* Der Tag endet um Mitternacht in **deiner lokalen Zeitzone**; nicht abgeholte
  Ziele werden beim nächsten Login nachgezahlt (bis zu 7 Tage rückwirkend).
* Der **Login-Streak** erhöht die Tagesbelohnung, solange du keinen Tag
  auslässt.
* Die Ziele passen sich dynamisch an deine Leistung der letzten sieben
  Fahrtage an (siehe oben).
