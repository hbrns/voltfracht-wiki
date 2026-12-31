# Frequently Asked Questions (FAQ) & Troubleshooting

Answers to common questions and how to report problems. Ongoing server incidents
and fixed bugs are documented in the
[Release Log](../08-references/changelog.md).

---

## Reporting Bugs

* In-game, go to **Settings → "Report Bug"** (at the very bottom) to send a bug
  report with a **logfile** — almost every fixed bug came from such reports.

* Every booking in the finances has a **copyable receipt number**
  (*Belegnummer*) plus a report button. Always include the receipt number when
  reporting problems (e.g. payout errors or suspicious limp mode).

* Developer replies to in-game bug reports appear directly in the game (since
  0.18), no longer by email.

---

## Drive Time Calculation & Ideal Time

The **ideal time** is a pure rule of thumb: distance divided by **80 km/h**,
plus **30 minutes of loading** and — if the truck first has to drive to the
pickup location — the deadhead leg at 80 km/h as well. Traffic jams, speed
limits and charging stops are not included. In practice a tour therefore
takes noticeably longer — on average about **1.5×**, because the truck spends
much of the time at the charger. Once you select a truck, the game calculates
the real route with charging stops and traffic; the time is then called
**"until delivery"** instead of "ideal time".

Details see
[Routing & Charging Mechanics](../02-mechanics/routing-charging.md)
("Ideal Time vs. Real Time").

---

## Server Updates, Maintenance & Data Loss

* After a server update you should **reload the page** — if you keep the page
  open across an update, it reloads automatically. Nothing is lost: trips,
  orders, and money are stored server-side.

* **Daily goals** are set at midnight; changes only become visible from then on
  —
  calculation see
  [Daily Goals](../02-mechanics/the-daily-goals.md).

* Server updates are usually deployed at night (short downtime, e.g. 01:00 or
  03:00). Ongoing trips are not affected.

---

## Server Incidents & Payout Errors

Typical symptoms of server-side issues (e.g. an external database provider):
payout errors, server outages, delays when dispatching trucks and with
[deals](../02-mechanics/deals.md).
Such incidents are documented in the
[Release Log](../08-references/changelog.md) — including compensations (e.g.
the compensation after the deal-bonus bug of 2026-10-27, which appears as its
own line in the finances).

Report payout errors with the receipt number via "Report Bug".

---

## Charging Stop & Charge Planning

Charging stop behaviour and controls (station swapping, queues, limp mode) are
described in
[Routing & Charging Mechanics](../02-mechanics/routing-charging.md).
Known behaviour: if a charger is occupied, the truck waits with a countdown
instead of cancelling, and notifies you as soon as it becomes free.

---

## Finding Orders & Filters

If you can't find any orders:

* Temporarily reduce filters (e.g. "My location only") to see more offers.
* Check that your **location** is correct — with "My location only", a truck at
  a charging station also sees the surrounding area.

* Check that the required **cargo groups** and **neighbouring countries** are
  unlocked.

Details see
[Freight Exchange & Cargo Systems](../02-mechanics/freight-exchange.md)
("Exchange Search & Filtering Tools").

---

## Event Trucks (Action Vehicles)

* **Only the respective event counts**: During an event, the double
  kilometres / double points apply only to that event's action trucks (e.g.
  the Frost series during the Christmas action) — not to all event vehicles
  ever purchased.

* **After the event**, action trucks become collector's items and can still be
  used as normal trucks. A later special use is in planning but not yet
  decided (as of 2026-12-08).

Details see [Events & Special Events](../04-events/index.md) and the
[action trucks](../03-vehicles/trucks/index.md).

---

## Driver Selection, Regular Driver & Driver Bonus

* **Regular driver (*Stammfahrer*) (since 0.22):** A truck can be
  permanently assigned to a driver; on dispatch they are preselected, if
  free at that moment.
* **Driver bonus applies to the tractor (since 0.22):** The bonus does not
  apply to the cargo but to the tractor unit. The developer asked about
  this in a poll on 2026-12-10, 16:18 UTC in #💬-general-chat
  ([Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1580619809442500711)):
  "Zugmaschine" (🛻) won with **10 of 15 votes**
  ([result post](https://discord.com/channels/1544449529728860241/1544449530957922370/1580982224403169381),
  2026-12-11, 16:18 UTC).

Details see [Drivers](../05-fleet/drivers.md) ("Driver Selection & Regular
Driver").

---

## Efficiency Boost & "Charging kWh Together"

* The **efficiency boost** reduces the trucks' energy consumption by **25%**
  (see [Premium, Coins & Booster](../06-economy/premium.md)).
* The weekly task "charging kWh together" counts the **energy actually
  charged** (see [weekly tasks](../07-syndicates/challenges.md)). Lower
  consumption therefore means fewer kWh toward the task — but you save
  charging costs in that time. If you are specifically working toward the kWh
  goal, it is better to skip the boost. (Developer answer of 2026-12-21,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1584622199786967041).)

## Activity Checks & Player Activity

With **version 0.22**, checks against automatic scripts and game bots arrive:

* **What happens during a check?** Planned maximum loss is **10 minutes of
  real time** if you are not online during a check.
* **How often are there checks?** The number depends on player activity and is
  capped (**max. 5 per day**). Players dispatching a truck every 2 minutes are
  not noticeably affected; players who are online only occasionally get checks
  less often.
* **As of 2026-12-16:** Live with 0.22 — police can pull a truck over on an
  open motorway; if you are not in the game, the trip continues by itself after
  just under 10 minutes at the latest.
* **Dispatch ramp (as of 2026-12-20):** The ramp is the anti-bot check — a
  task a human solves in seconds, a program cannot. Since 2026-12-19 trucks
  are checked much less often; since the night of 2026-12-20/21 the free gate
  is clearly marked again (developer explanation of 2026-12-20,
  [Discord](https://discord.com/channels/1544449529728860241/1584179002673725450/1584179002673725450)).
  Community poll "How should the ramp continue?" (2026-12-20 to 2026-12-23):
  "Fair play with ramp" won with 40 of 47 votes
  ([question](https://discord.com/channels/1544449529728860241/1584179002673725450/1584179121259286569),
  [result](https://discord.com/channels/1544449529728860241/1584179002673725450/1585266308252180624))
  — the ramp stays with fair-play rules.
* **Camera during checks (Settings → "Police check"):** When a truck is pulled
  over, the map briefly switches to a 3D view of that truck shortly beforehand.
  This only happens on the map tab, and not while a window is open or you have
  just moved the map yourself — then a tappable notice appears instead. With
  **"Notice only"**, the map never pans by itself. The setting applies to this
  device only.

## Vehicle Statistics: Measured Averages by Vehicle Type

A player evaluated the in-game statistics view "Averages by vehicle type" and
shared it on Discord (💡-tips-and-tricks channel, 2026-12-10). Data basis: the
player's 10 vehicles; **Count** = how many vehicles of that type were included
in the measurement. Averages are weighted by freight km, sorted by average
revenue:

| Vehicle type | Price | Count | Ø revenue | Ø trips | Ø km | Ø kWh/100 km |
| --- | --- | --- | --- | --- | --- | --- |
| [Frost 40t 2026](../03-vehicles/trucks/40t/frost-40t-2026.md) | 7'999 ★ | 1 | 2.43 M € | 36.0 | 61,103 | 93.8 |
| [Fjorvex FM Heavy](../03-vehicles/trucks/44t/fjorvex-fm-heavy.md) | 780'000 € | 2 | 2.40 M € | 24.5 | 56,178 | 109.8 |
| [AuraPod Autonomous](../03-vehicles/trucks/40t/aurapod-autonomous.md) | 620'000 € | 5 | 2.25 M € | 38.4 | 59,830 | 86.9 |
| [Helion Mega 900](../03-vehicles/trucks/40t/helion-mega-900.md) | 520'000 € | 2 | 2.23 M € | 42.5 | 56,803 | 119.7 |

Example reading: the Discord post — **average revenue per trip** (in k€,
descending): Helion Mega 900 42.5; AuraPod Autonomous 38.4; Frost 40t 2026
36.0; Fjorvex FM Heavy 24.5. Derived from that — ROI (average revenue per
vehicle divided by purchase price / market value, descending): Helion Mega
900 — € 2.23 M / € 520'000 ≈ **4.3×**; AuraPod Autonomous — € 2.25 M /
€ 620'000 ≈ **3.6×**; Frost 40t 2026 — € 2.43 M / € 700'000 market value ≈
**3.5×**; Fjorvex FM Heavy — € 2.40 M / € 780'000 ≈ **3.1×**. Single player's
measurement, not a guarantee.
