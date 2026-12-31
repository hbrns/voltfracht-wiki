# Release Log

Track the version release history and major feature updates for VoltFracht,
the European electric logistics simulation.

---

## 📜 Version Release History

### Version 0.22 (from 2026-12-16)

* **Fix for 0.21.68:** Used-marketplace transfers between shards — the
  purchased truck stayed with the seller or was not visible, receipts showed
  0 km.

* **0.22.410:** Consolidated rules for truck selection on the exchange
  (R1–R15: selection shown as filter, order card names its truck, chain
  targets without auto-pick) — see
  [Freight Exchange](../02-mechanics/freight-exchange.md).

* **0.22 (2026-12-16, 02:50):** Server update to 0.22 — the server now stores
  addresses itself to avoid dropouts; the Christmas event continues unchanged;
  data (fleet, trips, balance) is preserved, the app reconnects automatically.

* **Night update 2026-12-16 (~3:00) / app 0.22.410:** Planned tours survive a
  server restart (fix for lost legs); trucks retry payout bookings when the
  server is unavailable; notifications show the custom truck name instead of
  the model. App 0.22.410 submitted to Apple and Google.

* **0.22.418 (night update 2026-12-17):** The syndicate weekly goal now counts
  at most as many trucks per player as deployment slots (effective
  immediately); purchased external-depot slots count toward leaderboard
  wealth like depot upgrades and the Hall; the "Police are on their way…"
  message displays correctly; browser: when queueing fills a truck's chain,
  the truck selection ends immediately; on server outage the start screen
  shows the loading screen and "Reload" no longer jumps.

* **Syndicate weekly goal correction:** Trucks at external depots now only
  count toward the weekly goal if they can actually drive (retroactive for the
  current week).

* **Map rendering:** After a route colour change the map is redrawn only once
  instead of continuously (previously 45–60 % load with many trucks);
  optimized rendering for stationary trucks (charging, pause, depot); route
  highlighting switches instantly.

* **Server incident after the 0.22 update (2026-12-16):** The maximum number of
  simultaneously driving trucks was miscalculated (3 instead of 12) — planned
  tours were cancelled because of it. The server has been running normally
  since the morning of 2026-12-16; the bug no longer occurs on restart.

* **Daily-bonus compensation for 2026-12-17:** Because of the new fourth
  daily goal (training goal) added with 0.22, everyone affected was paid the
  daily bonus for 2026-12-17 on 2026-12-17 (booking "Daily bonus
  compensation 17.12." in finances). From 2026-12-18 the training goal only
  counts toward the daily bonus from the day after the 0.22 update.

* **Known bug:** Cities like Leipzig are missing from the depot selection list
  in settings (the depot itself is not lost); fix in progress.

* **New 120 t tonnage class (heavy haulage):** own tractor with two escort
  vehicles front and rear; slow but well paid. Orders appear on the exchange
  once the class is unlocked — see
  [120 t](../03-vehicles/trucks/120t/index.md).

* **Regular driver & driver bonus:** A truck can be permanently assigned to
  a driver (*Stammfahrer* — preselected on dispatch when free); the driver
  bonus no longer applies to the cargo but to the tractor unit (community
  poll "Fahrer Bonus?" of 2026-12-10: "Zugmaschine" won with 10 of 15
  votes) — see [Drivers](../05-fleet/drivers.md).

* **App 0.22.433 (live since 2026-12-20; submitted 2026-12-19):** Exchange —
  when queueing fills a truck's chain, the truck selection ends immediately
  and the truck can be selected even with an empty list; police checks — the
  window no longer depends on the device clock; drivers — the bonus preview
  follows the truck switch; news — header and tabs stay put while scrolling;
  ramp — answering too quickly now shows a proper message instead of just
  "gate occupied"; less mobile data (routes only on change, exchange only
  when the tab is open).

* **0.22.456 (night update 2026-12-26, 3:00; browser since 2026-12-26, 3:00;
  app stores since 2026-12-27):** New — plan the whole chain (the truck stays
  selected after dispatch while its chain has room), fleet sort "chain" by the
  end of the whole chain. Fixed — charger swap finds stations along the route
  again instead of "not in reach", chargers next to/behind the truck show the
  distance instead of "in 0 km"; exchange: €/km and the earnings sort deduct
  escort costs for heavy haulage, "only my location" also finds orders for
  trucks at a charging station, without a selected truck only the tapped order
  is marked, when all deployment slots are on the road "plan" and "deal" are
  greyed out too; ramp: while an order waits for dispatch at the ramp, the
  "order gone" message no longer appears; driver selection by keyboard (F
  opens, arrow keys select, Enter confirms); iPhone/iPad: input line no longer
  hidden behind the keyboard, iPad runs as a proper app; logging out now only
  logs out that device.

* **App 0.22.460 (live since 2026-12-30; browser and app stores since
  2026-12-30):** Fixed — replanning: the chargers within a 10 km radius of the
  planned stop are now always listed, even when the range gets tight; a stop
  reachable only in limp mode is marked red. Exchange: after dispatch, a
  frame with your truck stays at the bottom, with the hint to tap the next
  order in the list; nothing is selected automatically. Syndicates: the
  ranking and "search syndicate" now show all syndicates, not just the first
  100 (developer post of 2026-12-30,
  [Discord](https://discord.com/channels/1544449529728860241/1545216733835436094/1587810506679517285)).

### Version 0.21 — Performance & Sharding (from 2026-11-21)

Pure performance update with no new game content: load is now distributed
across processes instead of being optimized away.

* **0.21 (2026-11-21):** Foundation for sharding — the game world is
  distributed across multiple processes and a second server, but remains one
  shared world for players (one exchange, one leaderboard, one chat). No
  maintenance mode; brief re-logins possible. Arrivals and charge levels are
  persisted across restarts, double booster purchases are caught.

* **Night update 2026-11-22:** Sharding active — the server runs in two world
  processes (shards); syndicates stay together on one shard. The game clock
  pauses during maintenance, no driving time is lost. Web client 0.21.64:
  receipt start location is derived from the route, syndicate members' offline
  time is counted correctly, warnings are no longer shown in green, receipts no
  longer show other players' bonus lines.

* **0.21.68:** Fixes after the split — marketplace transfers between shards
  (purchased truck not visible / stayed with the seller; receipts with 0 km)
  and a database race that skipped payouts on arrivals. Known open bug: some
  trucks only drive 1 km/h (cause unknown — please report the receipt number).

* **0.21.129:** Full charger after the wait limit → automatic search for a
  reachable charger nearby (instead of limp mode); consumption while waiting
  calculated correctly incl. temperature; syndicate donations: equal donation =
  equal reward, correct leaderboard, donation quota immediately free again once
  a savings goal is reached; email address changeable in-game (web).

* **Night update 2026-11-24:** Limp mode capped at max. 50 km or 250 €;
  chargers right next to the route are prioritized and counted in the battery
  estimate; battery calculation after replanning fixed; if a charger is full
  another one is chosen automatically; database significantly relieved.

* **2026-11-23:** Server update after the split, database limit reached and
  raised; milestone: the 4,000th freight company was welcomed.

* **0.21.184 (2026-12-02):** Christmas action: additional **weekly goals scaled
  by fleet
  size** (action points per truck in five tiers, up to €45,000 and 450 coins
  per week — the fleet at the weekend counts). Routing fix for "route not
  calculable" (often Spain, Slovenia, Balkans): the calculation is retried
  with U-turns. Savings-goal prices now count only donated points, prestige
  points no longer count. Online status in leaderboards only shown when
  explicitly enabled (default: off); syndicate members' trucks can be hidden
  on the map; replanning at an occupied charger shows how full each
  alternative is; faster finance statistics; fully English UI; community
  links incl. the wiki in the menu.
  Additional web update: speedometer shows the speed matching the road sign;
  charging stations show the nearest city in parentheses; "nearest" sorting
  calculates from the correct truck — even while it is charging; syndicate
  members' offline times are now in sync (equal donation = equal rank);
  smaller fixes for receipts and the mobile keyboard. **Daily goals — new
  calculation**: strong days no longer push the goal up for the whole week,
  missed goals do not increase further the next day (all three daily goals) —
  see [Daily Goals](../02-mechanics/the-daily-goals.md). Route
  planning: "via route failed" errors down 94% after a server-side change.
  App update submitted to Apple and Google; the store review duration cannot
  be influenced.

* **0.21.210 (2026-12-05):** New **syndicate succession rules** (details:
  [Syndicate Roles](../07-syndicates/roles.md)): The treasurer can take over
  leadership with one button press after 7 days of leader inactivity (button
  first in the web client, in the app with the next app update); after 14 days
  the game takes over automatically (previously 30 days) — handing leadership
  to the treasurer if they were online, otherwise to the member with the
  longest membership and online time. The change is recorded in the log; for
  leaders inactive for more than 14 days, the rule applies immediately from
  the update. Also less GPU load (progress bars and the energy display redraw
  less often) and error reports now include the last graphics crashes when
  the map crashes (Android).

* **Night update 2026-12-07 (approx. 03:00):** Trucks with an empty battery
  now **wait at the charger** instead of being shuttled between two occupied
  ones; small stations now have at least **4 bays**, and routes avoid full
  chargers more strongly (applies immediately, also to trucks already
  waiting — queues in arrival order come with the next major update). The
  charge-target slider snaps back when the actual charge is higher, and the
  hint text becomes clearer. **Christmas weekly goals**: from the 2nd
  settlement week, all trucks count including those in the hall, capped at
  the number of depot slots (app description follows only with 0.22).
  **Syndicate tour**: the tour is generated on the first open of the day —
  also right after founding or joining — and legs of departed members are
  released automatically. Less GPU load in the browser (the map redraws only
  when needed) and a more even server distribution against sluggish dispatch.

* **0.21.223 (2026-12-08):** Christmas action — **Frost truck model rule**: only
  the first purchased Frost truck per model doubles the action points (further
  copies count single); action trucks can only be bought in the shop and
  marketplace if you do not already own that model (buyable again after
  selling).

### Version 0.20 — Syndicate Chat & Server Optimization (2026-11-18)

* **Syndicate chat with direct messages** (browser only at first, apps with
  store update; all platforms from 0.20.111)

* **New Terms of Service & privacy policy** (consent requested in-game)
* **Server optimizations:** routes loaded from a cache, the same route is no
  longer planned twice when dispatching, new load measurement to detect
  bottlenecks

* **Compensation:** flat +999 order coins per account for stranded deals and
  waiting times

* **0.20.75:** Fix for the tonnage unlock sequence (tiers can no longer be
  skipped, e.g. 18 t → 40 t) and the coin display

* **0.20.106 (2026-11-20):** Release on Google Play Store and Apple App Store
* **0.20.111 (2026-11-21):** Chat available for all players on web, iOS, Android

### Version 0.19 — Driver & Staff Management / PRO+ (2026-11-14)

* **Personnel system:** Hire and train drivers from depot level 2; two
  training slots with PRO+ (otherwise one)

* **PRO+ (14.99 €/month):** tour chain (up to three jobs in a row per truck,
  empty runs included), turbo booster (double charging speed), deviation from
  the factory spec per truck in the statistics

* **PRO (4.99 €/month):** electricity at 0.15 €/kWh, 10x loading/unloading,
  +25 % coins on every job, actual consumption per truck in the finances

* **Boost prices scale with depot size**
* **Release:** simultaneous across platforms after store review — web on
  14 November, apps followed within the next hours/days

### Black Friday (2026-11-26)

30 % discount on all coin packages for 24 hours (midnight to midnight, German
time), web only on [voltfracht.sgio.app](https://voltfracht.sgio.app). Not valid
in the iOS/Android apps (store constraints) and not on subscription prices.
Purchased coins are available on the account immediately.

### Christmas Action 2026 (until 2026-12-26)

Seasonal event with Christmas cargo (double kilometres), Frost-series action
trucks (Frost 7.5t for 1'999 coins, Frost 26t for 4'999 coins — once per
account,
earned coins only) and rewards up to rank 100. Details see
[Special Events](../04-events/2026-12-christmas.md).

### Version 0.18 — European Tour & Charging Overhaul

Released 2026-10-18 across Web, with mobile builds following after web
stabilization period.

#### Core Features

- **Syndicate Tour** — **Tour through Europe**: Daily 20-stage cooperative
  expedition with live map tracking of member trucks, stage progress bars, and
  tiered rewards at 5, 10, 15, and 20 completed stages. Syndicate members
  visible on map with names and real routes.

- **Charging Engine** — Station-swapping on active runs, minimum power filters,
  per-charger battery target state-of-charge, live plug queue countdowns with
  notifications when chargers become available, and dynamic plug availability
  display.

- **Low Power Mode** — Map-off rendering mode designed to eliminate 3D GPU load,
  reduce device heating, and save battery during long autonomous runs. Full
  functionality retained for route management, charging control, and HUD.

- **Syndicate Roles** — **Treasurer (*Kassenwart*)** role with financial
  management permissions, 10x community treasury expansion, single-click bulk
  donations, Leader crown icon (*Krone*), and automated alert banners for
  syndicate events.

- **Support System** — Direct in-game developer bug responses with push
  notifications, plus unique itemized receipt numbers (`Belegnummer`) for
  financial audit tracking.

- **Fleet Storage** — Instant vehicle sales directly from **The Hall (*Die
  Halle*)**, buying marketplace trucks directly into storage, custom truck
  naming, and storage management independent of depot slots.

- **Weather System** — Real daylight cycle implementation with temperature
  effects. Cold and heat reduce vehicle range, with route planner automatically
  accounting for weather impacts.

- **Fair-Play Policy** — New Terms of Service section (consent required at next
  login): no scripts, bots, macros, auto-clickers, or access to the game outside
  the provided client; no account sharing, selling, or trading. Game-action
  timestamps are logged for 90 days (no IP, device, or content data). Escalation
  order: inquiry first, then warning, then suspension. Applies only after
  consent, not retroactively.

#### Patch Updates

##### 0.18.409–0.18.411 (2026-11-09) — Server load after livestream

- **Incident**: From around 21:30, dispatching trucks sometimes took very long
  or failed entirely; with roughly 1,500 trucks driving, the game server
  could no longer keep up with route calculation (load from the livestream
  influx). Restarts at 22:45 and at noon only helped briefly.

- **0.18.409** (06:30): When the OSRM routing server is overloaded, planning
  no longer keeps looking for ever-larger detours; it retries once and then
  reports "server busy".

- **0.18.410** (13:30): Route planning now computes significantly less, with
  the same result. Since then, with over 1,400 trucks driving, the server
  runs at about half its capacity; planning usually takes only fractions of
  a second.

- **0.18.411** (15:00): New metrics to detect bottlenecks earlier. Players
  were briefly disconnected at each of these updates.

##### Silent server update (2026-11-08)

- Short interruption to add measurement parameters during the livestream
  rush.

##### Silent server update (2026-11-05) — Measurement & DB hardening

- **Dispatch**: Route planning averages 250 ms, every tenth dispatch takes
  over 1.3 s, long tours up to 7 s; database share only about 13 %.

- **Deal handshake**: averages 400 ms, worst case 7.5 s — only the first
  handshake of the day is affected (search in the finance journal); the
  matching index is optimized directly in 0.19.

- **Security**: One account queried the same table every 20 s around the
  clock for over a week (38,777 attempts, all logged and denied). Database
  access is being hardened so such queries get blocked earlier.

##### 0.18.396 (2026-10-30) — Ferry Charging Planning Fix

- **Ferry Charging Planning**: The charging planner treated the ferry port as a
  destination, so before a crossing it charged only what was needed to reach
  the harbor — not the configured target state-of-charge. Root cause: the
  0.18.232 cap that limits the last charging stop before a destination to the
  actually required amount. Applies from the next route planning; ongoing tours
  keep their existing plan.

- **Harbor Leg**: The harbor stage still only requires 50 km of remaining range
  on arrival at the port. Whether this suffices in practice is being monitored
  through player feedback on ferry crossings in the coming days.

##### 0.18.394 & 0.18.395 (2026-10-29)

- **Client**: Swiss flag display corrected.
- **Planning**: Route calculation display issue reported by a player fixed,
  plus several smaller fixes noticed alongside.

##### 0.18.389 (2026-10-28) — Server Performance Overhaul

- **Routing Server**: Responses exceeded the send buffer and aborted
  mid-transmission (283 aborts in the hour before the fix; zero since). Route
  calculation time dropped from ~3.5 s to under 1 s.

- **Charging Plan Completeness**: Long tours occasionally went out with no
  charging plan at all (reported case: 4'107 km to Helsinki with zero charging
  stops). After the fix, none of 139 long tours were affected.

- **Charger Search**: Searching for charging stations along a route performed
  over 20 million unnecessary computation steps per planning run; rebuilt.

- **Finance Page**: A new booking type was not recognized by the category
  overview, sending the finance page into an error state for ~1.5 hours before
  being fixed.

##### Deal Payout Bug & Compensation (2026-10-27)

- **Bug**: Players who negotiated a deal for a long trip, dispatched the truck,
  and logged out lost the deal bonus on arrival — on re-login the deal was
  discarded as expired because the truck had already arrived.

- **Server Update**: 09:00, ~10 minute pause. Bug sealed.
- **Compensation**: 938 deliveries across 90 accounts totalling €39'951'786 in
  lost deal bonuses (smallest case €3'335, largest €124'450). Each case
  reconstructed individually; 82 cases excluded (truck already en route before
  the handshake, a second truck to the same city, or the trip started after
  the deal expired). Compensation paid as individual bookings in finances.

- **Leaderboards**: Pumpkin leaderboard unaffected (kilometre-based). Wealth
  leaderboard shifts only marginally — 0.3 % of total player wealth; 60 accounts
  change rank (largest climb +4 places, largest drop −2), top 10 unchanged.

- **Android**: Version 0.18.382 is now available on Google Play.

##### 0.18.386 (2026-10-27) — Dispatch & Deal Latency

- **Server Update**: 01:00, offline for ~15 minutes. Running tours unaffected.
- Targets delays when dispatching trucks and handling deals. Root cause not yet
  fully identified; tuning parameters included for the coming days.

- **Weather Query**: On repeated errors, now falls back to the last known value
  instead of blocking requests.

- **Routing Under Load**: The OSRM query buffer was increased. Peak load now
  exceeds 1'500 simultaneously driving trucks; since 0.18 every en-route truck
  can be replanned manually and every slider change triggers a new route
  calculation — the resulting load had been underestimated.

##### Silent Security Update (2026-10-25)

- Latest security patches applied server-side. No version change (remains
  0.18.382).

##### 0.18.382 (2026-10-22)

- **Server Update**: Scheduled for 01:00, server restart required (tours
  continue, reconnection needed)

- **Charging Stop Ownership**: User-modified stops (column swapped or
  target SoC adjusted) now display a hand icon and are preserved during
  route replanning. Planner adds intermediate stops if needed rather than
  replacing user stops.

- **Remove Stop Button**: New "Remove stop" button allows deletion of
  redundant charging stops without full route rebuild. Planner prevents
  removal only if stop is essential.

- **UI Fixes**: Dashed line reliably indicates empty trips to chargers.
  Kilometre display formatting now consistent across all views.

- **Mobile Apps**: New builds submitted to Android and iOS stores, containing
  all 0.18 features (Tour through Europe, savings pot, used truck purchase
  into The Hall, plug queue countdowns, per-category notifications, and
  complete charging planning). Release timing depends on store review.

##### 0.18.376 & 0.18.377 (2026-10-21)

- **Ferries**: Fixed ferry symbol incorrectly applying to 15 km land approach
  on each side, creating approximately 12'500 km of free travel. Now only
  actual sea crossings are zero-cost; land travel consumes energy normally.

- **Used Marketplace**: Trucks can now be purchased directly into The Hall.
  Previously blocked when depot was full despite available Hall slots. Slot
  counting now matches shop behavior: stored trucks and own listings do not
  block depot slots.

- **Charging Stops**: Reachability calculations corrected for
  station swapping.
  Zero-benefit stops (e.g., 36%→36%) now skippable.

- **Display**: Loading/unloading now shows correct status with progress
  instead of generic travel status. Menu and leaderboard stability improved.
  White tour line visibility restored.

- **Syndicate & Notifications**: Leader actions now provide explicit feedback
  on rejection reasons. All four notification categories are now accessible
  with browser toggle.

- **Android**: Google login defect fixed (app used incorrect credentials since
  launch). Requires Store update; until then, use voltfracht.sgio.app in
  browser for same account access.

##### 0.18.362 (2026-10-20)

- **Charging Stops**: Station swapping reachability and distance calculations
  fixed. "Nicht erreichbar" now correctly indicates distance issues rather
  than offline status. Plug availability updates live instead of freezing at
  first state. Wishlist stations can be further off-route.

- **Freight Exchange**: "Nur mein Standort" now correctly finds cargo near
  charging stations. Location persistence after arrival fixed, preventing
  erroneous empty leg calculations.

- **Sparmodus**: Stationary trucks can now be sent to charge (previously
  required map view). Charging panel displays target truck with switching
  capability. Trucks at chargers no longer hide the entire panel.

- **UI**: White tour chains restored on map. Boost notifications attached to
  action button. Daily goals scaled more gradually for top players.

##### 0.18.315 (2026-10-18)

- **Routes**: Fixed "truck cannot proceed" errors around Calais caused by
  boundary crossing the Channel, creating island effect for 38 chargers.
  Display distance now shows actual route distance (e.g., Split-Bari
  corrected from 272 km to 1'441 km). "Arrival 0 %" fixed for distant
  chargers.

- **Syndicate & Tour**: White tour line now appears on map regardless of prior
  syndicate access. Savings goals pay full rewards (previously at 1/10th).
  Points now visible in finances. "Fahrbar" filter no longer shows completed
  own stages. Stage acceptance pre-selects truck at location.

- **Dealmaker**: Fixed overly aggressive demand cap flattening the curve.
  Curve peaks restored.

- **UI**: Fixed windows becoming unreachable on smaller screens. Hall sales
  work again even with full depot. Navigation bar restored on Android without
  map. Map tab no longer counts stored trucks as "in transit". Charger
  occupancy now visible on open instead of requiring tap. Status messages no
  longer appear in English.

- **Notifications**: Eliminated duplicate push banners while in-game.

**Release Process**: Version 0.18 underwent 5-7 day internal testing with
community participants on test server before web release. Mobile Store builds to
follow after web stabilization and bug collection period.

---

### Version 0.17.200 — Display Fixes & Halloween Special Launch

Released 2026-10-04 across Web.

#### System Improvements

* Fixed Discord link in game settings (previous time-limited invitation expired,
  replaced with permanent link)

* Coin breakdown display now correctly itemizes: Base Coins, PRO Bonus, and
  Total Coin Credit (previously appeared as confusing additions)

* 44t truck payload bar visibility restored in dark theme (bar colour
  matched background)

* Channel addresses moved to database for centralized management without
  requiring app releases

### Halloween Special Event (2026-10-03 - 2026-10-31)

* **Pumpkin Cargo**: Special seasonal freight available only as 7.5 t and 18 t
  orders. 40 t trucks receive 18 t payout with no size advantage.

* **Spectre Trucks**: Limited Halloween edition Spectre 7.5 t 2026 and Spectre
  18 t 2026 with double points for pumpkin cargo

* **Leaderboard**: Dedicated weekly rankings with rewards for pumpkin hauling

!!! info
    Verified through analysis of 79'000+ real bookings from previous week -
    coin calculations were always correct; only display was misleading. No
    changes
    to actual payouts. Web-only update. Mobile apps require Store update; use
    [voltfracht.sgio.app](https://voltfracht.sgio.app) in browser for immediate
    access with same account and progress.

---

### Version 0.17 — Storage Hall & Marketplace Filters

Released 2026-09-30 across Web and Mobile stores.

* **The Hall**: Vehicle storage facility allowing dispatchers to park
  idle trucks off-slot, preserving mileage and resale value without
  selling. Trucks in Hall do not consume depot slots.

* **Freight Exchange Upgrade**:
    * Multi-select cargo group filters with collapsible filter panels
    * Location-based proximity search (*Nur mein Standort*)
    * Tonnage filtering
    * Revenue yield sorting (*Umsatz/km*)
    * Freight exchange now loads only when tab is opened, reducing mobile data
      usage and battery consumption

* **Deals Integration**:
    * Direct deal indicators on job listings
    * Quick links connecting active deals to freight exchange searches
    * Deal handshake now evaluates click rather than arrival
* **Fair-Play Rules**:
    * Removal of Coin-to-Euro currency conversions (prevented ranking
      exploitation)

    * Capping Coin-funded depot slot upgrades at Level 8
    * Coins valid only for action trucks, once per account
* **Bug Fixes**:
    * Fixed new players starting with 0 € outside 37 cities (start capital
      present but not displayed)

    * Fixed app reloading on every third new player with 10-12 second hang
    * Fixed missing kilometer markers corrupting entire tours
    * PRO bonus now displayed in settlements (was being paid but not shown)
    * "Profitability per vehicle" no longer duplicates vehicles on reload
    * Own depot now always shows correct flag

#### Patch Update

##### **0.17.198** (2026-10-02)

- Tonnage filtering in freight exchange, fleet
  info visible in syndicate leaderboard, charging screen cleanup, mobile
  temperature optimization through reduced background loading

---

### Version 0.16 — Stability & Connectivity

Released 2026-09-29.

* **Connection Stability**:
    * Fixed map loop rendering crashes on iOS hardware
    * Optimized server-client web socket reconnects
    * Reduced data transfer on connection (no longer sending all player routes,
      only user's own routes)

* **Performance**:
    * Server-side fixes for database access bottlenecks during player surges
    * Server optimizations significantly reduced response times
* **Economic Adjustments**:
    * Removed Coin-to-Euro currency conversion
    * Depot slot upgrades with Coins capped at Level 8
* **Bug Fixes**:
    * Trucks with less than 10 % battery no longer permanently stuck (fixed
      outdated charger IDs)

    * PRO bonus no longer drops to 0 % when arriving while offline
    * Fixed trucks missing from fleet overview after offline completion (display
      error only; trucks were never actually lost)

    * Delivery notifications now show correct credited amount
    * iOS: Fixed keyboard causing content to jump out of view
    * Mobile: Reduced charger icon size on Europe view to prevent map
      obstruction

---

### Version 0.15 — Used Truck Marketplace

Released early September 2026.

* **P2P Marketplace**: Player-to-player vehicle trading with customizable
  listing prices and instant depot slot release upon posting.

* **Instant Sell (*Sofortverkauf*)**: Algorithmic instant cash liquidation based
  on mileage depreciation.

* **Early Bird 7S**: 30-day limited collector e-truck with a nominal market
  value of €150'000.

* **Responsive Mobile UI**: Complete landscape layout redesign and simplified
  mobile navigation panels.

* **Bug Fixes**: Addressed connection stability issues affecting iOS users with
  version 0.15.70 (excessive data transfer causing disconnections).

---

### Version 0.14 & Earlier — Core Engine Launch

Released August 2026.

* **Simulation Foundation**: Launch of the core European logistics map spanning
  31 countries and 103 cities.

* **Data Stream Integrations**: Integration of OpenChargeMap station data,
  ENTSO-E daily spot energy pricing, OSRM routing, HERE traffic, and SRTM
  elevation profiles.

* **Vehicle Classes**: Initial deployment of 7.5 t, 18 t, 26 t, and 44 t
  electric truck classes.
