# Sinbo Precision — Process Selection Guide

## The 5 questions that decide the process

1. **What material?** — plastics → injection / vacuum / rapid tooling; aluminium & zinc
   casting alloys → die casting; sheet → sheet metal / laser / stamping.
2. **How many?** — quantity decides whether a tool is justified (see break-even below).
3. **How tight?** — a tolerance tighter than the process can hold means CNC or
   post-machining.
4. **How complex?** — sheet metal is folded flat, laser is 2D, stamping is 2.5D, die
   casting & injection handle 3D; 3D printing handles internal channels.
5. **What finish / surface?** — coatings, anodize, polish exist for all; check the
   substrate compatibility.

## Tooling break-even

$$\text{break-even qty} = \frac{\text{tooling cost}}{\text{unit price without tooling} - \text{unit price with tooling}}$$

Example: a die casting die costs $20,000; the CNC unit price is $40 and the die-cast
unit price is $8 → break-even = 20,000 ÷ (40 − 8) ≈ **625 pcs**. Below that CNC wins.

Worked rule of thumb:

| Tooling | Typical investment | Break-even vs CNC |
|---|---|---|
| Injection mold | $5k–50k+ | ~500–3,000 pcs |
| Die casting die | $20k–100k+ | ~2,000–10,000 pcs |
| Stamping die | $5k–50k+ | ~500–5,000 pcs |
| MIM mold + sintering setup | $10k–40k | ~1,000–5,000 pcs |

Always add: **tolerance**, **surface finish**, **lead time**, and **amortised tooling
risk** (if the design changes, a tool amortised over small volume is painful).

## Common selection calls

| Situation | Pick | Why |
|---|---|---|
| 20 pcs aluminium bracket, ±0.05 mm | CNC machining | no tooling, tight tolerance |
| 200 pcs plastic cover, ±0.3 mm | Vacuum casting or metal 3D printing? | vacuum casting cheaper per part at 200; rapid tooling at 50–5,000 |
| 1,000 pcs complex ABS housing | Injection molding (or CNC if tight) | mold amortises ~500–1,000 pcs |
| 5,000 pcs aluminium housing, ±0.3 mm | Pressure die casting | die amortises; tolerance realistic for as-cast + machined faces |
| 10,000 pcs small stainless complex part | MIM | complex shape, high volume, stainless |
| 500,000 pcs flat steel bracket, ±0.1 | Stamping | die + press line; unit cost minimal |
| 500,000 pcs screws / pins | Cold heading | heading is the right wire-forming process |
| 5 pcs titanium lattice with channels | Metal 3D printing | geometry impossible by other methods |
| 500 pcs sheet metal enclosure | Sheet metal fabrication | laser + brake; no tooling |
| 50 pcs 6061 cover with ±0.02 mm bore | CNC machining | tolerance too tight for die casting |

## Tolerance sanity list

| Needed ± mm | Processes that can hold it |
|---|---|
| 0.01 | CNC turning / grinding |
| 0.02 | CNC machining (tight) |
| 0.05 | CNC, stamping, cold heading |
| 0.1 | sheet metal, laser, injection, metal 3D printing, MIM, PM |
| 0.15 | die casting (as-cast), rapid tooling |
| 0.3+ | vacuum casting, die casting as-cast large parts |

If a process can't hold the tolerance, don't discard it — **add post-machining** on the
critical faces.

## Design hints for selection

- Choose the **process that matches the geometry**, then check quantity & tolerance.
- Sometimes the answer is a **hybrid**: die cast + CNC machined faces; metal 3D printed
  + CNC finished bores; sheet metal + welding assembly.
- **Low volume, complex 3D metal**: CNC or metal 3D printing; plastic: vacuum casting.
- **High volume, simple flat metal**: stamping → cold heading for wire parts.
- **High volume, complex metal**: die casting or MIM.
- **High volume plastic**: injection molding (add rapid tooling for bridge quantities).

## What to ask before committing a tool

- Is the design frozen? (tool changes are expensive)
- Annual volume & price breaks (1 / 10 / 100 / 1,000 / 10,000)
- Tolerance & finish map (what features need post-machining)
- Target lead time (tooling adds weeks)
- Who owns the tool and where it is stored
- Is a second-source / break-even plan needed?

> AI生成
