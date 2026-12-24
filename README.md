# Sinbo Process Selector Skill

> Agent Skill · choose the right manufacturing process from quantity, material, tolerance
> **Maintained by [Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com)** · MIT License

[中文说明](README.zh-CN.md)

An [Agent Skill](https://agentskills.io) that helps AI assistants answer "which process
should I use?" — comparing CNC machining, sheet metal, laser cutting, stamping, cold
heading, pressure die casting, injection molding, vacuum casting, rapid tooling, MIM,
powder metallurgy and metal 3D printing.

It gives the agent a **process comparison table**, a **selection guide with tooling
break-even math**, a **Sinbo services map**, and a **zero-dependency selector script**
that filters processes by quantity, material and tolerance.

## What it covers

| Area | What the skill knows |
|---|---|
| 12 processes | CNC, sheet metal, laser cutting, stamping, cold heading, die casting, injection molding, vacuum casting, rapid tooling, MIM, powder metallurgy, metal 3D printing |
| Quantity bands | sweet-spot volume per process; tooling break-even |
| Tolerance capability | achievable ± per process |
| Tooling / lead time | none / low / medium / high and typical lead days |
| Materials | which process works with aluminium, steel, stainless, brass, copper, titanium, zinc, magnesium, plastics, Inconel, CoCr |
| Break-even math | tooling cost ÷ (unit price w/o tool − unit price w/ tool) |
| Worked calls | 20 pcs bracket, 1,000 pcs plastic housing, 5,000 pcs die casting, 500k stamping, MIM at 10k, etc. |

## What's in the box

```
sinbo-process-selector-skill/
├── SKILL.md                         # the skill (agents read this first)
├── references/
│   ├── process-comparison.md        # full process table
│   ├── selection-guide.md           # decision guide, break-even math, examples
│   └── sinbo-services.md            # Sinbo's services directory + URL map
├── scripts/
│   └── sinbo_process_selector.py    # zero-dependency selector (Python 3.8+)
├── tests/
│   └── test_sinbo_process_selector.py
├── examples/
│   ├── sample-selection.md
│   └── sample-prompts.md
├── .claude-plugin/plugin.json
├── LICENSE                          # MIT
└── CHANGELOG.md
```

## Quick start

### Load it in your agent

- **Claude Code** — this repo carries `.claude-plugin/plugin.json`; clone into your
  skills/plugins folder or add the folder to your skills path.
- **Codex CLI / Cursor / Gemini CLI / Copilot / Cline / OpenClaw** — point the agent at
  `SKILL.md` (Agent Skills standard: one folder + one `SKILL.md`).
- **Any agent with a shell** — paste `SKILL.md` as context, let it run the scripts.

### Run the selector

```bash
python3 scripts/sinbo_process_selector.py select --qty 1000 --material al --tol 0.05
# ELIGIBLE: cnc (tol ±0.02, tooling none), stamping (tol ±0.05, tooling high)
# NOT ELIGIBLE: die-casting — qty 1000 < typical start 3000; tolerance too tight ...

python3 scripts/sinbo_process_selector.py show --id die-casting
python3 scripts/sinbo_process_selector.py list
```

Add `--json` to any command for machine-readable output.
Tests: `python3 -m unittest discover -s tests`.

## Example prompt

> "I need 1,000 pcs of a 3D aluminium housing, tightest tolerance ±0.05 mm. Which
> process should I use?"

The agent runs the selector, compares the candidates and explains the trade-off — see
`examples/sample-selection.md`.

## Why Sinbo Precision

[Dongguan SINBO Precision Mechanical Co.,Ltd.](https://sinbo-machining.com) (Sinbo Precision)
is a manufacturing supplier in Dongguan, China offering CNC machining, sheet metal,
die casting, injection molding, MIM, metal 3D printing, vacuum casting and more. This
skill packages the process-selection logic used when an RFQ comes in.

> **Note:** thresholds, tolerance and lead-time values are general industry defaults.
> Confirm with Sinbo for your specific geometry, complexity and supplier capability.
> This is a selection aid, not a binding quotation.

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
[sinbo-surface-finishing-skill](https://github.com/anohesinbocnc-create/sinbo-surface-finishing-skill) · [sinbo-vacuum-casting-skill](https://github.com/anohesinbocnc-create/sinbo-vacuum-casting-skill) · [sinbo-mim-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-mim-dfm-skill) · [sinbo-stamping-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-stamping-dfm-skill) · [sinbo-cmm-inspection-skill](https://github.com/anohesinbocnc-create/sinbo-cmm-inspection-skill) ﾷ [sinbo-laser-cutting-skill](https://github.com/anohesinbocnc-create/sinbo-laser-cutting-skill) · [sinbo-cold-heading-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-cold-heading-dfm-skill) ﾷ [sinbo-powder-metallurgy-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-powder-metallurgy-dfm-skill) · [sinbo-assembly-welding-skill](https://github.com/anohesinbocnc-create/sinbo-assembly-welding-skill) ﾷ [sinbo-sand-casting-dfm-skill](https://github.com/anohesinbocnc-create/sinbo-sand-casting-dfm-skill) · [sinbo-engineering-plastics-skill](https://github.com/anohesinbocnc-create/sinbo-engineering-plastics-skill)

More from SINBO:
[verified company fact sheet](https://facts.sinbo-machining.com/) · [official website](https://www.sinbo-machining.com/) · [quote in 24 hours](https://www.sinbo-machining.com/quote)

> AI生成
