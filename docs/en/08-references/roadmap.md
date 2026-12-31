# Roadmap

Planned, **not yet implemented** features from the 🗺️ roadmap channel
(as of 2026-12-31, developer sgio.app). The roadmap is planning, not a
promise — "shipping beats planning, fixes before features". Versions are
target versions, not dates.

---

## 0.23: Charging at the Depot & City Influence

* Each depot has one charging station, upgradeable in power and number of
  connectors.

* A truck parked at the depot charges free of charge.
* **City Influence as an alliance task**: every delivery earns points based on
  the base wage (the week starts at 0); whoever leads in a city holds it the
  following week; an alliance holds at most 3 cities; delivering into a held
  city costs a city fee of 0.5 % per holding week (max 5 %) — partly to the
  members of the holder, partly into the alliance treasury.

* In the syndicate shop there are boosters on a tonnage or a country for 24 h.
* The beginner bonus rises from 10 % to 20 % (planned for the same release).
* **PRO+ chain setting (next update):** option to have one truck handle
  several orders in a row (e.g. 3) (developer, 2026-12-23,
  [Discord](https://discord.com/channels/1544449529728860241/1585215248263159889/1585223303503814657)).
* **"Earnings" sorting:** from 0.23 it calculates wage + bonus − escort costs,
  exactly like €/km; until then only wage − escort costs (developer,
  2026-12-29,
  [Discord](https://discord.com/channels/1544449529728860241/1587557879479795963/1587577576803672115)).
* **Depot charging (as of 2026-12-30):** in dev test, release with 0.23
  expected within the next 7–10 days. Charging prices are country-specific and
  currently only visible at the respective charger (developer, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1544449530957922370/1587893288545943624)).
* Still open: the weightings have to prove themselves in a dev test.

## 0.24: Workshop at the Depot

Planning update by the developer of 2026-12-30
([Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587775756073963593));
figures are starting values. 0.24 comes after 0.23, date open; repairing
requires the new app version.

* **Wear bar 0–100 %** per truck, rises with every km driven — faster the
  older the truck (age = km since the last general overhaul); every model has
  its own durability. Relocation trips do not count (they arrive with 0.23).
* No hard lockout, instead: from 50 % a breakdown can happen (small task like a
  police check, otherwise it continues after 10 minutes); from 70 % the
  truck only charges at 80 % power, from 80 % only at 50 %; at 100 % limp mode
  (50 km/h, limp-mode fee capped as usual) — it only gets out via repair or
  overhaul.
* **Workshop only at your own depot** with two upgrade axes: lifts (how many
  trucks at once) and efficiency (how fast). Every depot can buy the first lift.
  A repair resets the bar to 0, costs money and takes 30 minutes to 3.5 hours
  depending on wear.
* **General overhaul (GÜ):** also resets age — the truck is like new afterwards.
  Costs 20 % of the list price and takes as long as the model's delivery time,
  at least 24 h.
* **Delivery time of new trucks** by tonnage: 7.5 t immediately, 18 t 24 h, each
  further class 24 h more, up to 120 h.
* **Existing fleet at the update:** every truck you own gets a free overhaul,
  bound to the vehicle and lost on sale; vehicle condition and wear are shown
  on the used market (developer, 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587787867244077190),
  [Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587788272728547451)).
  Event trucks: repair is based on the stored market price, delivery time by
  tonnage, overhaul at least 24 h
  ([Discord](https://discord.com/channels/1544449529728860241/1585239581735788729/1587781026887761931)).
* Community poll "How should your existing trucks start the workshop era?"
  (2026-12-23): "All start like new" won with 20 of 26 votes
  ([question](https://discord.com/channels/1544449529728860241/1585239581735788729/1585239821150846987),
  [result](https://discord.com/channels/1544449529728860241/1585239581735788729/1586327013160128605)).

## 0.25: Consolidated Orders

* **Consolidated orders** — announced by the developer on 2026-12-23
  ([Discord](https://discord.com/channels/1544449529728860241/1585215248263159889/1585223303503814657)):
  makes the question "WHAT do I transport?" more important when choosing an
  order (details to follow).

## Next major update (announced 2026-12-06)

* Charging-station queues in **arrival order**.
* **"Remove stop"** also in the map view.
* Clear buttons for **driver changes** on waiting legs.
* Original driver name hideable in the mobile apps via a setting (taken on for
  the next version, developer 2026-12-28,
  [Discord](https://discord.com/channels/1544449529728860241/1545219636294062230/1587088503735455754)).
* A driver's heavy-haulage strength and 120 t tractor bonus will no longer be
  rolled independently — the combination will be excluded (developer,
  2026-12-31,
  [Discord](https://discord.com/channels/1544449529728860241/1588115845211623555/1588119594873126954)).
