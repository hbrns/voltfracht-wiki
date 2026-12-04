# Erste-Schritte-Anleitung

Willkommen bei **VoltFracht**, einem elektrischen Frachtdispatching- und
Logistikmanagement-Simulationsspiel, das von Solo-Indie-Entwickler
**Sebastian Giove** entwickelt wurde. Bei VoltFracht agierst du als
Unternehmensdisponent. Du wählst die Fracht, wählst Routenstrategien aus und
verwaltest die Flottenexpansion in ganz Europa, während deine autonomen
E-LKWs das Fahren und die [Ladeplanung](../02-mechanics/routing-charging.md)
übernehmen.

---

## 1. Plattformverfügbarkeit & Kontosystem

VoltFracht ist für nahtloses plattformübergreifendes Spielen auf Desktop-
und Mobilgeräten konzipiert:

* **Webbrowser**: Spiele direkt unter
  [voltfracht.sgio.app](https://voltfracht.sgio.app/) ohne Installation.
  Der Web-Client erhält sofort Spielupdates.

* **iOS / iPadOS**: Verfügbar im [Apple App
  Store](https://apps.apple.com/app/id6795641452)
  für iPhone und iPad (erfordert iOS 15.0 oder neuer).

* **Android**: Verfügbar im [Google Play
  Store](https://play.google.com/store/apps/details?id=com.voltfracht.app).

* **Kontosynchronisation**: Ein einziges Konto (Google-, Apple- oder
  E-Mail-Login) synchronisiert deine Flotte, dein Kapital und deinen
  Fortschritt nahtlos zwischen Browser und mobilen Apps. Du kannst auch
  sofort als Gast ohne Kontoerstellung starten.

* **Gast-Konto sichern**: Ein Gast-Konto hängt nur an der Sitzung deines
  Geräts — bei App-Neuinstallation, Gerätewechsel oder abgelaufener Sitzung
  ist der Zugang weg und nicht wiederherstellbar. Sichere es in einer Minute
  unter **Einstellungen → „Gast-Konto"** (E-Mail verknüpfen).

* **Monetarisierung & Datenschutz**: VoltFracht ist komplett kostenlos.
  Fortschritt ist freiwillig. Optionale Coin-Pakete sowie die Abos
  **PRO (4,99 €/Monat)** und **PRO+ (14,99 €/Monat, seit 0.19)** sind
  verfügbar — Details siehe
  [Premium, Coins & Booster](../06-economy/premium.md),
  [Wirtschaft & Fair-Play](../06-economy/fair-play.md) und
  [Release-Protokoll](../08-references/changelog.md).
  Das Spiel ist bewusst **werbefrei**, und Fortschritt ist ohne Zahlung
  erreichbar: Über 50 % der Top 100 haben bislang nie etwas für das Spiel
  ausgegeben.
  Das Spiel sammelt keine persönlichen Benutzerdaten von Mobilclients.

* **Hilfe & Fehler melden**: Häufige Fragen und wie du Probleme meldest, siehe
  [FAQ](../90-faq/index.md).

---

## 2. Onboarding & Auswahl des Heimatdepots

Beim Start deines Unternehmens wählst du eine Heimatdepot-Stadt (siehe
[Städte- & Länder-Referenz](../08-references/cities.md)) und ein Heimatland:

### Die Nachbarländer-Regel

In VoltFracht gewährt das Freischalten deines ersten Landes automatisch
operativen Zugang zu diesem Land **plus allen direkt angrenzenden
Nachbarländern**. LKWs können dabei auch **durch nicht freigeschaltete Länder
fahren**, solange Start und Ziel freigeschaltet sind — Aufträge können in
nicht freigeschalteten Ländern aber nicht angenommen oder abgeliefert werden.
Ein neues Land lässt sich nur freischalten, wenn es an ein bereits
freigeschaltetes Land grenzt. Details und Kosten siehe
[Länder-Freischaltungen](../08-references/country-unlocks.md).

!!! tip "Optimaler Startstandort: Deutschland"
    Bei der Wahl deines Start-Heimatdepots gilt **Deutschland** als mit Abstand
    die beste Wahl. Da Deutschland Grenzen mit **9 Nachbarländern** teilt
    (Dänemark, Polen, Tschechische Republik, Österreich, Schweiz, Frankreich,
    Luxemburg, Belgien und Niederlande), gewährt die Auswahl eines deutschen
    Heimatdepots sofortigen Zugang zu 10 europäischen Nationen ab Tag eins,
    ohne Coins oder Kapital für neue Grenzen ausgeben zu müssen (siehe
    [Länder-Freischaltungen](../08-references/country-unlocks.md)).

### Parkregeln für LKWs

LKWs können nicht im „Nirgendwo" parken — ein **bekannter Standort** (Depot
in einer Stadt oder Ladesäule) ist Voraussetzung, damit ein LKW wieder
losgeschickt werden kann. Beim Abbruch einer Tour orientiert sich das
Fahrzeug an der nächsten [Ladesäule](../02-mechanics/routing-charging.md),
die es ohnehin angefahren hätte.

---

## 3. Erste Schritte & Startkapital-Strategie

### Startstrategie: Nicht warten!

Dein Unternehmen beginnt mit einem einzelnen 7,5-Tonner-E-LKW in deinem
Heimatdepot und einem Startgeldbetrag.

!!! tip "Empfehlung des Entwicklers"
    Warte nicht untätig, bis dein erster LKW seine Fahrt beendet hat! Nutze dein
    Startkapital sofort für einen 2. oder 3. LKW der
    [7,5-t-Klasse](../03-vehicles/trucks/7.5t/index.md) — alle Modelle in der
    [LKW-Übersicht](../03-vehicles/trucks/index.md). Mehrere aktive Fahrzeuge
    von Anfang an beschleunigen den Geldfluss und steigern dein Unternehmen
    viel schneller.

### Anfängerbonus (+10 %)

Alle neu registrierten Unternehmen erhalten einen **+10 %-Anfängerbonus** auf
den Basisauszahlung jedes abgeschlossenen Auftrags für ihre **ersten 7 Tage**.
Dieser Bonus wird automatisch zu den Auszahlungen addiert und in deinen
Finanzprotokollen aufgeschlüsselt.

### Leveln & Depot-Erweiterung

* **Unternehmens-Leveln**: Der Kauf zusätzlicher Depot-Stellplätze erhöht dein
  Unternehmenslevel (z. B. die Ausgabe von €250'000 für einen 2.
  Depot-Stellplatz erhöht dein Konto auf Level 2) — Details siehe
  [Tagesziele](../02-mechanics/the-daily-goals.md) und
  [Reise von Level 1 bis 10](../02-mechanics/progression-guide.md).

* **Depot-Stellplätze**: Die Depotkapazität begrenzt die Anzahl aktiver,
  dispatchbarer LKWs (siehe [LKW-Übersicht](../03-vehicles/trucks/index.md)).
  Nicht benötigte Fahrzeuge können in **der
  [Halle](../05-fleet/depot-hall.md)** eingelagert werden, um Depot-Stellplätze
  freizugeben, ohne sie zu verkaufen (Verkauf siehe
  [Gebrauchtwagenmarkt](../05-fleet/marketplace.md)).

* **[Länder-Freischaltungen](../08-references/country-unlocks.md)**:
  Nachbarländer freischalten kostet Coins — jedes weitere Land kostet mehr.
  Erst danach erscheinen Aufträge von dort und dorthin in der Börse, und du
  kannst dein Depot in diese Länder verlegen.

* **[Tonnage-Freischaltungen](../03-vehicles/index.md)**: Höhere Tonnagen
  erlauben schwerere Aufträge und größere LKW im Shop — Details und Kosten
  siehe [Flotten-Freischaltungen](../05-fleet/fleet-unlocks.md). Die
  Freischaltung ist dauerhaft und wird mit Coins bezahlt; ein LKW dieser
  Klasse muss danach noch gekauft werden.

---

## 4. Grundlagen des Dispatching-Prozesses

```mermaid
flowchart LR
    A["Fracht<br/>aus 'Aufträge' auswählen"]
    B["Autonome Fahrt<br/>& Auto-Laden"]
    C["Auszahlung & Fortschritt<br/>Geld, Coins & XP"]

    A --> B --> C
```

1. **Fracht auswählen**: Öffne die **Aufträge** in der
   [Frachtbörse](../02-mechanics/freight-exchange.md), filtere nach
   Tonnageklasse oder Frachttyp und bewerte die Auszahlung im Verhältnis zur
   Route-Distanz (siehe auch [Deals](../02-mechanics/deals.md)).

2. **LKW entsenden**: Sobald zugewiesen (Reihenfolge siehe
   [Tour-Queue](../02-mechanics/tour-queue.md)), navigiert der LKW autonom
   durch reale Straßennetzwerke und berechnet erforderliche
   [Ladestopps](../02-mechanics/routing-charging.md) basierend auf Nutzlast und
   Batteriekapazität.

3. **Auszahlungen einsammeln**: Bei Ankunft erhält dein Konto die
   Frachtauszahlung, Coins und Erfahrungspunkte (siehe
   [Tagesziele](../02-mechanics/the-daily-goals.md)).
   Investiere die Einnahmen in neue LKW-Modelle (siehe
   [LKW-Übersicht](../03-vehicles/trucks/index.md)), höhere Tonnage-Lizenzen
   oder Depot-Erweiterungen.

!!! info "Zeitmaßstab: 20-fache Echtzeit"
    Die Simulation läuft mit **20-facher Echtzeit-Geschwindigkeit** — ein
    Spieltag vergeht in etwa 72 echten Minuten.

---

Die Echtzeit-Daten hinter dem Spiel (Ladesäulen, Strompreise, Routing,
Verkehr, Topografie, Wetter) beschreibt die
[Echtwelt-Datenintegrations-Engine](real-world-data.md).
