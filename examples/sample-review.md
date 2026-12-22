# Example — Sinbo metal 3D printing DFM review

**Input prompt:** "Review this Ti-6Al-4V bracket for LPBF: a 30° overhang on the bottom
face, a sealed hollow cavity with no escape hole, Ø10 H7 bore (±0.02 mm), Ø0.6 mm
cooling holes, wall 0.5 mm, 20 pcs."

**Calculator runs**

```text
$ python3 scripts/sinbo_metal_3dprinting_dfm.py overhang --angle 30
overhang 30° from horizontal → NEEDS SUPPORT (target ≥ 45°)
WARNING: overhang 30° < 45° from horizontal — add a 45° chamfer, re-orient, or accept supports + removal marks

$ python3 scripts/sinbo_metal_3dprinting_dfm.py wall --thickness 0.5 --material ti
ti · wall 0.5 mm → THIN (min 0.5, recommended 1)
WARNING: wall 0.5 mm < recommended 1 mm — distortion risk

$ python3 scripts/sinbo_metal_3dprinting_dfm.py hole --dia 0.6
Ø0.6 → CAUTION
WARNING: Ø0.6 mm < 1 mm — likely undersize; print oversize & ream

$ python3 scripts/sinbo_metal_3dprinting_dfm.py tolerance --dim 50 --tol 0.02
50 mm ±0.02 → POST-MACHINING (as-built capable ±0.1)
WARNING: ±0.02 mm tighter than as-built ±0.1 mm at 50 mm — leave 0.2–0.5 mm machining allowance

$ python3 scripts/sinbo_metal_3dprinting_dfm.py escape --dia 0.6
escape hole Ø0.6 → TOO SMALL (need ≥ 3 mm)
```

**Output**

## Sinbo metal 3D printing DFM review — bracket

Material: Ti-6Al-4V | Process: LPBF | Layer: 40 µm | Qty: 20
Verdict: **FIX BEFORE BUILD**

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | AM-02 | 30° overhang on the bottom face → needs support | Add 45° chamfer or re-orient |
| 2 | BLOCKER | AM-09 | Sealed hollow cavity has no escape hole → trapped powder | Add 2–3 × Ø4 mm escape holes |
| 3 | WARNING | AM-07 | Ø10 H7 bore ±0.02 is tighter than as-built ±0.1 at 50 mm | Leave 0.2–0.5 mm and ream after printing |
| 4 | WARNING | AM-11 | Ø0.6 mm cooling holes below Ø1 mm → likely undersize | Print at Ø0.8–1.0 and ream |
| 5 | WARNING | AM-01 | Wall 0.5 mm is the Ti minimum (recommended 1.0 mm) | Thicken to ≥ 1.0 mm if stressed |
| 6 | NOTE | AM-16 | No stress-relief / HIP / post-processing stated | Specify stress relief; HIP if fatigue-critical |
| 7 | NOTE | AM-04 | Build orientation not specified | Mark critical faces up; check supports |

**Cost hints:** fixing #1–#2 removes supports and the rejected-for-powder risk;
machining only the H7 bore after printing is much cheaper than tight as-built tolerance.

> General shop defaults — confirm with the print shop and a build simulation.

> AI生成
