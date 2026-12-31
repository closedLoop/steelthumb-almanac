---
type: Procedure
title: Care for blackcurrants and investigate swollen buds
description: Manage regional moisture needs and distinguish bud symptoms.
status: draft
sources:
- id: rhs-black
  title: RHS — How to grow blackcurrants
  resource: https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own
- id: ontario-black
  title: OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs-bud
  title: RHS — Blackcurrant big bud mite
  resource: https://www.rhs.org.uk/biodiversity/blackcurrant-big-bud-mite
- id: martat-currants
  title: Martat — Herukoiden kasvatus
  resource: https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot-water
    kind: recommendation
    statement: Keep container compost evenly moist during growth.
    applicability:
      conditions: UK blackcurrants in pots.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Plant Care — Watering
  - id: pot-feed
    kind: recommendation
    statement: RHS offers high-potassium liquid feed fortnightly during growth.
    applicability:
      conditions: UK container branch; use actual product dilution instructions.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Plant Care — Feeding
    quantity:
      property: liquid_feed_interval
      unit: week
      value: 2
      basis: Growing season only; not a concentration.
  - id: ontario-water
    kind: recommendation
    statement: Ontario advises about 25 mm weekly from bloom through harvest, supplementing rainfall as
      needed.
    applicability:
      conditions: Ontario ground-grown currants/gooseberries; not a pot dose.
    evidence:
    - source_id: ontario-black
      relation: supports
      locator: Irrigation, PDF page 3
    quantity:
      property: weekly_total_water
      unit: mm/week
      value: 25
      basis: Approximate rain plus irrigation during bloom-to-harvest.
  - id: buds
    kind: descriptive
    statement: Big-bud-mite symptoms include rounded swollen winter buds; healthy buds are pointed and
      longer than broad.
    applicability:
      conditions: Blackcurrant diagnostic comparison, not certainty from one swollen bud.
    evidence:
    - source_id: rhs-bud
      relation: supports
      locator: Symptoms
  - id: mite-response
    kind: recommendation
    statement: Some mite presence can be tolerated; replace heavily affected plants after harvest with
      clean stock in autumn.
    applicability:
      conditions: RHS UK management after identifying substantial big-bud-mite damage.
    evidence:
    - source_id: rhs-bud
      relation: supports
      locator: Management
  - id: finland-water
    kind: recommendation
    statement: Martat recommends watering during dry periods and the first years after planting.
    applicability:
      conditions: Finnish household currant guidance applied to ordinary ground-grown blackcurrant bushes;
        not a cultivar trial or container protocol.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Hoito — opening paragraph
  - id: finland-feed
    kind: recommendation
    statement: Martat advises moderate compost or manure-product feeding, avoiding excessive nitrogen.
    applicability:
      conditions: Finnish household currant guidance applied to ordinary ground-grown blackcurrant bushes;
        not a cultivar trial or container protocol.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Hoito — opening paragraph
  relations:
  - predicate: applies_to
    target: /crops/blackcurrant.md
---

# Care for blackcurrants and investigate swollen buds

Record ground versus container, recent rainfall/watering, cultivar and growth stage before choosing a response. Obtain a local nutrient plan for ground bushes; the pot product must provide its own dilution and application instructions.

<a id="pot-water"></a>
Keep container compost evenly moist during growth.[^rhs-black]

<a id="pot-feed"></a>
RHS offers high-potassium liquid feed fortnightly during growth.[^rhs-black]

<a id="ontario-water"></a>
Ontario advises about 25 mm weekly from bloom through harvest, supplementing rainfall as needed.[^ontario-black]

<a id="buds"></a>
Big-bud-mite symptoms include rounded swollen winter buds; healthy buds are pointed and longer than broad.[^rhs-bud]

<a id="mite-response"></a>
Some mite presence can be tolerated; replace heavily affected plants after harvest with clean stock in autumn.[^rhs-bud]

UK versus Ontario: RHS says established ground bushes normally need no routine watering, whereas Ontario gives the flowering-to-harvest water guideline above.[^rhs-black] Keep climate and soil context attached; do not use either as a universal drought rule. Check actual root-zone moisture. The container feed branch is an option, not a dose to add to every existing nutrient program.

Editorial diagnostic sequence: compare abnormal buds with healthy buds on the same bush, record whether they open and whether leaves/flowers develop, and photograph the pattern. Distinguish this from a whole dry rootball, ordinary dormant pointed buds or shoot dieback. Seek local diagnosis before removing a plant if the cause is uncertain. Follow the source's response only after the problem and severity are established; record how replacement stock grows rather than claiming a treatment cured the old bush.

No pesticide recipe or complete reversion-virus diagnosis is established here. Bird protection, frost protection and long-term pot renewal need their own local implementation decisions. [Pruning](prune-blackcurrant.md) · [Harvest](harvest-blackcurrant.md) · [Crop](../crops/blackcurrant.md).


[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).
[^ontario-black]: [OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^rhs-bud]: [RHS — Blackcurrant big bud mite](https://www.rhs.org.uk/biodiversity/blackcurrant-big-bud-mite).

## Finnish ground branch

Continue from the [Finnish planting branch](plant-blackcurrant.md#finland-depth). Record plant age, soil moisture and all nutrient inputs before adjusting management.

<a id="finland-water"></a>
Martat recommends watering during dry periods and the first years after planting.[^martat-currants]

<a id="finland-feed"></a>
Martat advises moderate compost or manure-product feeding, avoiding excessive nitrogen.[^martat-currants]

Implementation boundary: neither sentence supplies an irrigation volume, compost analysis or product dose. Choose inputs through local soil assessment and the actual product instructions; do not transfer the UK pot-feed interval or Ontario water quantity automatically. Avoid adding a second program merely because growth seems poor. Inspect the root zone and bud pattern first, using the diagnostic comparison above while seeking local confirmation of the cause. Record any intervention and later response separately. Finnish pest management and a quantified nutrient plan remain unresolved; this is supported routine-care guidance, not a complete local diagnosis or fertilization prescription.

[Source inspection](../sources/blackcurrant-finnish-home-pruning-research.md).

[^martat-currants]: [Martat — Herukoiden kasvatus](https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/).
