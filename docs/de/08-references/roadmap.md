# Roadmap (Entwicklungsplan)

Geplante, **noch nicht umgesetzte** Features aus dem Kanal 🗺️-entwicklungsplan
(Stand: 2026-12-31, Entwickler sgio.app). Die Roadmap ist Planung, keine
Gewähr — „Aktualität schlägt Planung, Fix geht vor Feature". Versionen sind
Zielversionen, keine Termine.

---

## 0.23: Laden am Depot & City Influence

* Je Depot eine Ladesäule, ausbaubar in Leistung und Zahl der Anschlüsse.
* Ein am Depot parkender LKW lädt kostenlos.
* **City Influence als Allianz-Aufgabe**: Jede Lieferung bringt Punkte nach
  Grundlohn (die Woche startet bei 0); wer in einer Stadt vorne liegt, hält sie
  in der Folgewoche; eine Allianz hält höchstens 3 Städte; Lieferung in eine
  gehaltene Stadt kostet eine Stadtgebühr von 0,5 % je Haltewoche (max. 5 %) —
  teils an die Mitglieder des Halters, teils in die Allianzkasse.

* Im Syndikats-Shop gibt es dafür Booster auf eine Tonnage oder ein Land für
  24 h.

* Der Neulingsbonus steigt von 10 % auf 20 % (im selben Release geplant).
* **PRO+-Einstellung für Ketten (nächstes Update):** Vorgabe, dass ein LKW am
  Stück mehrere Aufträge (z. B. 3) hintereinander abfertigt (Entwickler vom
  2026-12-23,
  [Discord](https://discord.com/channels/1544449529728860241/1585215248263159889/1585223303503814657)).
* **Sortierung „Verdienst“:** rechnet ab 0.23 Lohn + Bonus − Begleitkosten,
  genau wie €/km; bisher nur Lohn − Begleitkosten (Entwickler, 2026-12-29,
  [Discord](https://discord.com/channels/1544449529728860241/1587557879479795963/1587577576803672115)).
* **Depotladen (Stand 2026-12-30):** im DEV-Test, Release mit 0.23 in den
  nächsten 7–10 Tagen erwartet. Die Ladepreise sind länderspezifisch und
  aktuell nur an der jeweiligen Säule sichtbar (Entwickler, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1587893288545943624)).
* Noch offen: Die Gewichtungen müssen sich in einem DEV-Test bewähren.

## 0.24: Werkstatt am Depot

Planungs-Update des Entwicklers vom 2026-12-30
([Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587775756073963593));
Zahlen sind Startwerte. 0.24 kommt nach 0.23, Termin offen; zum Reparieren
wird die neue App-Version benötigt.

* **Verschleiß-Balken 0–100 %** je LKW, steigt mit jedem gefahrenen km — umso
  schneller, je älter der LKW (Alter = km seit der letzten Generalüberholung);
  jedes Modell hat eine eigene Haltbarkeit. Verlegefahrten zählen nicht (die
  kommen mit 0.23).
* Keine harte Sperre, sondern: ab 50 % kann eine Panne passieren (kleine
  Aufgabe wie bei der Polizeikontrolle, sonst nach 10 Minuten weiter); ab 70 %
  lädt der LKW nur noch mit 80 % Leistung, ab 80 % nur noch mit 50 %; bei
  100 % Notlauf (50 km/h, Notlaufgebühr wie bekannt gedeckelt) — raus kommt
  er nur über Reparatur oder GÜ.
* **Werkstatt nur am eigenen Depot** mit zwei Ausbauachsen: Hebebühnen (wie
  viele LKW gleichzeitig) und Effizienz (wie schnell). Die erste Hebebühne kann
  jedes Depot kaufen. Eine Reparatur setzt den Balken auf 0, kostet Geld und
  dauert je nach Verschleiß 30 Minuten bis 3,5 Stunden.
* **Generalüberholung (GÜ):** setzt auch das Alter zurück, der LKW ist danach
  wie neu. Kostet 20 % vom Listenpreis und dauert so lange wie die Lieferzeit
  des Modells, mindestens 24 h.
* **Lieferzeit neuer LKW** nach Tonnage gestaffelt: 7,5 t sofort, 18 t 24 h, je
  weitere Klasse 24 h mehr, bis 120 h.
* **Bestand beim Update:** Jeder vorhandene LKW bekommt eine kostenlose GÜ,
  die am Fahrzeug gebunden ist und beim Verkauf verfällt; Fahrzeugzustand und
  Verschleiß werden im Gebrauchtmarkt angezeigt (Entwickler, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587787867244077190),
  [Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587788272728547451)).
  Event-LKW: Reparatur orientiert sich am hinterlegten Marktpreis, Lieferzeit
  nach Tonnage gestaffelt, GÜ mindestens 24 h
  ([Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587781026887761931)).
* Community-Umfrage „Wie sollen Eure bisherigen LKW in die Werkstatt-Zeit
  starten?“ (2026-12-23): „Alle starten wie neu“ gewann mit 20 von 26 Stimmen
  ([Frage](https://discord.com/channels/1544449529728860241/1585239581735788729/1585239821150846987),
  [Ergebnis](https://discord.com/channels/1544449529728860241/1585239581735788729/1586327013160128605)).

## 0.25: Sammelaufträge

* **Sammelaufträge** — angekündigt vom Entwickler am 2026-12-23
  ([Discord](https://discord.com/channels/1544449529728860241/1585215248263159889/1585223303503814657)):
  macht die Frage „WAS transportiere ich?“ bei der Auftragswahl wichtiger
  (Details folgen).

## Nächstes großes Update (angekündigt am 2026-12-06)

* Warteschlangen an Ladesäulen in **Ankunftsreihenfolge**.
* **„Stopp entfernen"** auch in der Kartenansicht.
* Eindeutige Knöpfe für den **Fahrerwechsel** bei wartenden Etappen.
* Ursprünglichen Fahrernamen in den mobilen Apps per Einstellung ausblendbar
  (für die nächste Version mitgenommen, Entwickler 2026-12-28,
  [Discord](https://discord.com/channels/1544449529728860241/1545219636294062230/1587088503735455754)).
* Schwertransport-Stärke und 120-t-Zugmaschinen-Bonus eines Fahrers werden
  künftig nicht mehr unabhängig gezogen — die Kombination wird ausgeschlossen
  (Entwickler, 2026-12-31,
  [Discord](https://discord.com/channels/1544449529728860241/1588115845211623555/1588119594873126954)).
