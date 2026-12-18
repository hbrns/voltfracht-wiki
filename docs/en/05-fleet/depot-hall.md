# Depot & The Hall

Managing fleet capacity efficiently is key to scaling logistics operations
in VoltFracht. Your home depot governs active vehicle deployment, while The
Hall serves as long-term storage for inactive trucks.

---

## 1. Depot Capacity & Level Scaling

![Depot level 1](../../assets/images/depot-lv1.webp)

Your depot dictates the maximum number of active e-trucks that can be
simultaneously assigned to freight runs.

### Company Leveling & Slot Upgrades

* **Slot Scaling**: Every additional depot slot unlocked increases your max
  active fleet size.

* **Level Progression**: Company levels scale directly with depot expansions
  (for example, purchasing a 2nd depot slot raises your company to Level 2).

* **Capital Investments**: Higher depot slots require progressive cash (€) or
  Coin investments.

### Economic Fair-Play Rules

To maintain competitive leaderboard integrity:

* **No Currency Conversion**: In-game Coins cannot be converted into virtual
  Euro cash balance. Implemented 2026-09-30 to prevent ranking
  exploitation.

* **Depot Upgrade Cap**: Depot capacity upgrades via Coins are capped at
  Level 8. Depot slots from Level 9 onwards must be funded exclusively
  through earned freight revenue (€).

For complete economic and anti-cheat policies, see
[Economy & Fair-Play Guidelines](../06-economy/fair-play.md).

* **[Boosters](../06-economy/premium.md)**: A booster lasts 24 hours and
  applies to the **whole fleet**,
  not individual slots. The price depends on the number of slots at the time
  of purchase (base price ÷ 8 × slots, rounded to 25 coins) — no retroactive
  recalculation.

**Depot Slot / Level · Slot Role & Fleet Limit · Primary Function**

- **Level 1** — 1 Active Truck — Starter operations with 7.5t e-truck
- **Levels 2–5** — 2–5 Active Trucks — Regional expansion & 18t/26t class
  additions

- **Levels 6–10** — 6–12 Active Trucks — Enterprise fleet dispatching & 44t
  heavy haul

---

## 2. The Hall

![Hall level 2](../../assets/images/hall-lv2.webp)

**The Hall** is a dedicated vehicle storage facility that operates alongside
active depot slots.

### Purpose of Vehicle Storage

* **Slot Liberation**: Storing an e-truck in The Hall immediately frees up an
  active depot slot for new vehicle purchases without forcing a sale.

* **Value & Mileage Preservation**: Stored trucks are completely paused,
  preserving their mileage, battery condition, and resale valuation.

* **Collector Preservation**: Provides safe storage for rare or event-exclusive
  models (such as the [Spectre 7.5 t
  2026](../03-vehicles/trucks/7.5t/spectre-7-5t-2026.md),
  [Spectre 18 t 2026](../03-vehicles/trucks/18t/spectre-18t-2026.md) or
  [Early Bird
  7S](../03-vehicles/trucks/7.5t/early-bird-7s.md)).

---

## 3. Storage Rules & Workflow

Managing vehicles between active depot slots and The Hall follows simple rules:

1. **Status Requirement**: A truck must be idle in a depot and not currently
   en route or carrying active cargo to be moved to The Hall.

2. **Re-activation**: To transfer a truck back from The Hall into service,
   at least one active depot slot must be vacant.

3. **[Marketplace Trading](marketplace.md)**: Vehicles stored in The Hall can
   also be listed
   directly on the Used Truck Marketplace if account requirements are met.

---

## 4. External Depots (since 0.22)

![External depot level 1](../../assets/images/depot-external-lv1.webp)

From **level 8**, an **external depot** can be opened in every unlocked city,
with slots purchasable there. There are **3 levels**; the first external
depot costs **€2'000'000**, each additional one **€2'000'000 + N × €1'000'000**.
Here **N = number of external depots already purchased** (each city can have
exactly one external depot; the main depot at the headquarters does not count
as an external depot). The first external depot therefore costs **€2'000'000**:

| N (external depots already purchased) | Cost of next external depot |
| :--- | ---: |
| 0 | €2'000'000 |
| 1 | €3'000'000 |
| 2 | €4'000'000 |

* Each slot allows one more truck in your possession; still at most as many
  trucks are on the road at the same time as you have **deployment slots**.
* **Slots per level**: level 1 = 1 slot, level 2 = 2, level 3 = 3.
* Every truck departs from where it stands — at the external depot or at the
  order location; no truck is ever relocated.
* New trucks can be bought directly into the external depot.
* The previous "withdraw listing → back to depot" route is gone; the Hall
  remains a separate space at the home depot.
* Purchased external-depot slots count toward leaderboard wealth like depot
  upgrades and the Hall (since 0.22.418).
* [Syndicate weekly goal](../07-syndicates/challenges.md): at most as many
  trucks per player count as deployment slots; trucks at external depots only
  count if they can actually drive.
