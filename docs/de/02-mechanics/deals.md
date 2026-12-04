# Deals & Verhandlungen

**Deals** (*Verhandlungen*) sind zeitlich begrenzte Bonus-Verhandlungen
für Lieferungen in bestimmte [Städte](../08-references/cities.md). Ein erfolgreich
verhandelter Deal
gibt einen prozentualen Bonus auf den Grundpreis einer Lieferung in diese
Stadt — bis zum Doppelten des Geldes.

---

## 1. So läuft ein Deal ab

```mermaid
flowchart LR
    A["Route &<br/>Zielstadt wählen"] --> B["Deal in dieser<br/>Stadt öffnen"]
    B --> C["Verhandlungskurve<br/>läuft 25 s"]
    C --> D["Handschlag fixiert<br/>den Bonus (5 Coins)"]
    D --> E["Erst Fahrt NACH<br/>dem Handschlag losschicken"]
    E --> F["Bonus bei<br/>Ankunft ausgezahlt"]
```

1. **Zuerst die Route wählen**: Wähle Lieferung und Zielstadt, bevor du
   verhandelst. Der Deal ist an diese Stadt gebunden.

2. **Verhandlungsfenster**: Die Kurve läuft **25 Sekunden**. Wo du sie
   stoppst, bestimmt den eingefrorenen Bonus.

3. **Handschlag**: Der aktuelle Bonus auf den Grundpreis einer Lieferung
   in diese Stadt wird eingefroren und kostet **[5 Coins
   (★)](../06-economy/premium.md)**. Seit
   Version 0.17 wertet der Handschlag den Klick aus, nicht die Ankunft.

4. **Bindung**: Der Deal hängt sich an die **erste Fahrt, die du nach
   dem Handschlag in diese Stadt losschickst** — eine schon rollende
   Fahrt bekommt ihn nicht.

5. **Garantie**: Diese Fahrt behält den Deal bis zur Ankunft, egal wie
   viele LKW dasselbe Ziel ansteuern und wer zuerst ankommt.

6. **Auszahlung**: Der Bonus wird bei Ankunft der gebundenen Fahrt auf
   den Grundpreis der Lieferung aufgeschlagen.

---

## 2. Übersicht, Stornierung & Ablauf

* **Reiter „Angenommen"**: Zeigt, welcher deiner LKW den Deal gerade
  einfährt.

* **Fahrt abbrechen** und der Deal wird wieder frei für eine andere Fahrt.
* **Ablauf**: Ohne neue Fahrt dorthin verfällt der Deal nach einer Weile.
  Ein Deal gilt pro Stadt nur einmal: Ein neuer Deal für dieselbe Stadt
  ist erst nach Ankunft der gebundenen Fahrt oder nach Ablauf möglich und
  muss innerhalb seiner Frist genutzt werden.

---

## 3. Deal-Qualität & Verfügbarkeit

Ob ein Deal niedrig, mittel oder hoch ausfällt, hängt von der **Zielstadt
und der Anzahl der Aufträge dorthin** ab. In der Regel sind nur **10–20 %**
der verfügbaren Deals hoch.

---

## 4. Anbindung an die Frachtenbörse (seit 0.17)

* Auftragslisten in der [Frachtenbörse](freight-exchange.md) zeigen
  **direkte Deal-Indikatoren**.

* Aktive Deals bieten **Schnell-Links** in die Frachtenbörsen-Suche für
  diese Stadt.

---

## 5. Bonus-Berechnungsweise

Deal-Prozente, Syndikatsbonus und Fahrerbonus rechnen jeweils auf den
**Grundpreis** des Auftrags (den Betrag, der in der Börse steht) und werden
nebeneinander addiert, nicht aufeinander aufgeschlagen. Ladekosten verkleinern
die Basis nicht. Siehe auch [Bonus-Berechnungsweise in der
Frachtenbörse](freight-exchange.md#bonus-berechnungsweise).

**Beispiel:** Auftrag 10'000 € + Deal 20 % (2'000 €) + Syndikat 5 % (500 €) +
Fahrer 3 % (300 €) = **12'800 €**.

Ist der Booster **„doppelte Einnahmen"** aktiv, wird der Grundpreis verdoppelt
— die Boni rechnen aber weiterhin auf den ursprünglichen Grundpreis. Im Beleg
erscheint jeder Bonus als eigene Zeile.
