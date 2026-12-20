# Ladesäulen nach Stadt

Verfügbare Ladesäulen nahe jeder Stadt, sortiert nach **höchster
Gesamt-kW pro Stadt** (Summe aus `max. kW × Stecker` über alle Stationen),
absteigend. Die unteren Zeilen der Tabelle zeigen Städte mit schlechter
Ladeinfrastruktur (wenige Stationen, kein HPC) — z. B. für ein
[Außendepot](../05-fleet/depot-hall.md) ab Level 8 oder einfach, um
Ladeschlangen zu vermeiden.

**Methode:** alle Ladestationen innerhalb von **30 km** um das Stadtzentrum
([Haversine](https://de.wikipedia.org/wiki/Haversine-Formel)), der jeweils
nächstgelegenen Stadt zugeordnet. `Σ kW` = Summe der
`totalKw` der Stationen (max. kW pro Stecker × Anzahl Stecker). `HPC >100 kW`
zählt Stationen mit mindestens einem Stecker über 100 kW, `≤100 kW only`
Stationen, bei denen alle Stecker ≤100 kW haben.

Spielstand: App **0.22.433 (2026-12-19)** — maßgeblich ist die Anzeige im
Spiel.

| City | Country | Chargers ≤30 km | Σ kW | Plugs | Max kW | HPC >100 kW | ≤100 kW only |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Paris | FR | 264 | 433,075 | 1798 | 500 | 264 | 0 |
| Madrid | ES | 140 | 178,675 | 776 | 500 | 140 | 0 |
| Lyon | FR | 79 | 138,408 | 589 | 600 | 79 | 0 |
| London | GB | 90 | 113,184 | 600 | 350 | 90 | 0 |
| Lille | FR | 67 | 112,410 | 470 | 600 | 67 | 0 |
| Gothenburg | SE | 87 | 101,550 | 443 | 400 | 62 | 25 |
| Marseille | FR | 61 | 98,075 | 419 | 350 | 61 | 0 |
| Dublin | IE | 60 | 84,930 | 431 | 400 | 60 | 0 |
| Bordeaux | FR | 54 | 80,570 | 371 | 400 | 54 | 0 |
| Milan | IT | 43 | 74,929 | 274 | 400 | 43 | 0 |
| Oslo | NO | 96 | 59,668 | 447 | 350 | 51 | 45 |
| Birmingham | GB | 31 | 58,028 | 272 | 360 | 31 | 0 |
| Stockholm | SE | 98 | 56,686 | 334 | 350 | 31 | 67 |
| Kaunas | LT | 89 | 50,862 | 344 | 400 | 63 | 26 |
| Barcelona | ES | 79 | 50,170 | 260 | 400 | 79 | 0 |
| Helsinki | FI | 196 | 49,686 | 341 | 400 | 84 | 112 |
| Leeds | GB | 25 | 48,600 | 231 | 360 | 25 | 0 |
| Hamburg | DE | 45 | 48,264 | 195 | 360 | 45 | 0 |
| Nantes | FR | 30 | 48,060 | 193 | 400 | 30 | 0 |
| Strasbourg | FR | 32 | 46,965 | 215 | 350 | 32 | 0 |
| Vilnius | LT | 96 | 45,315 | 310 | 400 | 54 | 42 |
| Cologne | DE | 27 | 45,150 | 180 | 350 | 27 | 0 |
| Geneva | CH | 28 | 43,475 | 189 | 350 | 28 | 0 |
| Munich | DE | 33 | 43,120 | 176 | 350 | 33 | 0 |
| Valencia | ES | 39 | 39,545 | 174 | 400 | 39 | 0 |
| Berlin | DE | 35 | 38,850 | 169 | 400 | 35 | 0 |
| Bologna | IT | 23 | 35,948 | 133 | 500 | 23 | 0 |
| Zaragoza | ES | 57 | 35,540 | 184 | 400 | 57 | 0 |
| Hannover | DE | 29 | 35,000 | 140 | 350 | 29 | 0 |
| Dortmund | DE | 21 | 32,290 | 114 | 400 | 21 | 0 |
| Rome | IT | 19 | 32,192 | 115 | 350 | 19 | 0 |
| Manchester | GB | 18 | 31,250 | 147 | 350 | 18 | 0 |
| Rotterdam | NL | 19 | 29,971 | 125 | 350 | 19 | 0 |
| Seville | ES | 37 | 28,810 | 137 | 400 | 37 | 0 |
| Bristol | GB | 18 | 28,790 | 138 | 350 | 18 | 0 |
| Venice | IT | 22 | 28,526 | 146 | 400 | 22 | 0 |
| Lisbon | PT | 67 | 28,030 | 167 | 600 | 67 | 0 |
| Basel | CH | 18 | 27,700 | 129 | 350 | 18 | 0 |
| Stuttgart | DE | 22 | 27,170 | 105 | 360 | 22 | 0 |
| Copenhagen | DK | 9 | 26,150 | 103 | 350 | 7 | 2 |
| Frankfurt | DE | 21 | 26,009 | 107 | 350 | 21 | 0 |
| Turin | IT | 17 | 25,060 | 102 | 350 | 17 | 0 |
| Glasgow | GB | 16 | 23,542 | 104 | 350 | 16 | 0 |
| Amsterdam | NL | 21 | 23,300 | 115 | 480 | 21 | 0 |
| Bilbao | ES | 35 | 22,550 | 110 | 400 | 35 | 0 |
| Naples | IT | 17 | 21,300 | 92 | 350 | 17 | 0 |
| Bergen | NO | 46 | 20,950 | 181 | 350 | 23 | 23 |
| Brussels | BE | 16 | 20,350 | 81 | 400 | 16 | 0 |
| Nürnberg | DE | 18 | 20,222 | 86 | 350 | 18 | 0 |
| Bremen | DE | 16 | 20,100 | 82 | 350 | 16 | 0 |
| Trondheim | NO | 30 | 19,556 | 133 | 350 | 19 | 11 |
| Kassel | DE | 7 | 18,500 | 70 | 350 | 7 | 0 |
| Zurich | CH | 12 | 17,600 | 70 | 350 | 12 | 0 |
| Malmö | SE | 39 | 17,450 | 98 | 350 | 12 | 27 |
| Tampere | FI | 85 | 16,530 | 120 | 400 | 49 | 36 |
| Cardiff | GB | 9 | 15,950 | 68 | 350 | 9 | 0 |
| Budapest | HU | 58 | 15,564 | 111 | 350 | 8 | 50 |
| Oulu | FI | 53 | 15,325 | 92 | 400 | 28 | 25 |
| Turku | FI | 72 | 15,065 | 106 | 400 | 34 | 38 |
| Aarhus | DK | 7 | 14,620 | 55 | 400 | 7 | 0 |
| Vienna | AT | 6 | 13,000 | 48 | 400 | 6 | 0 |
| Bucharest | RO | 52 | 12,819 | 105 | 300 | 12 | 40 |
| Stavanger | NO | 33 | 12,200 | 110 | 350 | 18 | 15 |
| Luxembourg | LU | 7 | 12,150 | 44 | 400 | 7 | 0 |
| Leipzig | DE | 13 | 11,775 | 50 | 350 | 13 | 0 |
| Porto | PT | 28 | 11,765 | 65 | 300 | 28 | 0 |
| Salzburg | AT | 7 | 11,550 | 43 | 350 | 7 | 0 |
| Eindhoven | NL | 5 | 11,150 | 46 | 350 | 5 | 0 |
| Zagreb | HR | 29 | 10,645 | 60 | 400 | 11 | 18 |
| Graz | AT | 6 | 9,325 | 36 | 350 | 6 | 0 |
| Edinburgh | GB | 7 | 9,230 | 47 | 350 | 7 | 0 |
| Bern | CH | 4 | 8,700 | 30 | 350 | 4 | 0 |
| Antwerp | BE | 8 | 8,430 | 36 | 350 | 8 | 0 |
| Dresden | DE | 24 | 8,225 | 46 | 350 | 24 | 0 |
| Rostock | DE | 3 | 7,650 | 27 | 350 | 3 | 0 |
| Innsbruck | AT | 8 | 7,400 | 37 | 250 | 8 | 0 |
| Cork | IE | 12 | 7,170 | 39 | 250 | 12 | 0 |
| Warsaw | PL | 22 | 6,760 | 43 | 350 | 5 | 17 |
| Prague | CZ | 45 | 6,745 | 68 | 350 | 5 | 40 |
| Riga | LV | 21 | 5,800 | 33 | 350 | 7 | 14 |
| Split | HR | 14 | 4,210 | 30 | 300 | 6 | 8 |
| Poznań | PL | 10 | 3,800 | 24 | 350 | 3 | 7 |
| Ljubljana | SI | 14 | 3,453 | 30 | 300 | 3 | 11 |
| Thessaloniki | GR | 14 | 3,440 | 24 | 300 | 3 | 11 |
| Sofia | BG | 7 | 3,370 | 18 | 250 | 3 | 4 |
| Bari | IT | 2 | 3,300 | 10 | 350 | 2 | 0 |
| Brno | CZ | 23 | 3,100 | 35 | 180 | 2 | 21 |
| Timișoara | RO | 18 | 3,055 | 26 | 300 | 2 | 16 |
| Kraków | PL | 9 | 2,982 | 17 | 350 | 2 | 7 |
| Cluj-Napoca | RO | 12 | 2,775 | 23 | 250 | 1 | 11 |
| Łódź | PL | 9 | 2,740 | 14 | 350 | 3 | 6 |
| Bratislava | SK | 18 | 2,660 | 27 | 350 | 3 | 15 |
| Athens | GR | 6 | 2,240 | 17 | 300 | 3 | 3 |
| Katowice | PL | 14 | 2,150 | 21 | 150 | 3 | 11 |
| Niš | RS | 7 | 1,980 | 17 | 140 | 4 | 3 |
| Belgrade | RS | 7 | 1,145 | 12 | 125 | 2 | 5 |
| Košice | SK | 9 | 880 | 12 | 120 | 1 | 8 |
| Plovdiv | BG | 4 | 810 | 7 | 140 | 3 | 1 |
| Wrocław | PL | 8 | 750 | 9 | 180 | 1 | 7 |
| Tallinn | EE | 5 | 570 | 5 | 300 | 2 | 3 |
| Skopje | MK | 1 | 320 | 2 | 160 | 1 | 0 |
| Gdańsk | PL | 6 | 310 | 6 | 60 | 0 | 6 |
| Debrecen | HU | 2 | 290 | 3 | 120 | 1 | 1 |
| Sarajevo | BA | 2 | 200 | 2 | 150 | 1 | 1 |

## Lade-Heatmap

![Lade-Heatmap von Europa](../../assets/images/chargers-map.svg)

Die Landmasse ist nach Ladeleistungs-Dichte eingefärbt (Σ kW aller
Stationen, Gauß-geglättet — rot = wenige/keine Ladesäulen, grün = dicht).
Die Punkte markieren die Städte — die Tabelle oben nennt ihre genauen
Σ-kW-Werte innerhalb von 30 km. Rote Gebiete und die dünn gesäten Städte
am Ende der Tabelle sind Kandidaten für ein
[Außendepot](../05-fleet/depot-hall.md) ab Level 8.

* Gleiche Kartengrundlage wie [Städte- & Länder-Referenz](cities.md):
  Ländergrenzen von Natural Earth (110m, Public Domain),
  Web-Mercator-Projektion; das Heatmap-Feld zeigt Gauß-geglättetes Σ kW
  (σ 60 km) über alle Stationen, Punkte zeigen Σ kW pro Stadt innerhalb
  von 30 km (Log-Skala), Stadtkoordinaten als reale geografische
  Koordinaten.*

---

Referenz: [Städte- & Länder-Referenz](cities.md) ·
[Routing & Lademechanik](../02-mechanics/routing-charging.md) ·
[Reise von Level 1 bis 10](../02-mechanics/progression-guide.md).
