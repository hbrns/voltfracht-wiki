# Tour Queue (order chain per truck)

Besides dispatching single orders directly, you can line orders up in a
**queue (chain) per truck**. The chain is shown in the truck's chain panel; the
next leg starts automatically as soon as the truck is free.

---

## 1. Slots & PRO+

* Without a subscription each truck has **1 slot** — that is the currently
  running order; further orders cannot be queued (the extra slot is locked).

* With **PRO+** there are **3 slots**: the running order plus **2 more orders
  in the queue** — see [Premium, Coins & Boosters](../06-economy/premium.md)
  (tour chain). Locked slots carry a PRO+ badge.

## 2. Queueing & removing

* **Queue**: put an order from the [freight exchange](freight-exchange.md) onto
  a truck — even while the truck is already driving. The order disappears from
  the exchange and is appended as a leg with
  its own route and charging plan: per-leg charge target, minimum charging
  power and charging stops (see
  [Route Planning & Charging](routing-charging.md)). A
  [driver](../05-fleet/drivers.md) can be assigned directly.

* **Remove**: return a single leg — or the whole chain if no order is given —
  to the exchange. The running trip is unaffected.

* **Change driver**: the assigned driver can be changed per queued leg.

## 3. Automatic start of the next leg

When the truck is free and the queue is not empty, the next leg starts
automatically. The chain view (remaining route, remaining time) updates
continuously.

## 4. Rules & errors

* **No matching truck**: 7.5 t cargo is for 7.5 t trucks only; larger loads need
  a truck with enough payload.
