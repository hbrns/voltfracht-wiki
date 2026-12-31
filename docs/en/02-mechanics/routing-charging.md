# Routing & Charging Mechanics

In VoltFracht, your electric trucks navigate European road networks
autonomously once dispatched. Successful logistics dispatching relies on
understanding how battery state-of-charge (SoC), topography, weather, and
charging station availability interact along the route.

---

## 1. Autonomous Route Planning & [OSRM](../01-getting-started/real-world-data.md)

VoltFracht utilizes a self-hosted Open Source Routing Machine (OSRM) server
to calculate real-world truck paths across 31 European nations.

* **Turn-by-Turn Navigation**: Trucks follow real road geometry rather than
  straight-line distances.

* **Live Traffic Delays**: Real-time traffic feeds from HERE Technologies adjust
  estimated travel durations and introduce congestion delays.

* **Automatic Stop Selection**: The routing engine calculates energy demand
  and places mandatory charging stops before the vehicle's battery depletes.

---

## 2. Battery State-of-Charge & Energy Physics

A vehicle's effective driving range is dynamically calculated based on three
core physical factors:

**Factor · Primary Driver · In-Game Simulation Effect**

- **Payload Weight** — Cargo [tonnage class](../03-vehicles/index.md)
  (7.5t–44t) — Heavier freight increases energy consumption per kilometer.

- **SRTM Topography** — Mountain pass elevation data — Uphill climbs drain
  battery power rapidly; downhill sections recuperate energy.

- **Weather Cycle** — Daily temperature fluctuations — Extreme cold or heat
  increases internal battery resistance and HVAC power draw.

### Mountain Elevation (SRTM)

Using NASA Shuttle Radar Topography Mission elevation models, driving over
mountain passes like the Alps or Pyrenees consumes up to double the normal
kWh per kilometer during climbs. Conversely, steep descents trigger
regenerative braking, feeding electricity back into the battery pack.

### Temperature & HVAC Impact

The internal weather engine simulates real European daily temperature cycles.
Low ambient temperatures reduce chemical battery efficiency and require
battery pre-heating, while hot summer days trigger high cooling demands. Both
extremes shorten the vehicle's maximum range between charges.

---

## 3. Charging Infrastructure & OpenChargeMap

VoltFracht maps over 12'000 real-world European charging locations and 58'000
charge points using OpenChargeMap infrastructure data.

### Charging Power & Speeds

Charging stations offer varying maximum power outputs ranging up to 600 kW.
A higher kilowatt output significantly reduces the time your truck remains
stationary at a charging station.

### Live Plug Status & Queueing

Every charging location tracks real-time plug occupancy:

* **Free Plugs**: The truck hooks up immediately and begins charging.
* **Occupied Plugs**: If all plugs are busy upon arrival, the truck enters a
  waiting queue with a live countdown timer until a charging bay opens.
* **Queue order**: The servers process trucks in the order they are received
  for charging — **not** by number or arrival time; the order is random and
  can change on every restart. Newly bought trucks go to the back of the
  queue until their next charge.
* **Empty battery (update 2026-12-06)**: A truck with an empty battery waits
  at the charger instead of being shuttled back and forth between two
  occupied ones.
* **Small stations**: Since the update, small stations have at least
  **4 charging bays**.
* **Route planning**: Full chargers are avoided more strongly than before;
  chargers are spread more broadly in the configuration so that not all
  forwarders crowd the same chargers on main routes.

### Quick Handling (Plug Selection, since 0.22)

When dispatching and queueing, you are briefly asked:

* **"Which plug fits this charger?"** — pick the correct plug at the
  charging station.
* **"Which gate does the truck take?"** — at the depot, choose the free
  gate (tip: tap the free gate).

One correct tap is enough — the tour then starts automatically.

### Configurable Wait Time

Under **Settings → "Wait at occupied station"** you set how long a truck
waits at an occupied charger: **5, 15, 30, or 60 real minutes** (default:
30). At the game's **20× time scale** that is roughly **2, 5, 10, or 20
game hours**.

If the wait time runs out, the truck drives on **without charging** — the
charging cost planned for that stop is refunded, and if the battery is not
enough for the remaining route, limp mode takes over.

!!! tip
    Shorter waiting is not automatically better: the truck then leaves
    earlier *uncharged*, which can make the next charger unreachable.
    While it waits, tap the station in the route view and pick another
    one — that is more reliable than waiting for the replanner.

### Reference: charging time at a 50 kW charger

Biggest battery in the game: **905 kWh** — the
[Frost 40t 2026](../03-vehicles/trucks/40t/frost-40t-2026.md) (see the
[truck overview](../03-vehicles/trucks/index.md)). From **20% to 80%** that
is 60% = **543 kWh**. At a **50 kW charger** (constant power) that takes
**543 ÷ 50 = 10.86 real hours** (≈ 10 h 52 min). At the game's **20× time
scale** that equals **≈ 217 game hours**, i.e. **just over 9 game days**.

### Your Own Charging Stops & Replanning

* **Your own stops are preserved**: A stop you have touched (charger swapped
  or charge target changed) stays in the route list and is not overwritten
  when replanning — neither manually nor by the automatic replanner. The
  planner only adds an extra charger if needed.

* **Remove stop**: Redundant custom stops can be deleted via "Remove stop"
  without rebuilding the route; the planner only refuses when the stop is
  actually needed, and tells you why.

* **Replanning (app 0.22.460):** All chargers within a 10 km radius of the
  planned stop are listed, even when the range gets tight; a stop reachable only
  in limp mode is marked red. The planner also spreads only between chargers
  of similar power (developer, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1545216733835436094/1587810506679517285)).

* **Full charger after waiting (0.21.129)**: If a charger is full and the wait
  limit has expired, the truck now drives to a reachable charger nearby
  instead of rolling into limp mode; if none is reachable, it takes the
  nearest one. Consumption while waiting is calculated like while driving
  (including the temperature at the location).

* **SoC reserve when replanning**: At very low charge levels (10–15 %), the
  route list calculates the arrival at a charger more optimistically than
  the planner — the planner deliberately keeps a small reserve and tends to
  plan a stop for it. You deliberately cannot drive down to 1 % empty; the
  reserve keeps planning more stable against unexpected situations.

### Charge Target (per truck, trip & stop)

Every truck has a **charge target** that applies whenever a route is planned
(**90 % by default**). While planning a trip you can override it for that
trip and for each charging stop individually: tap the stop in the timeline to
reveal its slider. Releasing the slider replans the route, so you
immediately see whether a stop disappears. Each stop shows the state of
charge on arrival, the target (e.g. SOC 12 % → 90 %) and the outside
temperature there — temperature changes along the way, by place AND by time
of day.

### ENTSO-E Electricity Costs

Charging expenses are calculated dynamically based on daily spot market
electricity prices provided by ENTSO-E. Charging in countries with high
spot prices directly increases operational expenses and reduces profit
margins.

### Ferries & Game Time

* **Ferry port treated as destination (since 0.18.394)**: Before the crossing,
  the truck only charges to the level needed to reach the port, not to the set
  charge target — resulting in short stops right before the ferry and
  recharging right after departure.

* **Missing ferries in map data**: Rostock–Gedser and Puttgarden–Rødby are not
  in the map data; the planner routes via Jutland. There is currently no ferry
  between Sweden and Finland — trucks drive over land around the Gulf of
  Bothnia (via Haparanda). A ferry overhaul is announced but not yet
  implemented as of 0.22 (as of 2026-12-16). The ferry from Larvik is also
  missing: trucks drive to Kristiansand even when starting in Larvik (as of
  2026-12-29; fix announced with the next map update, date open — developer,
  [Discord](https://discord.com/channels/1544449529728860241/1587519204364394637/1587579355268124785)).

* **Game time**: At 20× speed, one in-game day takes **72 minutes** of real
  time.

### Ideal Time vs. Real Time

The **ideal time** is a pure rule of thumb: distance divided by **80 km/h**,
plus **30 minutes of loading** and — if the truck first has to drive to the
pickup location — the deadhead leg at 80 km/h as well. Traffic jams, speed
limits and charging stops are not included. In practice, a tour therefore
usually takes about **1.5×** the ideal time, because the truck spends much of
the time at the charger. The game shows the **real route including charging
stops and traffic** as "until delivery".

---

## 4. Low power (Map-Off Battery Saver)

To optimize your device performance and battery consumption during long game
sessions, VoltFracht features **Low power** mode.

* **Map Disabling**: Toggling low power turns off intensive 3D map rendering vs.
  map on.

* **"No animation" (since 0.22):** third option under **Settings → Map**,
  between "Map on" and "Power saver" — the map stays visible but saves
  significant GPU power (developer note of 2026-12-23,
  [Discord](https://discord.com/channels/1544449529728860241/1577709360858271745/1585234144525426781)).

* **Client Performance**: Drastically reduces GPU/CPU workload and battery
  drain on mobile devices and web browsers.

* **Background Simulation**: Trucks continue driving, charging, and earning
  revenue with full precision while low power mode is active.
