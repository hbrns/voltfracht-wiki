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

## Drive Time Calculation & Ideal Timer

The displayed drive time is based on an **ideal timer assumption**:

* average speed of 70 km/h — without traffic jams, roadworks, or traffic lights
* without charging stops or waiting times
* direct route without intermediate stops

On long routes the actual drive time can be significantly longer. The display
is an optimistic estimate.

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
