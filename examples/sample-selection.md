# Example — Sinbo process selection

**Input prompt:** "I need 1,000 pcs of a 3D aluminium housing, tightest tolerance
±0.05 mm. Which process should I use?"

**Calculator run**

```text
$ python3 scripts/sinbo_process_selector.py select --qty 1000 --material al --tol 0.05

ELIGIBLE:
  cnc                CNC machining                tol ±0.02  tooling none        2–10 days
  stamping           Stamping                     tol ±0.05  tooling high        15–30 days

NOT ELIGIBLE:
  sheet-metal        — tolerance ±0.05 tighter than capability ±0.1
  laser-cutting      — tolerance ±0.05 tighter than capability ±0.1
  cold-heading       — qty 1000 < typical start 5000 (tooling not justified)
  die-casting        — qty 1000 < typical start 3000 …; tolerance ±0.05 tighter than ±0.15
  injection-molding  — material 'al' not typical
  vacuum-casting     — qty 1000 > typical range 200; material not typical
  rapid-tooling      — material not typical
  mim                — material not typical
  powder-metallurgy  — qty 1000 < typical start 5000; material not typical
  metal-3d-printing  — tolerance ±0.05 tighter than capability ±0.1
```

**Output**

## Sinbo process selection — aluminium housing

Qty: 1,000 | Material: aluminium | Tolerance: ±0.05 mm | Geometry: 3D housing
**Recommendation: CNC machining** (stamping possible if the part is a formed sheet and the tolerance can relax)

| Process | Qty | Tolerance | Tooling | Verdict |
|---|---|---|---|---|
| **CNC machining** | 1–10,000 | ±0.02 | none | **BEST FIT** |
| Stamping | ≥ 500 | ±0.05 | high | possible only for sheet-like geometry |
| Die casting | ≥ 3,000 | ±0.15 | high | qty too low + tolerance too tight |
| Metal 3D printing | 1–20,000 | ±0.1 | none | tolerance not achievable as-built |
| Sheet metal | 1–100,000 | ±0.1 | low | tolerance too tight (as-cut) |

**Decision notes:**
- At 1,000 pcs CNC has no tooling risk and holds ±0.05 easily.
- If the volume grows to 3,000+ and the tolerance can relax to ±0.15 (or critical
  faces get post-machined), die casting becomes the cheaper path at volume.
- Metal 3D printing would fit the geometry but not the tolerance without post-machining.

> General industry defaults — confirm with Sinbo for the specific part and volume.

> AI生成
