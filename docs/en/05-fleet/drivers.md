# Drivers & Training (from Version 0.19)

With version 0.19, VoltFracht introduces a **driver system**: dispatchers hire,
train, and manage e-truck drivers. Depending on their training level, drivers
affect vehicle battery efficiency, turnaround times, and contract bonuses.

---

## 1. Requirements & Hiring

* [**Depot level 2**](depot-hall.md) is required to add drivers (fourth parking
  slot).

* The **first driver is free**; each additional driver costs 25 % more than the
  previous one: €25,000 for the second, €31,300 for the third, €39,100 for the
  fourth.

* Every driver has a **character** that affects range in their area of
  expertise:

  * **Specialist** (most expensive)
  * **Allrounder** (mid-range)
  * **Solid** (cheapest)
* **Tutorial**: The driver tutorial is only shown when no drivers have been
  hired yet (since 2026-12-02).

### Driver Market

* A new driver appears on the market every hour and stays for 24 hours.
* The first driver is provided free of charge during the introduction; from the
  second on, it pays to check the character.

---

## 2. Training

* Each driver can receive up to **50 training points**; learning time grows
  quadratically:

  * Point 1: 30 minutes, €2,000
  * Point 10: 50 hours, €200,000
* **Favourite area**: learning time halved.
* **Disliked area**: learning time doubled.
* **Coins** can be used to skip training points.
* **The 50th point alone takes about 52 days** (developer, 2026-12-28).

### Training Centres

* Training points are earned on training slots. Slots = expansion levels of
  the centre + 1 with [PRO](../06-economy/premium.md) + 2 with
  [PRO+](../06-economy/premium.md) (example: level 5 with PRO+ = 7 slots —
  developer, 2026-12-28,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1587124162135335044)).
* Each expansion level also reduces learning time.

* **Level 2** costs €5 million and 6 hours of construction time.

* **Training daily goal:** the hours during which a training runs on a slot
  count — per slot 6 hours from level 4, 3 on levels 1–2, 4 on level 3
  (example: 7 slots = 42 hours). The academy does shorten each training, but
  that does not count extra towards the goal; drivers do not have to be
  released for it in the foreseeable future (developer, 2026-12-28,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1587124162135335044)).

---

## 3. Rank System

The rank is only a label for the training level and grants **no bonus by
itself** — it counts the training points you have bought:

| Rank | From (training points) |
| :--- | :--- |
| Journeyman (*Geselle*) | 5 |
| Professional (*Profi*) | 12 |
| Master (*Meister*) | 20 |
| Legend (*Legende*) | 30 |

Every single training point invested in a qualification earns more money —
regardless of which rank shows on the name tag.

---

## 4. Depot Capacity for Drivers

* Each parking slot can house **3 drivers**.
* With 4 slots, 12 drivers are possible; with 12 slots, 36 drivers.

---

## 5. Driver Selection & Regular Driver

* Every trip has a driver. Without a choice, the **standard driver** drives —
  they cost nothing and earn nothing. After each dispatch and queueing, the
  selection resets to them; each leg is assigned individually.
* If a truck has a **regular driver** (*Stammfahrer*), they are preselected —
  on dispatch, though, only if they are free at that moment.
* A hired driver adds a percentage to the base price, but only for what the
  order actually matches: tonnage, cargo group, and destination country.
* **Tonnage bonuses apply to the tractor, not to cargo/order.** On the poll
  "Fahrer Bonus?" from 2026-12-10, 16:18 UTC
  ([Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1580619809442500711),
  in #💬-general-chat). Vote result: "Zugmaschine" (🛻) won with **10 of 15
  votes**
  ([result post](https://discord.com/channels/1544449529728860241/1544449530957922370/1580982224403169381),
  2026-12-11, 16:18 UTC) (change live since 0.22, 2026-12-16).

---

## 6. Fleet Overview (*Meine Flotte*)

All trucks at a glance — status (ready, en route, charging, loading), battery
level, location, destination, and route progress. Tapping opens the details with
route, [charging plan](../02-mechanics/routing-charging.md), and consumption. See
the
[Premium, Coins & Booster](../06-economy/premium.md) for PRO/PRO+ details on
actual consumption.
