# VoltFracht Wiki — Getting Started Guide

Welcome to **VoltFracht**, an electric freight dispatching and logistics
management simulation developed by solo indie developer **Sebastian Giove**.
In VoltFracht, you act as the company dispatcher (*Disponent*). You choose the
freight, select route strategies, and manage fleet expansion across Europe while
your autonomous e-trucks handle the driving and
[charging](../02-mechanics/routing-charging.md) navigation.

---

## 1. Platform Availability & Account System

VoltFracht is designed for seamless cross-platform play across desktop and
mobile devices:

*   **Web Browser**: Play directly at
    [voltfracht.sgio.app](https://voltfracht.sgio.app/) with no installation
    required. The web client receives instant game updates first.

*   **iOS / iPadOS**: Available on the [Apple App
    Store](https://apps.apple.com/app/id6795641452)
   for iPhone and iPad (requires iOS 15.0 or later).

*   **Android**: Available on the [Google Play
    Store](https://play.google.com/store/apps/details?id=com.voltfracht.app).

*   **Account Synchronization**: A single account (Google, Apple, or email
    login) syncs your fleet, capital, and progress seamlessly across browser
    and mobile apps. You can also start instantly as a guest without creating an
    account.

*   **Back Up Guest Accounts**: A guest account is tied to your device session
    only — if the app is reinstalled, the device changes, or the session
    expires, access is gone and cannot be recovered. Back it up in one minute
    via **Settings → "Guest Account"** (link an email).

*   **Monetisation & Privacy**: VoltFracht is completely free-to-play. Progress
    is non-compulsory; optional coin packs and the subscriptions
    **PRO (€4.99/month)** and **PRO+ (€14.99/month, since 0.19)** are available
    — details see [Premium, Coins & Boosters](../06-economy/premium.md),
    [Economy & Fair-Play](../06-economy/fair-play.md) and the
    [Release Log](../08-references/changelog.md). The game is deliberately
    **ad-free**, and progress is possible without paying: over 50% of the top
    100 have never spent anything on the game. The game collects no personal
    user data from mobile clients.

*   **Help & Reporting Bugs**: Frequently asked questions and how to report
    problems: [FAQ](../90-faq/index.md).

---

## 2. Onboarding & Home Depot Selection

When starting your company, you select a home depot city (see the
[Cities & Countries Reference](../08-references/cities.md)) and a home country:

### The Neighboring Country Rule

In VoltFracht, unlocking your first country automatically grants you
operational access to that country **plus all directly adjacent neighboring
countries**. Trucks may also **drive through countries you have not
unlocked**, as long as the start and destination are unlocked — but orders
cannot be accepted or delivered in locked countries. A new country can only
be unlocked if it borders an already unlocked country. Details and costs:
[Country Unlocks](../08-references/country-unlocks.md).

> **Optimal Starting Location: Germany**
> When choosing your starting home depot, **Germany (*Deutschland*) is widely
> considered the best choice**. Because Germany shares borders with **9
> neighboring countries** (Denmark, Poland, Czech Republic, Austria,
> Switzerland, France, Luxembourg, Belgium, and Netherlands), selecting a German
> home depot grants immediate access to 10 European nations from day one without
> spending coins or capital to unlock new borders (see
> [Country Unlocks](../08-references/country-unlocks.md)).

### Truck Parking Rules

Trucks cannot park in the middle of nowhere — a **known location** (a depot in
a city or a charging station) is required before a truck can be dispatched
again. When a tour is cancelled, the vehicle heads for the next charging
station it would have used anyway — see
[Routing & Charging Mechanics](../02-mechanics/routing-charging.md).

---

## 3. First Steps & Starting Capital Strategy

### Launch Strategy: Don't Wait!

Your company begins with a single 7.5-tonner e-truck in your home depot and a
starting cash balance.

> **Developer Recommendation**: Do not sit idle waiting for your first truck to
> finish its run! Use your starting capital immediately to buy a 2nd or 3rd
> truck of the [7.5 t class](../03-vehicles/trucks/7.5t/index.md) — all models:
> [Truck Overview](../03-vehicles/trucks/index.md). Having multiple vehicles
> active from the start accelerates cash flow and levels up your company much
> faster.

### Beginner Bonus (+10%)

All newly registered companies receive a **+10% Beginner Bonus** on the base
payout of every completed job for their **first 7 days**. This bonus is
automatically added to delivery payouts and itemized in your financial logs.

### Leveling & Depot Expansion

*   **Company Leveling**: Buying additional depot slots increases your company
    level (e.g., spending €250'000 for a 2nd depot slot levels your account up
    to Level 2) — details see
    [Daily Goals](../02-mechanics/the-daily-goals.md) and the
    [Journey from Level 1 to 10](../02-mechanics/progression-guide.md).

*   **Depot Slots**: Depot capacity caps the number of active, dispatchable
    trucks (see [Truck Overview](../03-vehicles/trucks/index.md)). Unneeded
    vehicles can be stored in the **[Depot Hall](../05-fleet/depot-hall.md)** to
    free up depot slots without selling them (sales via the
    [Used Truck Marketplace](../05-fleet/marketplace.md)).

*   **[Country Unlocks](../08-references/country-unlocks.md)**: Unlocking
    neighbouring countries costs coins — each further country costs more. Only
    then do orders from and to that country appear in the exchange, and you can
    move your depot there.

*   **[Tonnage Unlocks](../03-vehicles/index.md)**: Higher tonnage classes allow
    heavier orders and bigger trucks in the shop — details and costs see
    [Fleet Unlocks](../05-fleet/fleet-unlocks.md). The unlock is permanent and
    paid in coins — you still have to buy a truck of that class afterwards.

---

## 4. Understanding the Dispatching Loop

```mermaid
flowchart LR
    A["Select Freight<br/>from Exchange"]
    B["Autonomous Run<br/>& Auto-Charging"]
    C["Payout & Progress<br/>Money, Coins & XP"]

    A --> B --> C
```

1. **Select Cargo**: Open the **Orders** in the
   [Freight Exchange](../02-mechanics/freight-exchange.md), filter by tonnage
   class or cargo type, and evaluate payout vs. route distance (see also
   [Deals](../02-mechanics/deals.md)).

2. **Dispatch Truck**: Once assigned (order chain see
   [Tour Queue](../02-mechanics/tour-queue.md)), the truck routes autonomously
   through real-world road networks, calculating required
   [charging stops](../02-mechanics/routing-charging.md) based on payload and
   battery capacity.

3. **Collect Payouts**: Upon arrival, your account receives the freight payout,
   Coins, and experience points (see
   [Daily Goals](../02-mechanics/the-daily-goals.md)). Reinvest
   earnings into new truck models (see
   [Truck Overview](../03-vehicles/trucks/index.md)), higher tonnage licenses,
   or depot expansions.

!!! info "Time scale: 20× real time"
    The simulation runs at **20× real-time speed** — one in-game day passes
    in roughly 72 real minutes.

---

The real-world data behind the game (charging stations, electricity prices,
routing, traffic, topography, weather) is documented in the
[Real-World Data Integration Engine](real-world-data.md).
