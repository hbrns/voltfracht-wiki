# The Journey from Level 1 to 10 - A Highly Opinionated Guide

A guided path through game progress — from the first trip to a large fleet.
Details live on the linked pages. Levels 1–3 are currently fleshed out;
levels 4–10 follow step by step.

Read the **level section completely before acting on it** to get the full
picture — the individual steps build on each other.

This guide is based on game version **0.22.433 (2026-12-19)**; later
updates may change details — the in-game display is authoritative.

## Level 1: All New

The best way to start:

* **Back up a guest account** (if you start as guest): a guest account
  is tied to the device session only — back it up via
  **Settings → "Guest Account"** (link an email), otherwise access is
  lost on reinstall.
* **Pick your home country: Germany.** Germany borders 9 neighboring
  countries, so with a German home depot you have access to 10 nations
  from day one without spending coins (details and later costs see
  [Country Unlocks](../08-references/country-unlocks.md): with a DE start
  only 21 purchases for ★11'970 instead of ★21'170).
* **Don't want to be based in Germany?** Still select Germany and any
  German town first — once that went through, go to **Settings** and
  change the depot location to the country and town you really want — see
  [Cities & Countries Reference](../08-references/cities.md). While
  you're at it, fill in an **introduction for your company** in Settings.
* **Pick your home depot city.** Choose a city with good charging
  coverage from the
  [Cities & Countries Reference](../08-references/cities.md) (104 cities in
  31 countries) — [Chargers by City](../08-references/hpc.md) ranks them by
  total charging power. Trucks need a known location (depot or charging
  station) before they can be dispatched again.
* **First vehicle.** You start with a single 7.5 t e-truck in your home
  depot plus starting cash. The
  [7.5 t class](../03-vehicles/trucks/7.5t/index.md) is unlocked free from
  the start.
* **Buy a 2nd and 3rd truck right away: Kanto Sprint E, €65'000.** The
  [Kanto Sprint E](../03-vehicles/trucks/7.5t/kanto-sprint-e.md) is the
  cheapest shop truck in the class and at 58 kWh/100 km the most
  efficient — that lowers energy cost per trip. 140 kWh battery, 241 km
  range, 100 kW charging power are enough for regional starter routes
  (80 km/h). Don't wait for the first return trip: multiple active
  vehicles accelerate cash flow from the start (developer recommendation).
  Alternatives:
  [Volta City 7](../03-vehicles/trucks/7.5t/volta-city-7.md) €75'000,
  [Elara eCity 7](../03-vehicles/trucks/7.5t/elara-ecity-7.md) €85'000,
  [Alpin E-D 7](../03-vehicles/trucks/7.5t/alpin-ed-7.md) €95'000 — more
  range (up to 313 km), but higher price and consumption (64–68 kWh/100 km).
* **Grab the beginner bonus: +10 %** on every payout during your first
  7 days — automatic, itemized in your financial logs.
* **Make money — no coins, no deals.** Don't spend coins and don't close
  any [deals](deals.md). If you want to spend real money:
  buy coin packs or optionally subscribe to **PRO/PRO+**
  ([Premium, Coins & Boosters](../06-economy/premium.md)). Focus on local
  runs in your home country and neighboring countries and pick jobs with
  the best **€/km** (payout relative to route distance, see
  [freight exchange](freight-exchange.md)). Goal:
  **€250'000 as soon as possible** — you need it for the 4th depot slot
  (first expansion; the 3 starting slots are free).
* **Up-leveling: extend the depot.** To reach the next company level, the
  depot must be extended — every additional depot slot raises your level
  directly (e.g. the 4th slot costs €250'000 and takes you to Level 2).
  Details see [depot & hall](../05-fleet/depot-hall.md).

## Level 2: The Driver System

* **Reaching Level 2**: expand the depot to the **4th slot** (€250'000) —
  that takes you to Level 2 with **4 simultaneously active trucks** (details
  see [depot & hall](../05-fleet/depot-hall.md)). Fill all 4 slots right away
  with cheap 7.5 t trucks (e.g. Kanto Sprint E, €65'000).
* **Drivers**: additionally from Level 2. The first driver is free, each
  further one costs 25 % more than the previous (€25'000 / €31'300 /
  €39'100 …). **Only as many drivers as slots** — at Level 2 that's 4: never
  more trucks drive at the same time than you have slots, and a driver only
  earns while driving.
* **Whom to hire**: In the driver market (a new driver every hour, each offer
  lasts 24 h) look for **inclinations** in `tonnage:7.5` / `cargo:standard` /
  home country `country:de` (halved training time, higher point limit) and
  **no aversions** there (doubled time, limit only 3). Prefer the
  **allrounder** archetype (3 inclinations, 0 aversions). High starting points
  are instant bonus — a driver with home country Germany starts with 10 points
  in `country:de` (= +10 % on deliveries to Germany, free).
* **Train drivers** in: `cargo:standard`. Every order counts up to three
  qualifications (tonnage, cargo, country) — 1 point = +1 % on the base
  price. At Level 2, **Standard** matches every single order and the
  qualification stays valid even after the 18 t switch. So put all early
  training points here (point n costs €2'000 × n² and 0.5 h × n²; with 7.5 t
  orders at ~€300–600 only the first 1–2 points pay off). If most deliveries
  go to Germany: you may optionally train `country:de` instead — starts at 10
  points (+10 %), expandable up to 20 points (+20 %). Don't waste points on
  `tonnage:7.5` or aversions. Without a subscription there is only 1 training
  slot — points run one after another. Assign every trip to a free trained
  driver (otherwise the standard driver drives, who brings nothing).
* **Pick orders by €/h**, not by €/km: what counts is
  `€/h = payout / estimated total hours of the job`. Total hours = deadhead +
  driving time (average ~70 km/h game time) + 30 game-min loading and
  30 unloading (flat, regardless of cargo) + planned charging stops. Short
  regional routes therefore beat long hauls per hour, even when their €/km
  is lower (see [freight exchange](freight-exchange.md)).
* **Stay local**: orders starting in the truck's city have no deadhead and are
  therefore almost always the best pick; cities with the highest local €/h
  are worth deliberately moving toward (details see
  [routing & charging](routing-charging.md)).
* **No deals** at Level 2: every handshake costs **5 coins (★)**. You need
  the coins for more important things (e.g. the 18 t unlock) and the money for
  the next slot. Negotiating only pays off from later levels (details see
  [deals](deals.md)).
* **Factor in charging stops**: each charging stop costs about **€50** and
  considerable time; the route planner inserts mandatory stops automatically.
  Charging stops and their cost belong in the €/h calculation. Occupied
  charging stations (all plugs taken) cause waiting times — the route then
  heads for the next free station.
* **Save coins** instead of spending them early: the
  [daily goals](the-daily-goals.md) pay ★ — that's the coin source for the
  first tonnage unlock (**18 t for ★1'000**, see
  [fleet unlocks](../05-fleet/fleet-unlocks.md)), which brings more and
  better-paying orders into the exchange.
* For PRO+ subscribers: in parallel, fill the [tour queue](tour-queue.md)
  per truck once the truck is on the road anyway.
* **Next goal**: Level 3 (5th slot, €500'000). The € costs double per slot,
  see [depot & hall](../05-fleet/depot-hall.md).

!!! tip "Calculating €/h yourself — An Example"
    €/h is **not** a selectable filter or sort value in the exchange.
    Quick estimate per order:

    `€/h ≈ payout ÷ (km ÷ 70 + 1 + charging time)`

    (km = route + deadhead; +1 = 1 game-hour loading + unloading;
    charging time only for planned charge stops; 70 km/h = average game speed.)

    **Example** (truck in the city, no deadhead):

    * Order A: 100 km, €450 → 100 ÷ 70 ≈ 1.4 h + 1 h = 2.4 h →
      450 ÷ 2.4 ≈ **185 €/h** (€4.50/km)
    * Order B: 250 km, €1'000 → 250 ÷ 70 ≈ 3.6 h + 1 h = 4.6 h →
      1'000 ÷ 4.6 ≈ **219 €/h** (€4.00/km)

    B has the worse €/km but the better €/h — pick B.

    By the way: game time runs 20× faster than real time:
    1 game hour ≈ 3 real minutes.

## Level 3: The Used-Vehicle Market

* **Reaching Level 3**: expand the depot to the **5th slot** (€500'000) —
  that takes you to Level 3 with **5 simultaneously active trucks** (details
  [depot & hall](../05-fleet/depot-hall.md)). Best fill the 5th slot with a
  used truck (next point).
* **Used-vehicle market**: new from Level 3. You can list your own trucks
  (listing runs 7 days, the game keeps a 5 % commission) and buy used trucks —
  **usually cheaper than new prices**. Hall-stored trucks can be listed and
  free their slot immediately; buyers can buy directly into the Hall when all
  depot slots are full. Details see
  [used-vehicle market](../05-fleet/marketplace.md).
* **Buy a hall slot**: buy one hall slot (price shown in-game, details see
  [depot & hall](../05-fleet/depot-hall.md)), so you can list a 7.5 t truck on
  the used-vehicle market and put the bought 18 t truck into the depot without
  waiting for the sale.
* **Join a syndicate**: join a syndicate and drive **at least one tour stage**
  daily. Apply to a syndicate and drive the daily Tour through Europe
  (20 stages, Tasks → Syndicate tab). Drive at least one stage per day.
  Milestones at 5/10/15/20 stages pay **€ and ★**. Claim bonuses at the
  latest by the end of the day. Details see
  [syndicates](../07-syndicates/index.md) and
  [Tour through Europe](../07-syndicates/tour-through-europe.md).
* **18 t class**: unlock the 18 t class with **★1'000** from the saved coins
  (see [fleet unlocks](../05-fleet/fleet-unlocks.md)). This adds 18 t orders
  to the exchange: standard rate 0.52 €/t-km = ~€9.40/km at 18 t versus
  ~€3.90/km at 7.5 t (see [freight exchange](freight-exchange.md)). Buy your
  first 18 t truck, preferably used on the market, otherwise e.g.
  [Voltex Cargo Pro](../03-vehicles/trucks/18t/voltex-cargo-pro.md) €195'000
  (480 kWh, 457 km range, 105 kWh/100 km — noticeably higher consumption than
  7.5 t, but more payload per trip).
* **Drivers**: still **only as many drivers as slots** — now 5. The
  qualifications trained so far (`cargo:standard`, `country:de`) carry over
  unchanged. Keep training.
* **Otherwise as in Level 2**: pick orders by €/h (info box above), stay
  local, factor in charging stops (~€50). **Still no deals** — save coins
  for the next unlock (26 t, ★2'000).
* **Next goal**: Level 4 (6th slot, €1'000'000) — see
  [depot & hall](../05-fleet/depot-hall.md).

!!! alert "Known behavior: Hall"
    A truck stored in the Hall sees no orders — see
    [freight exchange](freight-exchange.md).

## Level 4: First Cargo Groups

From 18 t on, cargo-group licenses add extra orders to the
exchange (the 7.5 t class carries Standard only). Order by rate per
coin: general cargo ★250, wood ★300, containers ★350, refrigerated ★400 —
hazardous ★800 (best rate) last.

A more detailed guide is coming soon.

## Level 5: The 26 t Class

Unlock the 26 t class for ★2'000 and move more trucks to 26 t
(standard rate 0.52 €/t-km = ~€13.50/km at 26 t).

A more detailed guide is coming soon.

## Level 6: Last Coin Slot

The 8th slot (€4'000'000) is the last one that can be bought with
coins — from the 9th slot on, expansion is €-only.

A more detailed guide is coming soon.

## Level 7: The 40 t Class

From the 9th slot (€8'000'000) expansion is €-only. Unlock the 40 t
class for ★3'500 (~€20.80/km standard at 40 t).

A more detailed guide is coming soon.

## Level 8: Outer Depots

From Level 8, open an external depot where the charging infrastructure is
poor — too few chargers, regular queues, no HPC, only ≤100 kW chargers
(first €2'000'000, then €2'000'000 + N × €1'000'000). Trucks start where
they stand. See [Chargers by City](../08-references/hpc.md) for charger
density per city and a map.

A more detailed guide is coming soon.

## Level 9: The 44 t Class

Unlock the 44 t class for ★6'000 (~€22.90/km standard at 44 t) — heavy
semi-trailers pay most per trip on long hauls.

A more detailed guide is coming soon.

## Level 10: The Endgame

12th slot (€64'000'000) = Level 10: 12 simultaneously active trucks and
120 t heavy haulage. 24 outer depots. The max fleet.

A more detailed guide is coming soon.
