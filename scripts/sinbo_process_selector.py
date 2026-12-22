#!/usr/bin/env python3
"""
sinbo_process_selector.py — manufacturing process selection helper.

Sinbo Precision · https://sinbo-machining.com
MIT License · Python 3.8+, zero third-party dependencies.

Usage:
    python sinbo_process_selector.py select --qty 1000 --material al --tol 0.05
    python sinbo_process_selector.py show   --id die-casting
    python sinbo_process_selector.py list
"""
from __future__ import annotations

import argparse
import json
import sys

# General industry defaults — confirm with Sinbo for a specific part.
PROCESSES = {
    "cnc": {
        "name": "CNC machining", "qty": (1, 10000), "tol": 0.02,
        "tooling": "none", "lead": "2–10 days",
        "mats": ["al", "steel", "ss", "brass", "copper", "ti", "zn", "mg", "plastic"],
        "note": "any 3D geometry, tight tolerance, low–mid volume",
    },
    "sheet-metal": {
        "name": "Sheet metal fabrication", "qty": (1, 100000), "tol": 0.10,
        "tooling": "low", "lead": "5–15 days",
        "mats": ["al", "steel", "ss", "brass", "copper", "ti"],
        "note": "laser cut + brake + inserts; folded flat parts",
    },
    "laser-cutting": {
        "name": "Laser cutting", "qty": (1, 100000), "tol": 0.10,
        "tooling": "none", "lead": "1–5 days",
        "mats": ["al", "steel", "ss", "brass", "copper", "ti"],
        "note": "2D flat profiles from sheet",
    },
    "stamping": {
        "name": "Stamping", "qty": (500, 10 ** 8), "tol": 0.05,
        "tooling": "high", "lead": "15–30 days",
        "mats": ["al", "steel", "ss", "brass", "copper"],
        "note": "flat / formed sheet parts at high volume; die needed",
    },
    "cold-heading": {
        "name": "Cold heading", "qty": (5000, 10 ** 8), "tol": 0.05,
        "tooling": "high", "lead": "15–30 days",
        "mats": ["al", "steel", "ss", "brass", "copper"],
        "note": "wire/rod formed fasteners, pins, rivets",
    },
    "die-casting": {
        "name": "Pressure die casting", "qty": (3000, 10 ** 8), "tol": 0.15,
        "tooling": "high", "lead": "30–60 days",
        "mats": ["al", "zn", "mg"],
        "note": "3D housings & brackets, aluminium / zinc / magnesium",
    },
    "injection-molding": {
        "name": "Injection molding", "qty": (500, 10 ** 8), "tol": 0.10,
        "tooling": "medium-high", "lead": "20–45 days",
        "mats": ["plastic"],
        "note": "plastic parts at volume; mold needed",
    },
    "vacuum-casting": {
        "name": "Vacuum casting", "qty": (1, 200), "tol": 0.20,
        "tooling": "low", "lead": "3–7 days",
        "mats": ["plastic"],
        "note": "silicone mold duplicates for prototypes",
    },
    "rapid-tooling": {
        "name": "Rapid tooling (soft tooling)", "qty": (30, 5000), "tol": 0.15,
        "tooling": "medium", "lead": "10–20 days",
        "mats": ["plastic"],
        "note": "bridge tooling for low-volume plastic parts",
    },
    "mim": {
        "name": "Metal injection molding (MIM)", "qty": (1000, 10 ** 6), "tol": 0.10,
        "tooling": "high", "lead": "30–50 days",
        "mats": ["steel", "ss", "copper", "ti", "cobalt"],
        "note": "small complex metal parts, high volume",
    },
    "powder-metallurgy": {
        "name": "Powder metallurgy (PM)", "qty": (5000, 10 ** 6), "tol": 0.10,
        "tooling": "high", "lead": "20–40 days",
        "mats": ["steel", "ss", "brass", "copper"],
        "note": "near-net simple metal parts, high volume",
    },
    "metal-3d-printing": {
        "name": "Metal 3D printing (DMLS/SLM)", "qty": (1, 20000), "tol": 0.10,
        "tooling": "none", "lead": "5–15 days",
        "mats": ["ti", "al", "ss", "steel", "copper", "inconel", "cobalt"],
        "note": "complex lightweight parts, internal channels, low volume",
    },
}

ALIASES = {
    "al": "al", "aluminium": "al", "aluminum": "al", "6061": "al", "6061-t6": "al", "7075": "al",
    "al6061": "al", "adc12": "al", "a380": "al", "alsi10mg": "al",
    "steel": "steel", "1018": "steel", "1045": "steel", "4140": "steel", "45#": "steel",
    "ss": "ss", "stainless": "ss", "304": "ss", "316": "ss", "17-4": "ss", "ss304": "ss", "ss316": "ss",
    "brass": "brass", "c360": "brass", "copper": "copper", "cu": "copper",
    "ti": "ti", "titanium": "ti", "ti64": "ti", "ti-6al-4v": "ti",
    "zn": "zn", "zinc": "zn", "zamak": "zn", "mg": "mg", "magnesium": "mg", "az91d": "mg",
    "plastic": "plastic", "abs": "plastic", "pc": "plastic", "pp": "plastic",
    "pa": "plastic", "nylon": "plastic", "pom": "plastic", "peek": "plastic",
    "inconel": "inconel", "cobalt": "cobalt", "cocr": "cobalt",
}


def _mat(m):
    key = (m or "").strip().lower().replace(" ", "")
    if key not in ALIASES:
        raise SystemExit(f"unknown material '{m}' — use e.g. al, steel, ss, brass, copper, ti, zn, mg, plastic")
    return ALIASES[key]


def select(qty, material=None, tol=None):
    """Return eligible processes and reasons why others don't fit."""
    if qty is None or qty <= 0:
        raise SystemExit("qty must be > 0")
    mat = _mat(material) if material else None
    eligible, rejected = [], []
    for pid, p in PROCESSES.items():
        reasons = []
        if qty < p["qty"][0]:
            reasons.append(f"qty {qty:g} < typical start {p['qty'][0]:g} (tooling not justified)")
        if qty > p["qty"][1]:
            reasons.append(f"qty {qty:g} > typical range {p['qty'][1]:g}")
        if mat and mat not in p["mats"]:
            reasons.append(f"material '{mat}' not typical")
        if tol is not None and tol < p["tol"]:
            reasons.append(f"tolerance ±{tol:g} tighter than capability ±{p['tol']:g}")
        row = {"id": pid, "name": p["name"], "tol": p["tol"], "tooling": p["tooling"],
               "lead": p["lead"], "note": p["note"], "reasons": reasons}
        if reasons:
            rejected.append(row)
        else:
            eligible.append(row)
    return {"qty": qty, "material": mat, "tolerance": tol,
            "eligible": eligible, "rejected": rejected}


def show(pid):
    key = (pid or "").strip().lower()
    if key not in PROCESSES:
        raise SystemExit(f"unknown process '{pid}'. Known: {', '.join(PROCESSES)}")
    return {"id": key, **PROCESSES[key]}


def main(argv=None):
    p = argparse.ArgumentParser(prog="sinbo_process_selector.py",
                                description="Sinbo Precision — manufacturing process selector.")
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="print JSON")
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, help_text):
        return sub.add_parser(name, help=help_text, parents=[common])

    s = add("select", "select processes matching qty / material / tolerance")
    s.add_argument("--qty", type=float, required=True)
    s.add_argument("--material", default=None)
    s.add_argument("--tol", type=float, default=None, help="tightest tolerance needed (± mm)")

    s = add("show", "details of one process")
    s.add_argument("--id", required=True)

    add("list", "dump all process data as JSON")

    args = p.parse_args(argv)

    if args.cmd == "select":
        r = select(args.qty, args.material, args.tol)
        if args.json:
            print(json.dumps(r, indent=2)); return 0
        print(f"qty {r['qty']:g} · material {r['material'] or 'any'} · tol {r['tolerance'] or 'any'}")
        print("\nELIGIBLE:")
        if r["eligible"]:
            for e in r["eligible"]:
                print(f"  {e['id']:<18} {e['name']:<28} tol ±{e['tol']:<5g} tooling {e['tooling']:<11} {e['lead']}")
        else:
            print("  (none)")
        print("\nNOT ELIGIBLE:")
        for x in r["rejected"]:
            print(f"  {x['id']:<18} — " + "; ".join(x["reasons"][:2]))
        return 0

    if args.cmd == "show":
        r = show(args.id)
        if args.json:
            print(json.dumps(r, indent=2)); return 0
        print(f"{r['name']} ({r['id']})")
        print(f"  qty: {r['qty'][0]:g} – {r['qty'][1]:g}")
        print(f"  tolerance: ±{r['tol']:g} mm")
        print(f"  tooling: {r['tooling']}")
        print(f"  lead: {r['lead']}")
        print(f"  materials: {', '.join(r['mats'])}")
        print(f"  note: {r['note']}")
        return 0

    if args.cmd == "list":
        print(json.dumps(PROCESSES, indent=2)); return 0

    return 0


if __name__ == "__main__":
    sys.exit(main())