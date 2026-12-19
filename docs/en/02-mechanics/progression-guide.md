# The Journey from Level 1 to 10 - A Highly Opinionated Guide

A guided path through game progress — from the first trip to a large fleet.
Details live on the linked pages. Currently only level 1 is fleshed out; the
rest follows step by step.

Read the **level section completely before acting on it** to get the full
picture — the individual steps build on each other.

This guide is based on game version **0.22.433 (2026-12-19)**; later
updates may change details — the in-game display is authoritative.

## Level 1: Start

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
  31 countries). Trucks need a known location (depot or charging station)
  before they can be dispatched again.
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
  **€250'000 as soon as possible** — you need it for the 2nd depot slot
  (next point).
* **Up-leveling: extend the depot.** To reach the next company level, the
  depot must be extended — every additional depot slot raises your level
  directly (e.g. the 2nd slot costs €250'000 and takes you to Level 2).
  Details see [depot & hall](../05-fleet/depot-hall.md).

!!! info "Known bug: Hall"
    A truck stored in the Hall currently sees no orders —
    see [freight exchange](freight-exchange.md).

## Level 2: 4 active trucks & the driver system

* **Reaching Level 2:** expand the depot to the **4th slot** (€250'000) —
  that takes you to Level 2 with **4 simultaneously active trucks** (details
  see [depot & hall](../05-fleet/depot-hall.md)). Fill all 4 slots right away
  with cheap 7.5 t trucks (e.g. Kanto Sprint E, €65'000).
* **New from Level 2: drivers** (from the 4th slot). The first is free, each
  further one costs 25 % more than the previous (€25'000 / €31'300 /
  €39'100 …). **Only as many drivers as slots** — at Level 2 that's 4: never
  more trucks drive at the same time than you have slots, and a driver only
  earns while driving.
* **Whom to hire:** In the driver market (a new driver every hour, each offer
  lasts 24 h) look for **inclinations in `tonnage:7.5` / `cargo:standard` /
  home country `country:de`** (halved training time, higher point limit) and
  **no aversions** there (doubled time, limit only 3). Prefer the **allrounder**
  archetype (3 inclinations, 0 aversions). High starting points are instant
  bonus — a German driver starts with 10 points in `country:de` (= +10 % on
  deliveries to Germany, free).
* **Train drivers in: `cargo:standard`.** Every order counts up to three
  qualifications (tonnage, cargo, country) — 1 point = +1 % on the base
  price. At Level 2, **"Standard" (tarpaulin)** matches every single order
  and the qualification stays valid after the 18 t switch — so put all early
  training points here (point n costs €2'000 × n² and 0.5 h × n²; with 7.5 t
  orders at ~€300–600 only the first 1–2 points pay off). **Only if most
  deliveries go to Germany:** `country:de` instead — starts at 10 points
  (+10 %), expandable up to 20 points (+20 %). Don't waste points on
  `tonnage:7.5` or aversions. Without a subscription there is only 1
  training slot — points run one after another. Assign every trip to a free
  trained driver (otherwise the standard driver drives, who brings nothing).
* **Pick orders by €/h, not by €/km:** what counts is
  `€/h = payout / estimated total hours of the job` — total hours = deadhead
  + driving time (average **~70 km/h game time**) + **30 game-min loading and
  30 unloading** (flat, regardless of cargo) + planned charging stops. Short
  regional routes therefore beat long hauls per hour, even when their €/km
  is lower (see [freight exchange](freight-exchange.md)).
* **Stay local:** orders starting in the truck's city have no deadhead and are
  therefore almost always the best pick; cities with the highest local €/h
  are worth deliberately moving toward (details see
  [routing & charging](routing-charging.md)).
* **No deals at Level 2:** every handshake costs **5 coins (★)** — you need
  the coins for more important things (e.g. the 18 t unlock) and the money for
  the next slot. Negotiating only pays off from later levels (details see
  [deals](deals.md)).
* **Factor in charging stops:** each charging stop costs about **€50** and
  considerable time; the route planner inserts mandatory stops automatically.
  Charging stops and their cost belong in the €/h calculation. Occupied
  charging stations (all plugs taken) cause waiting times — the route then
  heads for the next free station.
* **Save coins from daily goals** instead of spending them early: the
  [daily goals](the-daily-goals.md) pay ★ — that's the coin source for the
  first tonnage unlock (**18 t for ★1'000**, see
  [fleet unlocks](../05-fleet/fleet-unlocks.md)), which brings more and
  better-paying orders into the exchange.
* For PRO+ subscribers: in parallel, fill the [tour queue](tour-queue.md)
  per truck once the truck is on the road anyway.
* **Next goal:** 5th slot (Level 3, €500'000) — the € costs double per slot,
  see [depot & hall](../05-fleet/depot-hall.md).

!!! info "Calculating €/h yourself — worked example"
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
    (Game time runs 20× real time: 1 game hour ≈ 3 real minutes.)

## Level 3

_Work in progress — coming later._

## Level 4

_Work in progress — coming later._

## Level 5

_Work in progress — coming later._

## Level 6

_Work in progress — coming later._

## Level 7

_Work in progress — coming later._

## Level 8

_Work in progress — coming later._

## Level 9

_Work in progress — coming later._

## Level 10

_Work in progress — coming later._

---

Reference: [Daily Goals](the-daily-goals.md) ·
[changelog](../08-references/changelog.md) (what came when).
