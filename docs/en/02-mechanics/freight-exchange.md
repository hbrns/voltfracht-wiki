# Freight Exchange & Cargo Systems

The **Orders** Freight Exchange is the central marketplace where
dispatchers evaluate and accept logistics contracts across Europe.

---

## Order Mechanics & Availability

Every contract listed on the exchange displays payload requirements, cargo
type, departure, destination, distance, and financial yields.

* **Independent Job Lists**: Since update 0.17, accepting an order removes it
  only from your own exchange view, preventing order sniping by others.

* **Beginner Payout Boost**: New companies receive a +10% bonus on base rates
  for their first 7 days.

* **PRO Member Advantages**: Active [PRO](../06-economy/premium.md) subscribers
  earn a +25% score bonus on
  completed runs.

* **Availability Timer**: The bar at the bottom of an order shows how long it
  stays available; price, coins and bonuses are listed on the right. A 7.5 t
  order stays listed for 4–8 game hours (12–24 real minutes), heavier ones
  8–16 game hours (24–48 real minutes); the pool refreshes about every half
  hour.

* **Order pool**: The server-side pool holds 3'500 orders (previously 3'000) so
  that smaller companies have enough choice.

* **Syndicate tours**: Daily syndicate tours appear directly in the
  **Tasks → Syndicate** tab (all 20 stages with unlock hints) — no need to
  search the exchange. Details see
  [Syndicates & Weekly Challenges](../07-syndicates/challenges.md).

* **Seasonal Event Cargo**: Event cargo (e.g. [Halloween
  pumpkins](../04-events/index.md)) can be
  hauled without a license while the event is running.

### Bonus Calculation

Deal percentages, the syndicate bonus and the driver bonus each apply to the
order's **base price** (the amount shown on the exchange) and are added side by
side, not compounded. Charging costs do not reduce the base.

**Example:** order €10,000 + deal 20 % (€2,000) + syndicate 5 % (€500) +
driver 3 % (€300) = **€12,800**.

If the **"double earnings"** booster is active, the base price is doubled — but
the bonuses still apply to the original base price. On the delivery receipt,
each bonus appears as its own line.

---

## The Three Order Visibility Filters

Visible orders on your freight exchange are governed by three independent
filter criteria:

1. **Tonnage Capacity**: Your truck's [payload class](../03-vehicles/index.md)
   must match the job.

2. **Cargo Group License**: You must possess the license for the cargo type.
3. **Country Access**: Both origin and destination must be in unlocked
   nations.

---

## Tonnage Classes

Vehicles and freight contracts fall into six primary weight classes:

**Class · Gross Weight · Ideal Operating Role**

- **7.5t** — Light Distribution — Urban delivery & regional starter runs
- **18t** — Medium Haul — Regional distribution & event transport
- **26t** — Heavy Rigid — Inter-city logistics & medium haulage
- **40t** — Articulated Semi — Long-distance cross-border logistics
- **44t** — Articulated Heavy Semi — Long-distance cross-border heavy logistics

- **120 t** — Heavy Haulage (since 0.22) — tractor with two escort vehicles,
  slower but better paid

---

## Cargo Categories & Licenses

Unlocking additional cargo licenses is the most effective way to increase
the number of available profitable orders:

* **Standard** Cargo: Unlocked by default for all starting fleets.
* **Container**: Container transport.
* **General Cargo**: General cargo transport.
* **Hazmat**: Specialized hazardous cargo.
* **Liquid**: Tanker logistics for liquid freight.
* **Machinery**: Machinery transport.
* **Refrigerated**: Temperature-controlled transport.
* **Timber**: Specialized timber transport.
* **Seasonal & Event Cargo**: Limited-time freight like Halloween pumpkins.

---

## Per-Location Order Guarantee (as of November 2026)

The server checks every tick whether each location of an active player has
one short and one long tour per payload class — two of each if the exchange
is not full. If something is missing, it is refilled immediately.

An empty order list therefore almost always has one of the three filters as
its cause, not the general pool:

* The guarantee is per city and tonnage class, not per player. If several
  other players' trucks are parked there, you share the same orders.

* From 18 t upwards, every cargo group counts as "present", even if you have
  not unlocked it yet — the guarantee is then fulfilled, but your filtered
  list stays empty.

* Short tours go to the four nearest cities; those can be abroad and are
  filtered out if the country is not unlocked.

* What counts is the place where the truck will be free next (destination of
  the current trip or end of the tour chain). A truck at a charging station
  has no location that counts.

* Example Denmark: only two cities in the game; from Copenhagen, two of the
  four nearest neighbors are Swedish — unlocking Sweden therefore opens half
  the neighborhood and with it the missing return freight.

---

## Cargo Group Distribution (as of 2026-11-11)

| Cargo group | Share at 7.5 t | Share from 18 t | Share across all orders |
| :--- | :--- | :--- | :--- |
| Standard | 100 % | 42 % | 62.3 % |
| General cargo | 0 % | 16 % | 10.4 % |
| Timber | 0 % | 9 % | 5.9 % |
| Container | 0 % | 8 % | 5.2 % |
| Refrigerated | 0 % | 8 % | 5.2 % |
| Liquid | 0 % | 6 % | 3.9 % |
| Machinery | 0 % | 6 % | 3.9 % |
| Hazmat | 0 % | 5 % | 3.3 % |

The 7.5 t class only has Standard cargo, which is why the "across all
orders" percentages differ there.

---

## Pay per Cargo Group (as of mid-November 2026)

Base rate per ton-kilometre and coin multiplier per cargo group:

| Cargo group | Vehicle type | Base rate | Coins |
| :--- | :--- | :--- | :--- |
| Standard | 7.5 t (starter vehicle) | 0.52 €/t-km | ×1.0 (base) |
| Hazmat | — | 1.05 €/t-km | ×1.8 |
| Heavy haulage | 120 t tractor | ≈ 1.52 €/t-km (2.4 × 44 t) | ×1.6 |
| Machinery | low-loader | 0.88 €/t-km | ×1.6 |
| Liquid | tanker | 0.85 €/t-km | ×1.5 |
| Refrigerated | refrigerated box | 0.78 €/t-km | ×1.4 |
| Container | — | 0.64 €/t-km | ×1.2 |
| Bulk (from 0.23) | dump truck | 0.62 €/t-km | ×1.25 |
| Timber | — | 0.60 €/t-km | ×1.3 |
| General cargo | box | 0.58 €/t-km | ×1.1 |

*Source: developer post of 2026-11-28,
  #💡-tips-and-tricks,
  [Discord](https://discord.com/channels/1544449529728860241/1554384402182705222/1570169413213098135).*

*Heavy haulage and bulk (from 0.23): developer, 2026-12-31.
  Heavy haulage pays 2.4× a typical 44 t order on the same route
  (frequency-weighted cargo-group average ≈ 0.635 €/t-km), i.e.
  ≈ 1.52 €/t-km; the escort costs (6 €/km) are a separate line.*

---

## Exchange Search & Filtering Tools

Dispatchers can refine job searches using built-in toolbar filters:

* **Collapsible Tonnage Selector**: Filter jobs by exact vehicle class.
* **Multi-Select Cargo Group Filter**: View multiple unlocked cargo types.
* **Location Proximity**: Shows jobs near your truck.
* **Location Distance**: Sort orders by distance.
* **Revenue Yield Sorting**: Sort orders by payout.

---

## Truck Selection on the Exchange (as of 0.22.410, 2026-12-16)

The rules the exchange uses to build the order list and assign trucks
(consolidated by the developer, as of 0.22.410):

### A. What the list depends on

* **R1 – One selection or all.** The list applies either to **one** selected
  truck or, without a selection, to all free trucks. There is only one
  selection; the most recent one counts.

* **R2 – How a truck is selected.** Via the truck picker on the order, via
  "Find matching orders" in the fleet, via the map, or via a chain target in
  the truck window. Any truck can be selected, even one that does not fit.

* **R3 – The selection appears as a filter.** A selected truck shows up as a
  filter in the filter bar, at the very front right after "Matching|All", e.g.
  "#6 Helion Mega 900 ×"; for a chain "#6 … · from Munich".

* **R4 – When the selection ends.** Changing other filters keeps the
  selection. It ends with the × on the filter, with "Reset filters", when
  exactly this truck is dispatched, or when it is no longer selectable, e.g.
  because its chain is full.

* **R5 – With a selection.** "Matching" means: it can carry this order.
  "Proximity" counts from its location or, if it has a chain, from the end of
  its chain. "My location only" means: its location or the chain end.

* **R6 – Without a selection.** "Matching" and "My location only" are checked
  together per truck. An order appears if a free truck without a chain is
  there that can carry it. With PRO+, a truck whose chain ends there and that
  still has a free chain slot also counts. With "All" instead of "Matching",
  any free truck at the location is enough. "Proximity" counts per order from
  the next suitable free truck.

* **Truck in the Hall:** A truck stored in the [Hall](../05-fleet/depot-hall.md)
  sees no orders — only after it has been taken out are orders shown at its
  current location.
  *(Known bug, as of app 0.22.433 of 2026-12-19: reported by players
  ([Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1583782210132246528)),
  developer: "As it is right now, that was not intended either" — balancing
  fix announced
  ([Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1583793452460806179),
  2026-12-19, 10:29 UTC).)*

* **Exception 120 t (heavy haulage, since the 2026-12-20 update):** the
  exchange also shows 120 t heavy-haulage orders when the heavy tractor is in
  the Hall or elsewhere (developer: "Thanks for the heads-up!"
  [Discord](https://discord.com/channels/1544449529728860241/1583782210132246528/1585233973779501150),
  2026-12-23).

### B. Which truck drives

* **R7 – No pre-selection.** Without a tap, the app selects neither a truck
  nor an order. Switching trucks also does not pre-select an order; the list
  just adapts.

* **R8 – Without a selection, the truck shown on the map drives.** Every
  order card names its truck, e.g. "#4 Gothenburg · ~310 km" or "truck on
  site". Tapping the map gives you exactly that truck. If a free truck fits
  anywhere, the map names it. "#n · chain-end city" only appears when no free
  truck fits.

* **R9 – With a selection, this truck always drives.** There is no substitute
  choice. If another truck is selected in the truck window, it becomes the
  new selection. If the marked order does not fit it, the order is
  deselected. The list does not jump away.

* **R10 – The exchange never picks chain targets itself.** If a card names a
  chain end, tapping it does not select a truck. The button then shows
  "Choose truck".

* **R11 – The button names the reason.** Possible labels: "All deployment
  slots on the road", "No suitable truck free", "No free truck", "Truck too
  small".

### C. Filters, sorting and driver

* **R12 – Reset filters.** "Reset filters" resets everything: all filters,
  the truck selection and "Matching" back to "All".

* **R13 – Default driver.** Every order and every chain slot starts with the
  default driver.

* **R14 – Sorting.** You can sort by earnings, proximity, distance and €/km,
  each ascending or descending. €/km is exactly the number on the map,
  including syndicate, deal and starter bonus. "Earnings" currently (as of
  2026-12-29) only calculates wage − escort costs, without bonuses — from 0.23
  wage + bonus − escort costs, like €/km (developer,
  [Discord](https://discord.com/channels/1544449529728860241/1587557879479795963/1587577576803672115)).
  Legs of a tour always stay on top. On narrow phones the filter bar can be
  swiped horizontally; "€/km" then sits on the right.

* **R15 – Green bar on the map.** The green bar with the reference truck only
  appears when no truck is selected.
