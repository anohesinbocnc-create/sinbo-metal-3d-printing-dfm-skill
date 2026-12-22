#!/usr/bin/env python3
"""
sinbo_metal_3dprinting_dfm.py — quick metal additive manufacturing (LPBF) DFM calculators.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage examples:
    python sinbo_metal_3dprinting_dfm.py overhang  --angle 30
    python sinbo_metal_3dprinting_dfm.py wall      --thickness 0.5 --material ti
    python sinbo_metal_3dprinting_dfm.py hole      --dia 0.6
    python sinbo_metal_3dprinting_dfm.py tolerance --dim 80 --tol 0.05
    python sinbo_metal_3dprinting_dfm.py escape    --dia 4
    python sinbo_metal_3dprinting_dfm.py checklist
    python sinbo_metal_3dprinting_dfm.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# Minimum wall by material (mm); recommended is 1.0 mm for all
MIN_WALL = {"ti": 0.5, "al": 0.4, "ss": 0.4, "steel": 0.4,
            "inconel": 0.4, "cobalt": 0.4, "copper": 0.5}
REC_WALL = 1.0

MAT_ALIASES = {
    "ti": "ti", "titanium": "ti", "ti64": "ti", "ti-6al-4v": "ti", "tial6v4": "ti",
    "al": "al", "alsi10mg": "al", "aluminium": "al", "aluminum": "al",
    "ss": "ss", "stainless": "ss", "316l": "ss", "17-4ph": "ss", "17-4": "ss",
    "steel": "steel", "tool-steel": "steel", "18ni300": "steel",
    "inconel": "inconel", "in718": "inconel", "in625": "inconel",
    "cobalt": "cobalt", "cocr": "cobalt", "cocrmo": "cobalt",
    "copper": "copper", "cu": "copper", "cucrzr": "copper",
}

# dimension upper bound -> as-built tolerance ± mm
TOL_TABLE = [(50, 0.1), (200, 0.2), (float("inf"), 0.3)]

CHECKLIST = [
    ("AM-01", "Minimum wall", "≥ 0.4 mm (Ti 0.5 mm), recommend 1.0 mm"),
    ("AM-02", "Overhang angle", "≥ 45° from horizontal, else support"),
    ("AM-03", "Supports removable", "reachable, not inside sealed cavities"),
    ("AM-04", "Build orientation", "critical faces up; minimise supports"),
    ("AM-05", "Layer thickness", "20–60 µm (typical 30–50)"),
    ("AM-06", "As-built roughness", "Ra 6–12 µm; plan post-finish"),
    ("AM-07", "Tolerance capability", "±0.1 mm small; machine tight fits"),
    ("AM-08", "Residual stress / warp", "stress relief; anchor; avoid thin flats"),
    ("AM-09", "Escape holes", "≥ 3 mm in hollow cavities"),
    ("AM-10", "Hollow / lattice wall", "≥ 1.0 mm; lattice 10–30 % density"),
    ("AM-11", "Printed holes", "Ø ≥ 1 mm; ream small / tight holes"),
    ("AM-12", "Threads", "no printed threads < M6 → post-tap / insert"),
]


def _r(x, nd=2):
    return round(float(x), nd)


def _mat(m):
    key = (m or "ti").strip().lower().replace(" ", "")
    if key not in MAT_ALIASES:
        raise SystemExit(f"unknown material '{m}' (ti, al, ss, steel, inconel, cobalt, copper)")
    return MAT_ALIASES[key]


def overhang(angle):
    """angle in degrees measured from the horizontal build plate."""
    if angle < 0 or angle > 90:
        raise SystemExit("angle must be 0–90° (from horizontal)")
    if angle >= 45:
        return {"angle_deg": _r(angle, 1), "verdict": "self-supporting",
                "recommended_deg": 45, "warnings": []}
    return {"angle_deg": _r(angle, 1), "verdict": "needs support",
            "recommended_deg": 45,
            "warnings": [f"overhang {angle:g}° < 45° from horizontal — add a 45° chamfer, "
                         f"re-orient, or accept supports + removal marks"]}


def wall(thickness, material="ti"):
    mat = _mat(material)
    if thickness <= 0:
        raise SystemExit("thickness must be > 0")
    min_w = MIN_WALL[mat]
    warnings = []
    if thickness < min_w:
        verdict = "too thin"
        warnings.append(f"wall {thickness:g} mm < min {min_w:g} mm for {mat}")
    elif thickness < REC_WALL:
        verdict = "thin"
        warnings.append(f"wall {thickness:g} mm < recommended {REC_WALL:g} mm — distortion risk")
    else:
        verdict = "ok"
    return {"material": mat, "thickness_mm": _r(thickness), "min_wall_mm": min_w,
            "recommended_wall_mm": REC_WALL, "verdict": verdict, "warnings": warnings}


def hole(dia):
    if dia <= 0:
        raise SystemExit("dia must be > 0")
    if dia < 0.5:
        verdict = "too small"
        warnings = [f"Ø{dia:g} < 0.5 mm — may clog / not form"]
    elif dia < 1.0:
        verdict = "caution"
        warnings = [f"Ø{dia:g} mm < 1 mm — likely undersize; print oversize & ream"]
    else:
        verdict, warnings = "ok", []
    return {"hole_dia_mm": _r(dia), "verdict": verdict, "warnings": warnings}


def tolerance(dim, tol):
    if dim <= 0 or tol <= 0:
        raise SystemExit("dim and tol must be > 0")
    cap = next(c for hi, c in TOL_TABLE if dim <= hi)
    ok = tol >= cap
    return {"dim_mm": _r(dim, 2), "tol_mm": _r(tol, 3), "as_built_tol_mm": cap,
            "verdict": "as-built ok" if ok else "post-machining",
            "warnings": [] if ok else [f"±{tol:g} mm tighter than as-built ±{cap:g} mm at {dim:g} mm — "
                                       f"leave 0.2–0.5 mm machining allowance"]}


def escape(dia):
    if dia <= 0:
        raise SystemExit("dia must be > 0")
    if dia < 2.0:
        return {"escape_dia_mm": _r(dia), "verdict": "too small",
                "warnings": [f"Ø{dia:g} mm < 2 mm — powder may not drain"]}
    if dia < 3.0:
        return {"escape_dia_mm": _r(dia), "verdict": "caution",
                "warnings": ["escape hole < 3 mm — use 2–3 × Ø3–5 mm"]}
    return {"escape_dia_mm": _r(dia), "verdict": "ok", "warnings": []}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_metal_3dprinting_dfm.py",
                                description="Sinbo Precision — metal 3D printing (LPBF) DFM calculators.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("overhang", "45-degree overhang check")
    s.add_argument("--angle", type=float, required=True, help="angle from horizontal, deg")

    s = add("wall", "minimum wall thickness")
    s.add_argument("--thickness", type=float, required=True)
    s.add_argument("--material", default="ti")

    s = add("hole", "printed hole diameter check")
    s.add_argument("--dia", type=float, required=True)

    s = add("tolerance", "as-built tolerance capability")
    s.add_argument("--dim", type=float, required=True)
    s.add_argument("--tol", type=float, required=True)

    s = add("escape", "powder escape hole check")
    s.add_argument("--dia", type=float, required=True)

    add("checklist", "print the 12-point quick screen")
    add("list", "dump all tables as JSON")

    args = p.parse_args(argv)

    if args.cmd == "overhang":
        r = overhang(args.angle)
        txt = f"overhang {r['angle_deg']:g}° from horizontal → {r['verdict'].upper()} (target ≥ {r['recommended_deg']}°)"
        if r["warnings"]:
            txt += "\nWARNING: " + r["warnings"][0]
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "wall":
        r = wall(args.thickness, args.material)
        txt = f"{r['material']} · wall {r['thickness_mm']:g} mm → {r['verdict'].upper()} (min {r['min_wall_mm']:g}, recommended {r['recommended_wall_mm']:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "hole":
        r = hole(args.dia)
        txt = f"Ø{r['hole_dia_mm']:g} → {r['verdict'].upper()}"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "tolerance":
        r = tolerance(args.dim, args.tol)
        txt = f"{r['dim_mm']:g} mm ±{r['tol_mm']:g} → {r['verdict'].upper()} (as-built capable ±{r['as_built_tol_mm']:g})"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "escape":
        r = escape(args.dia)
        txt = f"escape hole Ø{r['escape_dia_mm']:g} → {r['verdict'].upper()}"
        for w in r["warnings"]:
            txt += "\nWARNING: " + w
        if args.json:
            print(json.dumps(r, indent=2))
        else:
            print(txt)
        return 0

    if args.cmd == "checklist":
        rows = [f"{i + 1:>2}. {rid:<6} {name:<24} {rule}"
                for i, (rid, name, rule) in enumerate(CHECKLIST)]
        if args.json:
            print(json.dumps([{"id": a, "check": b, "guideline": c} for a, b, c in CHECKLIST], indent=2))
        else:
            print("Sinbo metal 3D printing quick screen\n" + "\n".join(rows))
        return 0

    if args.cmd == "list":
        print(json.dumps({"min_wall": MIN_WALL, "recommended_wall": REC_WALL,
                          "tol_table": TOL_TABLE[:-1]}, indent=2))
        return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())