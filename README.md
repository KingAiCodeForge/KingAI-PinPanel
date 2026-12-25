# KingAI PinPanel for the Snapmaker U1

A pinout CSV goes in, a colour-coded breakout box comes out, split by toolhead.

## Snapmaker U1 Hardware Sponsorship voting

PinPanel is listed in the official Phase 2 hardware sponsorship ballot as **#45360**. [View the voting gallery](https://app.easypromosapp.com/gallery/3056330/428320) and search for PinPanel or #45360. Each verified voter selects three distinct projects; voting closes 3 January 2027 at 23:59 UTC (4 January, 10:29 am Adelaide time).

[Official Snapmaker forum submission](https://forum.snapmaker.com/t/u1-sponsorship-pinpanel-a-pinout-table-in-a-colour-coded-breakout-box-out/45360). Sponsorship is not yet awarded.

    python pinpanel.py examples/obd2_j1962.csv -o build/obd2_review
    python check.py examples/obd2_j1962.csv build/obd2_review

Each build needs a new directory. Needs OpenSCAD; checks also need trimesh, shapely and scipy.

| Toolhead | Files | Material |
|---|---|---|
| 1 | panel.stl, tray.stl | PETG, dark |
| 2 | marks.stl | PETG, white |
| 3 | power.stl | PETG, red |
| 4 | flex.stl | TPU |

Pin types: `power` red square, `ground` white bars, `signal` white ring, `other` label only.
Hardware: 4 mm banana sockets for 8 mm holes, four M3 screws, cable, inline fuse. Low-voltage bench use only.
Status 23 Dec 2026: CAD only, never sliced or printed. Snapmaker U1 Innovation Fund Phase 2 entry.
Licence: MIT for code, CC BY 4.0 for models.
