# Sinbo Precision — Manufacturing Process Comparison

General industry defaults for process selection. Confirm with Sinbo for a specific part.

| Process | Typical quantity | Achievable tolerance (± mm) | Tooling / NRE | Typical lead time | Materials | Best for |
|---|---|---|---|---|---|---|
| **CNC machining** | 1 – 10,000+ | 0.02 (milling 0.05 normal, 0.02 tight) | none | 2–10 days | Al, steel, SS, brass, copper, Ti, plastics | any 3D geometry, tight tolerance, low–mid volume |
| **Sheet metal fabrication** | 1 – 100,000 | 0.1 cut / 0.3 bend | low (laser program, brake setup) | 5–15 days | steel, SS, Al, brass, copper, Ti (sheet) | covers, brackets, enclosures, panels |
| **Laser cutting** | 1 – 100,000 | 0.1 | none | 1–5 days | steel, SS, Al, Ti (sheet) | 2D profiles, flat blanks, plates |
| **Stamping** | 500 – millions | 0.05 – 0.1 | stamping die (high) | 15–30 days | steel, SS, Al, brass, copper | repeated flat parts, high volume |
| **Cold heading** | 5,000 – millions | 0.05 | heading dies (high) | 15–30 days | steel, SS, Al, brass, copper | screws, rivets, pins, bolts |
| **Pressure die casting** | 3,000 – millions | 0.15 – 0.6 | die (high) | 30–60 days | Al (ADC12/A380), Zn (Zamak), Mg (AZ91D) | housings, brackets, high volume |
| **Injection molding** | 500 – millions | 0.1 – 0.3 | mold (medium–high) | 20–45 days | ABS, PC, PP, PA, POM, PEEK, … | plastic enclosures, consumer parts |
| **Vacuum casting** | 1 – 200 | 0.2 – 0.5 | master + silicone (low) | 3–7 days | PU-like resins | prototypes, bridge orders |
| **Rapid tooling** | 30 – 5,000 | 0.15 – 0.3 | soft / rapid tool (medium) | 10–20 days | plastics | bridge tooling, low-volume plastic |
| **Metal injection molding (MIM)** | 1,000 – 1,000,000 | 0.1 – 0.5 | mold + debind/sinter (high) | 30–50 days | stainless, low-alloy steel, copper, tungsten, titanium | small complex metal parts at volume |
| **Powder metallurgy (PM)** | 5,000 – millions | 0.1 – 0.5 | press die (high) | 20–40 days | steel, Cu, brass, SS | near-net simple metal parts at volume |
| **Metal 3D printing** | 1 – 20,000 | 0.1 – 0.2 | none | 5–15 days | Ti, Al, SS, Inconel, CoCr, tool steel | complex lightweight parts, low volume, internal channels |

## Relative cost shape

| Process | NRE (tooling) | Unit cost at low qty | Unit cost at high qty |
|---|---|---|---|
| CNC machining | none | medium | low–medium |
| Sheet metal / laser | low | low–medium | low |
| Stamping / cold heading | high | high (amortised die) | very low |
| Die casting | high | high (amortised die) | very low |
| Injection molding | medium–high | medium | very low |
| Vacuum casting | low | medium–high | (not for volume) |
| Rapid tooling | medium | medium | (bounded volume) |
| MIM / PM | high | high | low |
| Metal 3D printing | none | very high | high |

## Process notes worth remembering

- **CNC** is the "no-tooling guarantee" — always the fallback for low volume and tight
  tolerance; complex 5-axis geometry.
- **Sheet metal** is a folded flat part — no solid 3D shapes, ≤ 6 mm stock usually.
- **Laser cutting** is 2D only — flat parts with no bending (or flat blanks for bending).
- **Stamping / cold heading** need high volume to justify a die; unit price drops 5–10×.
- **Die casting** needs ≥ 3,000–5,000 pcs; thicker walls slow the cycle.
- **Injection molding** needs ≥ 500–1,000 pcs to justify the mold; huge catalogue of
  engineering plastics.
- **Vacuum casting / rapid tooling** are bridge processes between prototype and mold.
- **MIM** is for small complex stainless / steel parts (the "metal injection molding"
  size limit — think MIM when a part is too complex for PM and too costly to CNC at
  10,000+ pcs). Typical part: < 100 g, < 100 mm.
- **Powder metallurgy** is simple near-net shapes (gears, bushings, bearings).
- **Metal 3D printing** where geometry can't be machined (internal channels, lattices)
  or quantities are low; post-machining for tolerance & finish is common.

> AI生成
