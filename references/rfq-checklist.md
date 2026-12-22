# Sinbo Precision — Metal 3D Printing RFQ Checklist

## What to send for a metal print quote

| # | Item | Why it matters |
|---|---|---|
| 1 | **3D STEP** (exact geometry to print) | Build preparation / supports / slicing |
| 2 | **2D drawing** — critical dims, tolerance, datum, finish faces | As-built vs post-machined |
| 3 | **Alloy** (Ti-6Al-4V, AlSi10Mg, 316L, 17-4PH, Inconel, CoCr…) | Powder cost + process parameters |
| 4 | **Quantity** | Build nesting; price per part |
| 5 | **Build orientation** preference / critical faces | Support + surface + accuracy |
| 6 | **Post-processing** — stress relief, HIP, heat treatment, bead blast | Cost & lead time |
| 7 | **Machining allowance** / machined features | Faces, bores, threads: how much |
| 8 | **Surface finish** requirement | Bead blast / electropolish / machining |
| 9 | **Inspection** — CT scan, coupons, density report | Adds cost + lead time |
| 10 | **Lead time, shipping, packaging** | Freight terms |

## Cost drivers

1. **Build time** — machine hours: part height × layers, scan area; number of parts
   per build.
2. **Powder** — alloy price (Ti, Inconel expensive) + powder handling / reuse.
3. **Supports** — volume + removal labour.
4. **Post-processing** — stress relief, HIP, heat treat.
5. **Machining** — bores, threads, sealing faces.
6. **Inspection** — CT scan, coupons.
7. **Quantity** — no tooling; nesting reduces per-part price.

## Quick ways to reduce cost

- Reduce part height / orient to fit more parts per build.
- Hollow thick sections → lattice 10–30 % instead of solid.
- Minimise supports (45° chamfer, orientation).
- Keep tolerance realistic for as-built; machine only fit-critical faces.
- Skip HIP / CT if not functionally required.
- Batch similar small parts in one build.
- Compare with CNC for simple geometry or higher quantity.

## Questions the print shop will ask

- Which faces are critical (fit, seal, mating) and which are cosmetic?
- Is HIP / heat treatment / CT required by spec?
- What tolerance do the critical features really need?
- What's the target roughness / coating?
- Is a build orientation fixed (assembly / part number on face)?
- Is powder reuse allowed for this material?
- What lead time and quantity per year?
- Is a test coupon required with the build?

> AI生成
