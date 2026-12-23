# KingAI PinPanel for the Snapmaker U1

A pinout CSV goes in, a colour-coded breakout box comes out, split by toolhead.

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
