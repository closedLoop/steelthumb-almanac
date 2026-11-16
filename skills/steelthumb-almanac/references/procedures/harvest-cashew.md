---
type: Procedure
title: Dual Harvest of Perishable Cashew Apples and Dry Inshell Nuts, plus Pest Diagnostics
description: 'Split harvest and orchard diagnostic procedure for Anacardium occidentale: daily on-tree cashew apple picking and immediate 0-5 C cold storage (~90% waste prevention), weekly dry-ground nut pickup, water-float maturity testing, drying inshell nuts to <=8-9% moisture, and Helopeltis/Plocaederus pest triage.'
status: draft
sources:
- id: fao-cashew-india
  title: 'Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e04.htm
- id: fao-minor-oil-cashew
  title: 'Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)'
  resource: https://www.fao.org/4/x5043e/x5043e06.htm
- id: fao-nandi-cashew
  title: 'Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)'
  resource: https://www.fao.org/4/ac451e/ac451e0b.htm
- id: pmc-apple-postharvest
  title: 'Postharvest Physiology, Perishability, and Cold-Storage Potential of Cashew Apple (Gutierrez-Paz et al., PMC11311269, 2024)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11311269/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harv-cashew-apple-cold
    kind: recommendation
    statement: 'Where harvesting both products, pick bright mature cashew apples (swollen non-climacteric pedicels, >80% water and ~240 mg/100 g vitamin C) directly from the canopy daily—rather than letting them smash on ground—twist off the raw nut cleanly without puncturing the shell, and cool apples promptly near 0-5 C (holding 15-20 days at 5 C or ~2 weeks at 0-1.7 C) or juice immediately to curb ~90% postharvest waste.'
    applicability:
      conditions: 'Fresh cashew apple dining, juice pressing, fermentation, and cold-chain handling'
    quantity:
      property: refrigerated cashew apple holding duration at ~5 C before decay
      min: 15
      max: 20
      unit: days
      basis: 'Gutierrez-Paz et al. (2024) cold-storage window vs <1-2 day ambient bruising collapse'
    evidence:
    - source_id: pmc-apple-postharvest
      relation: supports
      locator: 'Non-climacteric >80% moisture apple, ~90% loss if unhandled; 15-20 d at 5 C or ~2 wk at 0-1.7 C'
    - source_id: fao-cashew-india
      relation: supports
      locator: 'Daily tree harvest requirement for undamaged apples'
    - source_id: fao-nandi-cashew
      relation: supports
      locator: '~240 mg/100 g ascorbic acid and juice tannin profile of edible cashew apple'
  - id: harv-cashew-nut-drying
    kind: recommendation
    statement: 'For nut-focused harvests, allow mature nuts to drop naturally onto clean weeded orchard floors, collect weekly (more frequently if rain occurs), grade density via water-float testing, and sun-dry raw inshell nuts from ~25% moisture down to <=8-9% (target ~8%) before bagged ambient storage or safe outdoor thermal CNSL processing.'
    applicability:
      conditions: 'Dry-season raw inshell cashew nut harvesting and pre-roasting stabilization'
    quantity:
      property: safe inshell raw cashew storage moisture ceiling
      min: 8
      max: 9
      unit: '%'
      basis: 'FAO Minor Oil Crops (~8%) and FAO India (<9%) postharvest drying benchmarks'
    evidence:
    - source_id: fao-cashew-india
      relation: supports
      locator: 'Weekly fallen-nut pickup, water-float kernel maturity grading, and drying from ~25% to <9%'
    - source_id: fao-minor-oil-cashew
      relation: supports
      locator: 'Sun-drying raw inshell nuts to ~8% moisture before storage and 180-185 C roasting'
  - id: harv-cashew-pest-diagnostics
    kind: recommendation
    statement: 'Inspect new flushes, panicles, and trunk collars during harvest rounds to separate tea mosquito bug (Helopeltis antonii—necrotic black lesions on tender shoots and panicle blight) from cashew stem and root borer (Plocaederus ferrugineus—gum exudation and coarse sawdust frass at the lower trunk causing sudden yellowing and death).'
    applicability:
      conditions: 'Canopy and root-collar pest triage in bearing cashew groves'
    evidence:
    - source_id: fao-cashew-india
      relation: supports
      locator: 'Helopeltis antonii shoot/panicle blight vs Plocaederus ferrugineus basal gum/frass symptoms'
  relations:
  - predicate: applies_to
    target: /crops/cashew.md
---

This procedure details opposing harvest schedules for perishable **cashew apples** and stable **inshell nuts**, water-float grading, `<8–9%` drying, and key orchard diagnostics for [cashew](../crops/cashew.md) (see also [Safe Outdoor High-Heat CNSL Roasting, Shelling PPE, and Allergen Separation in Cashew](../procedures/process-cashew-cnsl.md) before cracking any raw nut).

## 1. Daily Tree-Pick Harvest and Cooling of Cashew Apples

<a id="harv-cashew-apple-cold"></a>
1. **Pick undamaged apples daily**: The juicy swollen cashew apple constitutes **~90% of whole-fruit weight**, carries **>80% moisture** and **~240 mg/100 g vitamin C**, and behaves as a fragile **non-climacteric** organ that bruises and ferments on contact with warm ground—explaining ~90% field waste when growers collect only dropped nuts[^fao-cashew-india][^fao-nandi-cashew][^pmc-apple-postharvest].
2. **Separate apple and nut carefully**: Gently twist the dry grey-brown raw nut off the apex of the red/yellow apple without squeezing or nicking the shell, leaving only safe CNSL-free pedicel flesh for food use[^fao-nandi-cashew].
3. **Refrigerate or press within hours**: Process juice/pulp immediately (clarifying astringent tannins if desired) or refrigerate undamaged fresh apples promptly at **0–5 °C** (**15–20 days at 5 °C** or **~2 weeks at 0–1.7 °C**)[^pmc-apple-postharvest].

## 2. Weekly Fallen-Nut Pickup, Float Grading, and Drying to `<=8–9%`

<a id="harv-cashew-nut-drying"></a>
1. **Keep the under-canopy floor clean and collect weekly**: Let physiologically mature nuts drop onto raked bare soil and gather them at least **once weekly** (every 2–3 days if late rains hit, preventing mold and sprouting)[^fao-cashew-india].
2. **Test kernel fill by water flotation**: Briefly float/submerge test samples in clean water—dense mature nuts sink cleanly while hollow/immature nuts float off for culling—then drain promptly[^fao-cashew-india].
3. **Dry from ~25% down to `<=8–9%` moisture**: Spread clean inshell nuts thin on sun-drying mats/concrete pads and turn regularly until moisture drops to **~8–9%** (target **~8%** per FAO processing benchmarks) before storing in dry ventilated sacks—never attempt hand shelling prior to controlled outdoor high-heat CNSL roasting or steam extraction[^fao-cashew-india][^fao-minor-oil-cashew].

## 3. Bearing Orchard Diagnostics

<a id="harv-cashew-pest-diagnostics"></a>
| Observed Symptom | Most Likely Cause | Confirmatory Check & Immediate Action |
| --- | --- | --- |
| **Water-soaked necrotic dark lesions on tender shoots/panicles**, followed by flower drop and dieback | **Tea mosquito bug** (*Helopeltis antonii*)[^fao-cashew-india] | Scout flush/panicle bugs at dawn; apply targeted extension-approved flush/blossom sprays timed to panicle emergence without overdosing nitrogen[^fao-cashew-india]. |
| **Gummy ooze, chewed bark tunnels, and extruded frass at the lower trunk/collar**, followed by chlorotic canopy collapse | **Cashew stem and root borer** (*Plocaederus ferrugineus*)[^fao-cashew-india] | Scrape bark at gum spots cleanly to chisel out grubs; swab tunnels with extension-labeled borer treatment and remove dead/abandoned host trees quickly[^fao-cashew-india]. |
| **Dry harvested nuts floating in water test** | Prematurely picked green nuts or severe moisture/nutrient stress during nut fill[^fao-cashew-india] | Wait for natural abscission onto weeded floors rather than stripping green nuts off branches[^fao-cashew-india]. |

[^fao-cashew-india]: [Integrated Production Practices of Cashew in India (Bhaskara Rao, FAO RAP)](https://www.fao.org/4/ac451e/ac451e04.htm)
[^fao-minor-oil-cashew]: [Cashew Processing and Thermal Shelling Specifications (FAO Minor Oil Crops)](https://www.fao.org/4/x5043e/x5043e06.htm)
[^fao-nandi-cashew]: [Cashew Nut Nutritional Quality, Vitamin C in Cashew Apple, and CNSL Composition (Nandi, FAO RAP)](https://www.fao.org/4/ac451e/ac451e0b.htm)
[^pmc-apple-postharvest]: [Postharvest Physiology, Perishability, and Cold-Storage Potential of Cashew Apple (Gutierrez-Paz et al., PMC11311269, 2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11311269/)
