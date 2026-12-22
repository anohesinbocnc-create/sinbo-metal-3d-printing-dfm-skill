# Sinbo Precision — Metal 3D Printing: Materials & Post-processing

## Common LPBF alloys & properties (typical, depends on parameter set)

| Alloy | Density (g/cm³) | UTS (MPa) | Elongation % | Heat treat | Typical use |
|---|---|---|---|---|---|
| Ti-6Al-4V (Grade 5 / ELI 23) | 4.43 | 900–1100 | 10–15 | HIP + anneal | aerospace, medical, lightweight |
| AlSi10Mg | 2.67 | 400–450 | 5–8 | T6 optional | heat exchangers, lightweight |
| SS 316L | 7.98 | 500–550 | 30 | stress relief | corrosion, chemical, ducts |
| SS 17-4PH | 7.78 | 1000–1300 (H900) | 5–10 | H900 | high strength parts |
| Inconel 625 | 8.44 | 800–900 | 20–30 | stress relief | high temp / corrosive |
| Inconel 718 | 8.19 | 1100–1400 | 10–15 | solution + age | high temp, aerospace |
| CoCr (CoCrMo) | 8.4 | 900–1200 | 8–15 | — | wear / medical implants |
| Cu (CuCrZr) | 8.9 | 250–400 | 15–20 | — | thermal, heat sinks |
| 18Ni300 maraging / 1.2709 tool steel | 8.1 | 1800–2000 | 3–5 | age hardening | moulds, tooling |

## Process variants

| Variant | Full name | Notes |
|---|---|---|
| DMLS | Direct Metal Laser Sintering | EOS term |
| SLM | Selective Laser Melting | common term |
| LPBF | Laser Powder Bed Fusion | ISO/ASTM umbrella term |
| EBM | Electron Beam Melting | higher temp, coarser, vacuum |
| DED | Directed Energy Deposition | larger parts, cladding / repair |
| Binder jetting | Binder Jetting (BJ) | green part → sinter, lower-cost, high volume |

The DFM rules in this skill apply primarily to **LPBF (DMLS/SLM)**.

## Post-processing sequence

1. **Stress relief** (before cutting from the plate) — mandatory for Ti, steel &
   Inconel; furnace cycle per material.
2. **Plate removal** — wire EDM or band saw.
3. **Support removal** — pliers / machining / EDM.
4. **HIP** (Hot Isostatic Pressing) — closes internal porosity, improves fatigue
   life (aerospace / medical often require).
5. **Heat treatment** — anneal, solution + age, H900 etc.
6. **Surface finishing** — bead blast, shot peen, tumble, electropolish, machining.
7. **CNC machining** — for fits, bores, threads, sealing faces.
8. **Inspection** — CMM, CT scan, density, tensile coupons.

## Tolerances and allowances

| Feature | As-built | After machining |
|---|---|---|
| Linear ≤ 50 mm | ±0.1 mm | ±0.02 mm |
| Linear 50–200 mm | ±0.2 mm | ±0.05 mm |
| Linear > 200 mm | ±0.3 mm | ±0.05 mm |
| Hole Ø | may be under-size 0.05–0.1 mm | ream to H7 etc. |
| Threads | not printed | tap / insert |
| Surface roughness | Ra 6–12 µm | Ra 0.8–3.2 µm (milled) |

Add machining allowance: 0.2–0.5 mm on faces to machine (or print undersize / add
material per shop).

## When metal 3D printing is the right choice

- Internal channels, conformal cooling, lattices and topology-optimised shapes
  (impossible to machine).
- Low quantity (1–~200 pcs) of complex metal parts.
- Lightweight structures (Ti / Al).
- Spare parts / legacy parts without drawings.
- Medical / dental / aerospace one-offs.

When it is **not** the right choice:

- Simple blocks / plates / shafts → CNC cheaper and more accurate.
- Large solid volumes → slow, expensive, warp.
- Very high volumes → MIM / die casting / stamping / PM cheaper.
- Tight fits without machining → add post-machining or choose CNC.

> AI生成
