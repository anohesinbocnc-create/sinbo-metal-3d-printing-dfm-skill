# Sinbo Metal 3D Printing DFM Skill

> Agent Skill · metal additive manufacturing (DMLS / SLM / LPBF) design-for-manufacturability review
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) for reviewing laser powder bed fusion
(DMLS / SLM / LPBF) metal printed parts before the build: wall thickness, 45° overhang
rule, supports, build orientation, escape holes, powder removal, warp, tolerances,
threads and post-processing.

It gives the agent a **12-point quick screen**, an **18-rule DFM rule book** (AM-01 …
AM-18), **alloy / post-processing tables**, and a **zero-dependency calculator** for
overhang, minimum wall, hole diameter, as-built tolerance and escape-hole checks.

## What it covers

| Area | What the skill knows |
|---|---|
| Geometry | min wall (0.4–0.5 mm, recommend 1 mm) · 45° overhang rule · support accessibility · build orientation |
| Powder | escape holes ≥ 3 mm · hollow/lattice walls ≥ 1 mm · internal channel evacuation |
| Tolerances | as-built ±0.1 / 0.2 / 0.3 mm by size · machining allowance for fits |
| Holes & threads | hole Ø ≥ 1 mm · no printed threads < M6 → post-tap/insert |
| Distortion | residual stress, stress relief, anchors, HIP |
| Materials | Ti-6Al-4V, AlSi10Mg, SS 316L/17-4PH, Inconel 625/718, CoCr, Cu, tool steel |
| Post-processing | stress relief → cut → support removal → HIP → heat treat → finish → CNC → inspection |
| QA | CT scan, density, coupons |

## What's in the box

```
sinbo-metal-3d-printing-dfm-skill/
├── SKILL.md                              # the skill (agents read this first)
├── references/
│   ├── dfm-rules.md                      # AM-01 … AM-18 rule book
│   ├── materials-and-postprocessing.md   # alloys, properties, post-processing, tolerance
│   └── rfq-checklist.md                  # what to send for a metal print quote
├── scripts/
│   └── sinbo_metal_3dprinting_dfm.py     # zero-dependency calculators (Python 3.8+)
├── tests/
│   └── test_sinbo_metal_3dprinting_dfm.py
├── examples/
│   ├── sample-review.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                               # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the calculator

```bash
python3 scripts/sinbo_metal_3dprinting_dfm.py overhang --angle 30
# overhang 30° from horizontal → NEEDS SUPPORT (target ≥ 45°)

python3 scripts/sinbo_metal_3dprinting_dfm.py wall --thickness 0.5 --material ti
# ti · wall 0.5 mm → THIN (min 0.5, recommended 1)

python3 scripts/sinbo_metal_3dprinting_dfm.py hole --dia 0.6
# Ø0.6 → CAUTION — likely undersize; print oversize & ream

python3 scripts/sinbo_metal_3dprinting_dfm.py tolerance --dim 80 --tol 0.05
# 80 mm ±0.05 → POST-MACHINING (as-built capable ±0.2)

python3 scripts/sinbo_metal_3dprinting_dfm.py escape --dia 4
# escape hole Ø4 → OK
```

Commands: `overhang` · `wall` · `hole` · `tolerance` · `escape` · `checklist` · `list`.
Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "Review this Ti-6Al-4V bracket for LPBF: 30° overhang on the bottom face, sealed
> hollow cavity with no escape hole, Ø10 H7 bore (±0.02), Ø0.6 mm cooling holes, wall
> 0.5 mm, 20 pcs."

The agent runs the calculator and answers in the `BLOCKER / WARNING / NOTE` format
citing AM rule IDs — see `examples/sample-review.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, metal 3D printing,
die casting, injection molding, sheet metal and finishing. This skill packages the
everyday LPBF DFM checks used when reviewing a part before a build.

> **Note:** numbers are general defaults for laser powder bed fusion; results depend on
> the machine, alloy, parameter set and orientation. Confirm with the print shop and a
> build simulation. This is a design review aid, not a formal inspection report.

## Attribution & license

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd., licensed under **MIT**.
Follows the open [Agent Skills](https://agentskills.io) convention.
If you fork or adapt it, keep the copyright notice and the MIT license.

Sibling skills:
[sinbo-cnc-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-dfm-skill) ·
[sinbo-sheet-metal-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sheet-metal-dfm-skill) ·
[sinbo-injection-molding-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-injection-molding-dfm-skill) ·
[sinbo-gdt-tolerance-skill](https://github.com/anohesinbocnc-create/sinbo-gdt-tolerance-skill) ·
[sinbo-cnc-quoting-skill](https://github.com/anohesinbocnc-create/sinbo-cnc-quoting-skill) ·
[sinbo-die-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-die-casting-dfm-skill) ·
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) ·
[sinbo-process-selector-skill](https://github.com/anohesinbocnc-create/sinbo-process-selector-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
