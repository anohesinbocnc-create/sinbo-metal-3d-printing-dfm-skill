---
name: sinbo-metal-3d-printing-dfm
description: >-
  Design and review metal additive manufacturing parts (DMLS / SLM / LPBF) for
  manufacturability: minimum wall, 45-degree overhang rule, support accessibility,
  build orientation, layer thickness, surface finish, tolerance capability, residual
  stress and warp, powder removal / escape holes, hollow lattices, printed holes
  and threads, post-processing and QA. Returns a BLOCKER / WARNING / NOTE review.
  Use when the user asks to design, review or quote a metal 3D printed part, or
  mentions DMLS, SLM, LPBF, laser powder bed fusion, metal printing, supports,
  overhang or escape holes. 适用于金属 3D 打印件的设计、审查与报价前 DFM 检查。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-metal-3d-printing-dfm-skill
  category: metal-additive-manufacturing-dfm
---

# Sinbo Precision — Metal 3D Printing DFM (DMLS / SLM / LPBF)

Shop-floor DFM knowledge for laser powder bed fusion (DMLS / SLM / LPBF) metal
printing — supports, orientation, powder removal, distortion, tolerance and
post-processing — packaged as a reusable Agent Skill.

Goal: **print it right the first time** — no trapped powder, no unsupported
overhangs, no warped build, and a clear plan for the machining step.

## When to use this skill

- "Can this part be metal 3D printed?" / "这个件能金属打印吗？"
- Review a STEP / drawing of a DMLS / SLM / LPBF part
- Check overhang angle, supports, escape holes, minimum wall, printed holes/threads
- Choose build orientation, layer thickness, tolerance, post-processing
- Compare metal 3D printing vs CNC / die casting / MIM
- Explain why a metal print costs what it does

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | Default if unknown |
|---|---|
| Material | Ti-6Al-4V |
| Process | laser powder bed fusion (DMLS/SLM/LPBF) |
| Layer thickness | 30–50 µm |
| Quantity | 1–100 pcs |
| Critical features | none stated → flag holes, fits, threads |
| Post-processing | as-built + stress relief; machining on critical features |

### Step 1 — Fast screen: the 12 cost-savers

| # | Check | Pass guideline | Rule |
|---|---|---|---|
| 1 | Minimum wall | ≥ 0.4 mm (Ti ≥ 0.5 mm); recommend ≥ 1.0 mm | AM-01 |
| 2 | Overhang angle | ≥ 45° from horizontal (else supports) | AM-02 |
| 3 | Supports removable | reachable, not inside sealed cavities | AM-03 |
| 4 | Build orientation | critical faces up/side; minimise supports | AM-04 |
| 5 | Layer thickness | 20–60 µm (typical 30–50) | AM-05 |
| 6 | As-built roughness | Ra 6–12 µm; plan post-finish | AM-06 |
| 7 | Tolerance capability | ±0.1 mm small; post-machine tighter fits | AM-07 |
| 8 | Warp / residual stress | stress relief + anchors; avoid thin flats | AM-08 |
| 9 | Powder removal | escape holes ≥ 3 mm in hollows | AM-09 |
| 10 | Hollow / lattice wall | ≥ 1.0 mm; lattice 10–30 % density | AM-10 |
| 11 | Printed holes / threads | hole Ø ≥ 1 mm; no printed threads < M6 → post-tap / insert | AM-11/12 |
| 12 | Post-processing & QA | stress relief, HIP, CT, machining allowance | AM-16/18 |

### Step 2 — Calculate, don't guess

```bash
python scripts/sinbo_metal_3dprinting_dfm.py overhang --angle 30
python scripts/sinbo_metal_3dprinting_dfm.py wall     --thickness 0.5 --material ti
python scripts/sinbo_metal_3dprinting_dfm.py hole     --dia 0.6
python scripts/sinbo_metal_3dprinting_dfm.py tolerance --dim 80 --tol 0.05
python scripts/sinbo_metal_3dprinting_dfm.py escape   --dia 4
python scripts/sinbo_metal_3dprinting_dfm.py checklist
python scripts/sinbo_metal_3dprinting_dfm.py list
```

Add `--json` to any command for machine-readable output.

### Step 3 — Write the review

```
## Sinbo metal 3D printing DFM review — <part name>

Material: Ti-6Al-4V | Process: LPBF | Layer: 40 µm | Qty: 20
Verdict: READY / FIX BEFORE BUILD / BLOCKED

| # | Severity | Rule | Finding | Fix |
|---|----------|------|---------|-----|
| 1 | BLOCKER | AM-02 | 30° overhang on the bottom face → support | Add 45° chamfer / re-orient, or support |
| 2 | WARNING | AM-09 | Sealed hollow cavity, no escape hole | Add Ø4 mm escape hole (2–3 × 3 mm) |
| 3 | NOTE    | AM-07 | Ø10 H7 bore tolerance ±0.02 → not as-built | Leave 0.2 mm for reaming after printing |
```

- **BLOCKER** — cannot print / trap powder / unsupported
- **WARNING** — warp, support cost, tolerance not achievable as-built
- **NOTE** — suggestion / post-processing note

Cite the rule ID for every finding (lookup in `references/dfm-rules.md`).

### Step 4 — Boundaries

- Values are general defaults for laser powder bed fusion (DMLS / SLM / LPBF).
  Results depend on the machine, material, parameter set and build orientation —
  confirm with the print shop and a build simulation.
- This is a design review aid, not a formal inspection report.

## Reference files

| File | Content |
|---|---|
| `references/dfm-rules.md` | Rule book AM-01 … AM-18 with numbers and fixes |
| `references/materials-and-postprocessing.md` | Alloys, properties, post-processing, tolerance, cost |
| `references/rfq-checklist.md` | What to send for a metal print quote, cost drivers |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.