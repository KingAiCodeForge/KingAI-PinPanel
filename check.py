"""Geometry checks on a finished build: python check.py <csv> <build folder>"""
import math, sys
import trimesh
from pathlib import Path
from pinpanel import load, BED, parts_for, scad
pins = load(sys.argv[1]); out = Path(sys.argv[2])
names = parts_for(pins)
expected = {f"{name}.stl" for name in names}
actual = {p.name for p in out.iterdir() if p.suffix.lower() == ".stl"}
if actual != expected:
    sys.exit(f"FAIL: missing {sorted(expected - actual)}, unexpected {sorted(actual - expected)}")
source = out / "pinpanel.scad"
if not source.is_file() or source.read_text(encoding="utf-8") != scad(pins):
    sys.exit("FAIL: generated source does not match the supplied CSV and current generator")
m = {n: trimesh.load(f"{out}/{n}.stl") for n in names}
fails = [f"{n} is not a closed solid" for n in names if not m[n].is_volume]
lo = [min(x.bounds[0][i] for x in m.values()) for i in range(3)]
hi = [max(x.bounds[1][i] for x in m.values()) for i in range(3)]
size = [round(b - a, 1) for a, b in zip(lo, hi)]
if max(size) > BED: fails.append(f"too big for the bed: {size}")
if abs(lo[2]) > 0.01: fails.append("parts do not sit on the bed")
# Every jack hole must be open at its nominal size, measured on a slice through the panel.
panel = m["panel"]
section = panel.section([0, 0, 1], [0, 0, 1.2])
if section is None:
    sys.exit("FAIL: no panel at the inspection height")
flat = section.to_2D()[0].polygons_closed
if not len(flat):
    sys.exit("FAIL: no closed panel outline")
flat = sorted(flat, key=lambda p: -p.area)
dia = sorted(round(2 * math.sqrt(p.area / math.pi), 2) for p in flat[1:])
area = flat[0].area - sum(p.area for p in flat[1:])
jacks = [x for x in dia if x > 5]
if not jacks or area <= 0:
    sys.exit("FAIL: missing jack holes or invalid panel area")
if len(jacks) != len(pins) or any(abs(x - 8) > 0.1 for x in jacks): fails.append(f"jack holes wrong: {jacks}")
# Pockets and inlays must add up to one flush, solid panel.
want = area * 3
got = panel.volume + sum(m[n].volume for n in names if n in ("marks", "power"))
if abs(got - want) / want > 0.001: fails.append(f"inlays do not fill pockets: {got:.1f} vs {want:.1f}")
print(f"{out}: size {size} mm, {len(jacks)} jack holes {min(jacks)}-{max(jacks)} mm, solids {names}, fill error {abs(got-want)/want:.4%}")
print("FAIL: " + "; ".join(fails) if fails else "PASS"); sys.exit(bool(fails))
