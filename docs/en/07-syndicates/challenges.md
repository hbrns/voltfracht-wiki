# Weekly Challenges & Leagues

Every week, syndicates get **four different weekly challenges** testing
different operational aspects of their combined fleets:

1. **Energy charged**: Total kilowatt-hours charged across all alliance
   electric trucks.

2. **Total revenue** (*Umsatz*): Combined gross revenue in € from completed
   freight orders.

3. **Distance driven** (*Kilometer*): Total distance in km over European
   road networks.

4. **Orders delivered** (*Aufträge*): Volume of successfully completed
   delivery contracts.

## Dynamic Fleet Scaling

```
Goal = base value per truck × total syndicate truck count × league multiplier
```

So a young syndicate with 2 players à 3 trucks gets achievable goals
relative to a full 10-company alliance with 12-truck fleets.

## Scoring: Leaderboards vs. League Promotion

* **Goal percentage**: 100 % of a goal = 100 points.
* **Over-achievement (global leaderboards)**: Points accumulate beyond 100 %
  without a cap (e.g. 430 % = 430 points). The weekly score is the sum of all
  four uncapped percentages.
* **Capped promotion points**: For the league calculation each challenge is
  capped at 100 % — so sheer vehicle volume cannot dominate.
* **Weekend settlement**: Promotion/relegation is based on the **weakest of
  the four challenges**.

## Truck Counting for Weekly Tasks

Neither [depot slots](../05-fleet/depot-hall.md) nor trucks in the
[hall](../05-fleet/depot-hall.md) count. Only ready-to-use trucks count (ready,
driving or charging); stored trucks and trucks listed on the
[marketplace](../05-fleet/marketplace.md) do not.

* The **highest count of the week** counts (e.g. 10 trucks on Monday, 3
  stored on Wednesday → the week counts 10).
* **Newly joined members** count their trucks only pro-rata for the remaining
  days of the week.
* **Start time**: the daily task starts at midnight (local time), the weekly
  task at 0:00 UTC (1 a.m.). The first hours after midnight therefore do not
  count toward the weekly task — nothing is lost, it is just counted from a
  different starting point.

* **Since 0.22.418**: At most as many trucks per player count as deployment
  slots (0.22: [external depots](../05-fleet/depot-hall.md#4-external-depots-since-022)).
  Trucks at external depots only count if they can actually drive —
  retroactive from the current week.

## Podium Scoring from the Week of 2026-11-30

From **Monday, 2026-11-30**, percentages are weighted by league and
over-achievement beyond 100 % counts damped ("four times good beats once
extreme"). Goals, challenge rewards, podium prizes, prestige and
promotion/relegation stay the same; the running week is still settled under
the old rules.

## The 17 Promotion Leagues

* **Weekly settlement** at the end of each cycle.
* **Promotion & relegation**: Top syndicates move up, weaker ones risk
  relegation.
* **League multipliers**: Higher leagues have steeper goals but also better
  weekly prestige bonuses, cash payouts and coin rewards.

---

Back to the [syndicate overview](index.md) · [roles](roles.md) ·
[Tour through Europe](tour-through-europe.md).
