# Routing & Lademechanik

In VoltFracht navigieren deine elektrischen LKWs europäische Straßennetze
autonom, sobald sie entsandt werden. Erfolgreiches Logistik-Dispatching basiert
darauf, wie Ladezustand (SoC), Topografie, Wetter und Ladesäulenverfügbarkeit
entlang der Route interagieren.

---

## 1. Autonomes Routenplanung & [OSRM](../01-getting-started/real-world-data.md)

VoltFracht nutzt einen selbstgehosteten Open-Source-Routing-Server (OSRM),
um reale LKW-Pfade über 31 europäische Nationen zu berechnen.

* **Kurvengenaue Navigation**: LKWs folgen der realen Straßengeometrie und
  nicht Luftlinienentfernungen.

* **Live-Verkehrsverzögerungen**: Echtzeit-Verkehrsfeeds von HERE Technologies
  passen die geschätzten Fahrtdauern an und führen Stauverzögerungen ein.

* **Automatische Stopauswahl**: Die Routing-Engine berechnet den Energiebedarf
  und platziert zwingende Ladestopps, bevor die Batterie des Fahrzeugs erschöpft
  ist.

---

## 2. Batterieladezustand & Energiephysik

Die effektive Fahrreichweite eines Fahrzeugs wird dynamisch basierend auf
drei Kerneinflussfaktoren berechnet:

**Faktor · Primärer Antrieb · Auswirkung im Spiel**

- **Nutzlastgewicht** — [Tonnageklasse](../03-vehicles/index.md) (7,5 t–44 t) —
  Schwere Fracht erhöht den Energieverbrauch pro Kilometer.

- **SRTM-Topografie** — Bergpass-Höhendaten — Bergauffahrten entleeren die
  Batterie schnell; Bergabfahrten ermöglichen Energierückgewinnung.

- **Wetterzyklus** — Tägliche Temperaturschwankungen — Extreme Kälte oder Hitze
  erhöhen den Batterie-Innenwiderstand und den HVAC-Stromverbrauch.

### Berg-Höhen (SRTM)

Unter Verwendung von NASA Shuttle Radar Topography Mission-Höhenmodellen
verbraucht das Fahren über Bergpässe wie die Alpen oder Pyrenäen bis zum
Doppelten der normalen kWh pro Kilometer bei Steigungen. Umgekehrt lösen
steile Gefälle die Rekuperationsbremse aus und speisen Elektrizität zurück
in den Akku.

### Temperatur & HVAC-Auswirkung

Die interne Wetter-Engine simuliert reale tägliche europäische Temperaturzyklen.
Niedrige Umgebungstemperaturen verringern die chemische Batterieeffizienz und
erfordern Batterie-Vorwärmung, während heiße Sommertage hohen Kühlbedarf
auslösen. Beide Extreme verkürzen die maximale Reichweite des Fahrzeugs
zwischen den Ladungen.

---

## 3. Ladeinfrastruktur & OpenChargeMap

VoltFracht kartiert über 12'000 reale europäische Ladestandorte und 58'000
Ladepunkte mit OpenChargeMap-Infrastrukturdaten.

### Ladeleistung & -geschwindigkeiten

Ladestationen bieten unterschiedliche maximale Leistungsabgaben von bis zu
600 kW. Eine höhere Kilowatt-Leistung verkürzt die Zeit, die dein LKW an einer
Ladestation steht, deutlich.

### Live-Steckerstatus & Warteschlangen

Jeder Ladestandort verfolgt die Echtzeit-Steckerbelegung:

* **Freie Stecker**: Der LKW schaltet sich sofort an und beginnt mit dem Laden.
* **Belegte Stecker**: Wenn alle Stecker bei Ankunft belegt sind, tritt der LKW
  in eine Warteschlange mit einem Live-Countdown-Timer ein, bis ein Ladeplatz
  frei wird.
* **Reihenfolge in der Warteschlange**: Die Server bearbeiten die LKWs in der
  Reihenfolge, in der sie beim Laden empfangen werden — **nicht** nach Nummer
  oder Ankunftszeit; die Reihenfolge ist zufällig und kann sich bei jedem
  Neustart ändern. Neu gekaufte LKWs landen bis zum nächsten Laden hinten in
  der Queue.
* **Leerer Akku (Update 2026-12-06)**: Ein LKW mit leerem Akku wartet an der
  Säule, statt zwischen zwei belegten Säulen hin- und hergependelt zu werden.
* **Kleine Säulen**: Seit dem Update haben kleine Säulen mindestens
  **4 Ladeplätze**.
* **Routenplanung**: Volle Säulen werden stärker gemieden als zuvor; die
  Ladestationen sind in der Konfiguration breiter gestreut, damit nicht alle
  Speditionen auf dieselben Säulen an Hauptstrecken fahren.

### Kurze Abfertigung (Steckerwahl, seit 0.22)

Beim Losschicken und Einreihen wird kurz abgefragt:

* **„Welcher Stecker passt an diese Säule?“** — wähle den richtigen Stecker
  der Ladesäule.
* **„An welches Tor fährt der LKW?“** — am Depot wählst du das freie Tor
  (Tipp: auf das freie Tor tippen).

Ein richtiger Tipp genügt — danach fährt die Tour automatisch los.

### Einstellbare Wartezeit

Unter **Einstellungen → „Warten an belegter Säule"** legst du fest, wie
lange ein LKW vor einer belegten Säule wartet: **5, 15, 30 oder 60 echte
Minuten** (voreingestellt: 30). Bei der **20-fachen Spielgeschwindigkeit**
sind das knapp **2, 5, 10 oder 20 Spielstunden**.

Läuft die Wartezeit ab, fährt der LKW **ohne Laden** weiter — die für diesen
Stopp geplanten Ladekosten werden zurückerstattet, und reicht der Akku nicht
für die Reststrecke, greift der Notlauf.

!!! tip
    Kürzer warten ist nicht automatisch besser: Der LKW fährt dann nur
    früher ungeladen los, und genau daraus kann die nächste Säule
    unerreichbar werden. Solange er wartet, tippe die Säule in der
    Routenansicht an und wähle eine andere — das ist zuverlässiger als
    auf den Umplaner zu warten.

### Referenz: Ladezeit an einer 50-kW-Säule

Größte Batterie im Spiel: **905 kWh** — der
[Frost 40t 2026](../03-vehicles/trucks/40t/frost-40t-2026.md) (siehe
[LKW-Übersicht](../03-vehicles/trucks/index.md)). Von **20 % auf 80 %**
sind das 60 % = **543 kWh**. An einer **50-kW-Säule** (konstante Leistung)
dauert das **543 ÷ 50 = 10,86 echte Stunden** (≈ 10 h 52 min). Bei der
**20-fachen Spielgeschwindigkeit** sind das **≈ 217 Spielstunden**, also
**gut 9 Spieltage**.

### Eigene Ladestopps & Umplanung

* **Eigene Stopps bleiben erhalten**: Ein Stopp, den du angefasst hast (Säule
  getauscht oder Zielladestand verschoben), bleibt in der Routenliste und wird
  beim Umplanen — manuell oder automatisch durch den Planer — nicht
  überschrieben. Der Planer fügt nur bei Bedarf eine zusätzliche Säule hinzu.

* **Stopp entfernen**: Überflüssige eigene Stopps lassen sich per „Stopp
  entfernen" löschen, ohne die Route neu zu bauen; der Planer verweigert das
  nur, wenn der Stopp wirklich gebraucht wird, und sagt dir warum.

* **Umplanen (App 0.22.460):** Alle Säulen im Umkreis von 10 km um den
  geplanten Stopp stehen in der Liste, auch bei knapper Reichweite; ein nur im
  Notlauf erreichbarer Halt ist rot markiert. Der Planer streut außerdem nur
  noch zwischen Säulen mit ähnlicher Leistung (Entwickler, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1545216733835436094/1587810506679517285)).

* **Volle Säule nach Wartezeit (0.21.129)**: Ist eine Säule voll und das
  Wartezeitlimit abgelaufen, fährt der LKW jetzt eine erreichbare Säule in der
  Nähe an, statt in den Notlauf zu rollen; gibt es keine erreichbare, nimmt er
  die nächstgelegene. Der Verbrauch beim Warten wird wie beim Fahren berechnet
  (inkl. Temperatur am Standort).

* **SoC-Reserve beim Umplanen**: Bei sehr niedrigen Ladeständen (10–15 %)
  rechnet die Routenliste die Ankunft an einer Säule optimistischer als der
  Planer — der Planer hält bewusst eine kleine Reserve und plant dafür eher
  einen Stopp ein. Bewusst kann man nicht bis auf 1 % leer fahren; die Reserve
  hält die Planung stabiler gegen unerwartete Situationen.

### Ladeziel (pro LKW, Fahrt & Stopp)

Jeder LKW hat ein **Ladeziel**, das bei jeder Routenplanung gilt
(**Standard 90 %**). Beim Planen einer Tour kannst du es für diese Fahrt
überschreiben und für jeden Ladestopp einzeln: Tippe in der Zeitleiste auf
den Stopp, dann erscheint sein Regler. Beim Loslassen wird die Route neu
geplant — du siehst also direkt, ob ein Stopp wegfällt. An jedem Stopp steht
der Ladestand bei Ankunft, das Ladeziel (z. B. SOC 12 % → 90 %) und die
Außentemperatur dort; die Temperatur ändert sich unterwegs — nach Ort UND
nach Tageszeit.

### ENTSO-E-Stromkosten

Die Ladekosten werden dynamisch basierend auf den täglichen Spotmarkt-
Strompreisen von ENTSO-E berechnet. Das Laden in Ländern mit hohen
Spotpreisen erhöht die Betriebskosten direkt und verringert die Gewinnmargen.

### Fähren & Spielzeit

* **Fährhafen wie Zielort (seit 0.18.394)**: Vor der Überfahrt wird nur bis zum
  Hafen-Bedarf geladen, nicht bis zum eingestellten Ladeziel — das ergibt kurze
  Stopps direkt vor der Fähre und Nachladen direkt nach dem Ausfahren.

* **Fehlende Fähren in den Kartendaten**: Rostock–Gedser und Puttgarden–Rødby
  fehlen; die Planung fährt über Jütland. Zwischen Schweden und Finnland gibt
  es derzeit keine Fähre — die LKW fahren über Land um den Bottnischen
  Meerbusen herum (über Haparanda). Eine Überarbeitung der Fähren ist
  angekündigt, aber auch mit 0.22 noch nicht umgesetzt (Stand 2026-12-16).
  Ebenfalls fehlt die Fähre ab Larvik: LKW fahren bis Kristiansand, selbst
  wenn sie in Larvik starten (Stand 2026-12-29; Fix mit dem nächsten
  Karten-Update angekündigt, Termin offen — Entwickler,
  [Discord](https://discord.com/channels/1544449529728860241/1587519204364394637/1587579355268124785)).

* **Spielzeit**: Bei 20-facher Geschwindigkeit dauert ein Spieltag **72
  Minuten**
  Echtzeit.

### Idealzeit vs. Realzeit

Die **Idealzeit** ist eine reine Faustformel: Strecke geteilt durch
**80 km/h**, plus **30 Minuten Beladen** und — falls der LKW erst zum
Beladeort fahren muss — die Leerfahrt ebenfalls mit 80 km/h. Stau,
Tempolimits und Ladestopps stecken nicht drin. In der Praxis dauert eine Tour
deshalb meist etwa das **1,5-Fache** der Idealzeit, weil der LKW einen Großteil
der Zeit an der Ladesäule steht. Angezeigt wird die **echte Route inklusive
Ladestopps und Verkehr** als „bis Lieferung".

---

## 4. Sparmodus (Karte aus / Akku-Sparmodus)

Um die Geräteleistung und den Akkuverbrauch während langer Spielsitzungen
zu optimieren, verfügt VoltFracht über den **Sparmodus**.

* **Kartendeaktivierung**: Das Umschalten in den Sparmodus schaltet die
  intensivere 3D-Kartenrendering aus vs. Karte an.

* **„Ohne Animation“ (seit 0.22):** dritte Option unter
  **Einstellungen → Karte**, zwischen „Karte an“ und „Sparmodus“ — die Karte
  bleibt sichtbar, spart aber deutlich Grafikleistung (Entwickler-Doku vom
  2026-12-23,
  [Discord](https://discord.com/channels/1544449529728860241/1577709360858271745/1585234144525426781)).

* **Client-Leistung**: Reduziert die GPU-/CPU-Auslastung und den Akkuverbrauch
  auf Mobilgeräten und Webbrowsern deutlich.

* **Hintergrundsimulation**: LKWs fahren weiter, laden und verdienen Einnahmen
  mit voller Präzision, während der Sparmodus aktiv ist.
