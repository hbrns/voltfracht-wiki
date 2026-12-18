# Vehicles & Truck Classes

VoltFracht offers five different electric truck classes, each designed for
specific logistics roles in European transport networks. All trucks drive
autonomously once dispatched — route planning,
[charging stops](../02-mechanics/routing-charging.md) and delivery run
automatically.

---

## Overview of Vehicle Classes

- [7.5 t](trucks/7.5t/index.md) — Light Distribution — Urban delivery &
  regional starter runs
- [18 t](trucks/18t/index.md) — Medium Transport — Regional distribution & event
  transport
- [26 t](trucks/26t/index.md) — Heavy Rigid — Urban logistics & medium transport
- [40 t](trucks/40t/index.md) — Semi-Trailer — Long-distance cross-border
  logistics
- [44 t](trucks/44t/index.md) — Heavy Semi-Trailer — Long-distance cross-border
  heavy transport
- [120 t](trucks/120t/index.md) — Heavy Haulage (since 0.22) — tractor with two
  escort vehicles, slower but better paid

All vehicles with specs and images: [truck overview](trucks/index.md).

Special events and event vehicles: [Events](../04-events/index.md).

---

## Performance Factors for All Vehicle Classes

All truck classes are influenced by the same core performance variables:

* **Payload weight**: Heavy cargo increases energy consumption per km
* **Topography**: [SRTM elevation
  data](../01-getting-started/real-world-data.md)
  affects battery consumption on inclines and energy recovery on declines.
  Slope is measured as an **average over 4 km** (display up to 12 %); the
  elevation meters are distributed over these 4 km — total energy consumption
  remains unchanged.
* **Weather**: Temperature cycles affect battery efficiency and HVAC power
  consumption
* **Charging infrastructure**: Plug availability and queues affect route
  duration
* **Energy costs**: ENTSO-E spot prices vary by country and affect margins
* **Speed display**: The app shows the **average speed**, not the top speed —
  purely cosmetic, since duration and consumption are already calculated
  exactly.
