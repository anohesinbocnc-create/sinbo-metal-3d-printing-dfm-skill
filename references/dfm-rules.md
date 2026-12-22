# Sinbo Precision — Metal 3D Printing DFM Rule Book

Rule IDs `AM-01` … `AM-18`. Shop defaults for **laser powder bed fusion (LPBF)** —
also called DMLS (Direct Metal Laser Sintering) / SLM (Selective Laser Melting).
Confirm with the print shop and a build simulation.

**Severity scale:** `BLOCKER` = cannot print / unsupported / trapped powder ·
`WARNING` = warp, support cost, tolerance not as-built · `NOTE` = suggestion.

---

### AM-01 — Minimum wall thickness

| Material | Minimum wall | Recommended |
|---|---|---|
| Titanium Ti-6Al-4V | 0.5 mm | ≥ 1.0 mm |
| Aluminium AlSi10Mg | 0.4 mm | ≥ 1.0 mm |
| Stainless 316L / 17-4PH | 0.4 mm | ≥ 1.0 mm |
| Inconel / CoCr | 0.4–0.5 mm | ≥ 1.0 mm |
| Copper | 0.5 mm | ≥ 1.0 mm |

- Thin walls can print but distort / curl; thin vertical fins are harder than thin
  horizontal plates.
- A 0.4–0.5 mm feature is at the edge of resolution (layer 30–50 µm, laser spot
  ~50–100 µm).
- **Fix:** thicken to ≥ 1 mm unless the thin feature is tiny / non-structural.

### AM-02 — Overhang angle (45° rule)

- Surfaces less than **45° from the horizontal** need support (measured from the
  build plate / horizontal plane).
- Self-supporting: wall angle ≥ 45° from horizontal (i.e. 45° chamfer under a boss).
- Horizontal bridges span need supports if longer than ~ 2–3 mm.
- **Fix:** add a 45° chamfer / teardrop under the overhang, re-orient the part, or
  accept supports + removal marks.

### AM-03 — Support accessibility

- Supports are removed **mechanically after the build** — they must be reachable
  with tools (no supports inside a closed internal cavity).
- Support contact leaves rough scars — put supports on non-functional faces.
- **Fix:** design openings / access; or re-orient so the supported face is hidden.

### AM-04 — Build orientation

- Orientation affects: supports (AM-02), surface roughness (up-skin smooth, down-skin
  rough), layer-line direction, roundness of holes, warp and build height/time.
- Put critical flat faces / sealing surfaces facing **up** or on a side.
- Cylindrical bores built at an angle become oval → orient axis vertical or leave
  machining allowance.
- **Fix:** choose orientation to minimise supports + keep critical surfaces up; mark
  it on the drawing.

### AM-05 — Layer thickness

- Typical: **20–60 µm** (30–50 µm common). Thinner layer = smoother surface but
  slower build (more layers per height).
- Visible stair-steps on shallow-angle surfaces depend on layer thickness.
- **Fix:** choose layer for the roughness needed; roughing pass 60–80 µm possible.

### AM-06 — As-built surface finish

- As-built Ra ≈ **6–12 µm** on vertical faces; down-facing surfaces are rougher;
  up-facing faces smoother.
- Post options: bead blast / shot peen (matte, Ra ~3–6 µm), machining (flat faces),
  electropolish (stainless / Ti), micro-machining.
- **Fix:** state which faces are functional (need machining) vs cosmetic.

### AM-07 — Tolerance capability

| Dimension | As-built tolerance |
|---|---|
| ≤ 50 mm | ±0.1 mm |
| 50 – 200 mm | ±0.2 mm |
| > 200 mm | ±0.3 mm |

- Warp, shrink and layer effects make metal printing looser than CNC.
- Tight fits (H7 bores, bearing seats, threads) → **post-machining** is normal:
  add 0.2–0.5 mm machining allowance on critical faces.
- **Fix:** leave stock on fit features; machine after printing; or use inserts.

### AM-08 — Residual stress and warp

- The rapid melt/solidify cycle leaves **residual stress** → thin, tall, or large
  flat parts can warp or crack.
- Mandatory **stress-relief heat treatment** before removing the part from the plate
  (for Ti, steel, Inconel).
- Supports anchor the part; the plate anchors the build.
- Large flat plates: add ribs or print on edge; avoid unsupported thin flats.
- **Fix:** orientation, supports, stress relief; HIP for fatigue-critical parts.

### AM-09 — Powder removal & escape holes

- A sealed hollow cavity will stay full of metal powder → wasted weight, contamination.
- Add **escape holes ≥ 3 mm** (2–3 holes) at the lowest point(s) for drainage.
- Complex internal channels: must be evacuable (line of sight or via exits).
- **Fix:** add escape holes; or open the cavity; or redesign as lattice.

### AM-10 — Hollow and lattice structures

- Hollow wall thickness **≥ 1.0 mm** (larger for large parts).
- Lattice / gyroid infill: density typically **10–30 %**, strut ≥ 0.4–0.8 mm.
- Lattice saves weight and build time but needs powder removal (AM-09).
- **Fix:** replace solid thick sections with lattice (weight, warp, cost).

### AM-11 — Printed holes

- Holes below **Ø0.5–1 mm** may close up / come out undersize. Design **Ø ≥ 1 mm**;
  small holes can be printed oversize and reamed.
- Round holes tend to come out slightly smaller → allow ~0.05–0.1 mm compensation.
- Blind holes: depth ≤ 2–3× Ø for clean powder removal.
- **Fix:** enlarge or ream after printing; add machining allowance.

### AM-12 — Threads

- Do **not** print fine threads (below ~M6 unreliable) — print a pilot hole or boss
  and **tap after printing**, or use a threaded insert / HeliCoil.
- Design the pilot diameter per the thread maker's table; leave a boss with enough
  wall for the thread.
- **Fix:** post-tap or insert.

### AM-13 — Dimensional compensation

- The printer scales / offsets to compensate for shrinkage and beam offset — the
  shop adds compensation factors.
- Design nominal; don't pre-compensate artifically unless the shop asks.
- **Fix:** tell the shop which features are fits; they apply compensation.

### AM-14 — Solid blocks and large volume

- Large solid blocks take long, warp and cost a lot (powder + time).
- **Fix:** hollow to 1–2 mm wall + lattice; design channels; split the part if large.

### AM-15 — Materials

| Alloy | UTS (MPa) | Notes |
|---|---|---|
| Ti-6Al-4V (ELI) | ~ 900–1100 | aerospace/medical, light, HIP for fatigue |
| AlSi10Mg | ~ 400–450 | light, good thermal, heat-treatable |
| SS 316L | ~ 500–550 | corrosion, good ductility |
| SS 17-4PH | ~ 1000+ (H900) | high strength, heat treated |
| Inconel 625 / 718 | ~ 800–1200 | high temp / corrosion |
| CoCr | ~ 900–1200 | wear / medical |
| Copper / Cu alloys | ~ 300–400 | thermal conductivity |
| Tool steel (e.g. 1.2709) | ~ 1800–2000 | tooling, heat treated |

### AM-16 — Post-processing flow

1. **Stress relief** — before cutting from the plate (mandatory for Ti / steel).
2. **Cut from build plate** — wire EDM / band saw.
3. **Support removal** — mechanical / EDM.
4. **Heat treatment / HIP** — per material / fatigue requirement.
5. **Surface** — bead blast, shot peen, electropolish, or **CNC machining** on
   critical fits.
6. **Inspection** — CMM, CT scan for internal channels, density, tensile coupons.

### AM-17 — Build envelope

- Typical LPBF build sizes: 250 × 250 × 325 mm up to 400 × 400 × 500 mm (machine
  dependent); part + supports must fit.
- Build height = part height + supports + plate margin (~10–20 mm).
- **Fix:** confirm the machine envelope before final design.

### AM-18 — QA and inspection

- **CT scan** for internal channels / lattices / residual powder.
- **Density** (relative density ≥ 99.5 % typical) — from the parameter set.
- **Mechanical test coupons** printed with the build for critical parts.
- Powder reuse policy (contamination control) for the material datasheet.
- **Fix:** specify CT / coupon requirements up front (cost).

---

## Cost notes

Metal 3D printing cost ≈ **machine time** + **powder** + **supports** + **post**:

1. **Build height / machine time** — layers × scan area; orientation, layers, part
   height matter.
2. **Powder** — metal powder price (Ti, Inconel high), + unused powder handling.
3. **Supports** — add time, material and removal labour.
4. **Post-processing** — stress relief, HIP, machining, surface.
5. **Inspection** — CT scan adds cost.
6. **Quantity** — no tooling; lower unit price at higher build fill; compare with
   CNC after ~ 50–200 pcs depending on geometry.

**When metal 3D printing wins:** internal channels / latices / topology-optimised
shapes, low quantity, impossible-to-machine geometry, or a fast spare part.
**When it loses:** simple geometry, tight tolerances without machining, large solid
blocks, high volume.

> AI生成
