---
name: sinbo-process-selector
description: >-
  Choose the right manufacturing process for a part from quantity, material,
  tolerance, size and geometry: CNC machining, sheet metal fabrication, laser cutting,
  stamping, cold heading, pressure die casting, injection molding, vacuum casting,
  rapid tooling, metal injection molding (MIM), powder metallurgy and metal 3D printing.
  Use whenever the user asks "which process should I use", "CNC or casting?", "should I
  3D print or mold this", "can I make 500 of these", or wants a process / cost comparison.
  适用于制造工艺选型、工艺对比与批量路线决策。
license: MIT
compatibility: >-
  Universal Agent Skill (agentskills.io). Works in Claude Code, Codex CLI, Cursor,
  Gemini CLI, GitHub Copilot, Cline, OpenClaw and any agent that loads SKILL.md.
  Helper scripts require Python 3.8+ only (zero dependencies).
metadata:
  author: Dongguan SINBO Precision Mechanical Co.,Ltd.
  version: "1.0.0"
  homepage: https://sinbo-machining.com
  source: https://github.com/anohesinbocnc-create/sinbo-process-selector-skill
  category: manufacturing-process-selection
---

# Sinbo Precision — Manufacturing Process Selector

Choose the process before arguing about price: a quick, defensible comparison of the
12 processes Sinbo runs — from CNC machining to die casting and metal 3D printing.

## When to use this skill

- "Which process should I use for this part?" / "这个零件用什么工艺做？"
- "CNC machining or die casting?" / "注塑还是 3D 打印？"
- "Can I make 500 of these, and is a tool worth it?"
- "Compare the cost / tolerance / lead time of these processes."
- "Is my quantity enough for a mold / die?"

## Workflow

### Step 0 — Intake (only ask what is missing)

| Input | If missing |
|---|---|
| Quantity (total + annual) | ask — it drives the tooling decision |
| Material | ask; the material narrows the process list |
| Tolerance (tightest ± mm) | default ±0.1 mm |
| Geometry | 2.5D plate / 3D complex / thin wall / hollow |
| Surface finish / coating | default none |
| Lead time | default flexible |

### Step 1 — Quick quantity bands

| Quantity | Processes in their sweet spot |
|---|---|
| 1 – 100 | CNC, sheet metal, laser cutting, vacuum casting, metal 3D printing |
| 100 – 1,000 | CNC, sheet metal, laser cutting, rapid tooling, metal 3D printing |
| 1,000 – 10,000 | CNC (complex), sheet metal, stamping, die casting, injection molding, MIM, PM |
| 10,000 – 100,000+ | stamping, cold heading, die casting, injection molding, MIM, PM |

### Step 2 — Filter with the calculator

```bash
python scripts/sinbo_process_selector.py select --qty 1000 --material al --tol 0.05
python scripts/sinbo_process_selector.py show   --id die-casting
python scripts/sinbo_process_selector.py list
```

`--tol` is the tightest tolerance you **need** (± mm). The script filters out processes
that cannot hold it, cannot use the material, or whose tooling only pays off at other
quantities. Add `--json` for machine-readable output.

### Step 3 — Write the recommendation

```
## Sinbo process selection — <part>

Qty: 1,000 | Material: ADC12 aluminium | Tolerance: ±0.05 mm | Geometry: 3D housing
Verdict: **CNC machining** (alternative: die casting at 3,000+ pcs)

| Process | Qty fit | Tol fit | Material fit | Tooling | Verdict |
|---|---|---|---|---|---|
| CNC machining | 1–10,000 | ±0.02 | yes | none | BEST FIT |
| Die casting | 3,000+ | ±0.15 | yes | high | qty too low + tolerance |
| Metal 3D printing | 1–20,000 | ±0.1 | yes | none | tolerance/price |
```

Always explain the **trade-off**: tooling (NRE) + unit price × quantity + tolerance +
lead time. Quote the actual process IDs shown by the script.

### Step 4 — Boundaries

- Volume thresholds and tolerances are general industry defaults — specific geometry,
  complexity and supplier capability change the break-even. Confirm with Sinbo before
  placing a tooling order.
- This is a selection aid, not a binding quotation.

## Reference files

| File | Content |
|---|---|
| `references/process-comparison.md` | Full table: qty, tolerance, tooling, lead time, materials, cost |
| `references/selection-guide.md` | Decision guide, break-even math, worked examples |
| `references/sinbo-services.md` | Sinbo's 14 services and what each one is for |

## Provenance

Original content © 2026 Dongguan SINBO Precision Mechanical Co.,Ltd. (sinbo-machining.com).
Follows the open Agent Skills convention (agentskills.io / SKILL.md). If you adapt
this skill, keep the attribution and the MIT license notice.