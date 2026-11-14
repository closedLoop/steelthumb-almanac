---
type: Procedure
title: Sow parsnip
description: Establish a UK outdoor root crop from fresh direct-sown seed.
status: draft
sources:
- id: rhs-parsnip
  title: RHS Advice Team — How to grow parsnips
  resource: https://www.rhs.org.uk/vegetables/parsnips/grow-your-own
- id: usu-parsnip
  title: Dan Drost, Utah State University Extension — How to Grow Parsnips in Your Garden (June 2020)
  resource: https://extension.usu.edu/yardandgarden/research/parsnips-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: seed
    kind: recommendation
    statement: Use fresh seed and sow directly after UK soil warms in mid-spring; avoid transplanting
      the taproot.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: What and where to buy; Sowing
  - id: site
    kind: recommendation
    statement: Choose sunny, deep, freely draining ground; remove stones and relieve compaction before
      sowing.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Preparing The Ground
  - id: sow
    kind: recommendation
    statement: Sow 1 cm deep, placing three seeds every 15 cm in rows 30 cm apart; moisten dry drills
      and cover the seed.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Sowing, drill and station paragraph
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: RHS metric setting; station and row intervals retained in statement.
  - id: thin
    kind: recommendation
    statement: Thin to one seedling every 15 cm, retaining the stronger plants.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Sowing, final paragraph
    quantity:
      property: final_plant_spacing
      unit: cm
      value: 15
      basis: Within rows, after emergence.
  - id: emergence
    kind: recommendation
    statement: RHS allows 14–30 days for emergence depending on conditions; keep sowings weeded and watered
      during dry spells.
    applicability:
      conditions: Cultivated parsnip roots in UK outdoor soil; RHS route, not a global calendar.
    evidence:
    - source_id: rhs-parsnip
      relation: supports
      locator: Sowing, emergence paragraph
    quantity:
      property: emergence_interval
      unit: day
      min: 14
      max: 30
      basis: From sowing to emergence; conditions affect this interval.
  - id: fertility
    kind: recommendation
    statement: Determine preplant fertilizer needs from a soil test and follow its recommendations.
    applicability:
      conditions: Utah soil-test principle; local test interpretation required, no universal dose.
    evidence:
    - source_id: usu-parsnip
      relation: supports
      locator: Soil Preparation
  relations:
  - predicate: applies_to
    target: /crops/parsnip.md
---

# Sow parsnip

Have labeled fresh seed, a marked bed, water and measuring tools. Choose this UK layout as a complete branch; US spacings in the source notes are alternatives, not conversions. Obtain local soil-test guidance before deciding on fertilizer.

<a id="seed"></a>
Use fresh seed and sow directly after UK soil warms in mid-spring; avoid transplanting the taproot.[^rhs-parsnip]

<a id="site"></a>
Choose sunny, deep, freely draining ground; remove stones and relieve compaction before sowing.[^rhs-parsnip]

<a id="sow"></a>
Sow 1 cm deep, placing three seeds every 15 cm in rows 30 cm apart; moisten dry drills and cover the seed.[^rhs-parsnip]

<a id="thin"></a>
Thin to one seedling every 15 cm, retaining the stronger plants.[^rhs-parsnip]

<a id="emergence"></a>
RHS allows 14–30 days for emergence depending on conditions; keep sowings weeded and watered during dry spells.[^rhs-parsnip]

<a id="fertility"></a>
Determine preplant fertilizer needs from a soil test and follow its recommendations.[^usu-parsnip]

The sources disagree about incorporating compost immediately before planting. For this UK branch, follow the [RHS timing distinction in the source notes](../sources/parsnip-research.md#soil-preparation); do not combine its bed preparation with the Utah amendment prescription.

Record sowing date, seed lot, rainfall and emergence. If establishment is sparse, distinguish an un-emerged row from seedlings that emerged and disappeared. Review seed age, surface drying/crusting and temperature before choosing a new sowing; no rescue interval or guaranteed success is established. Obtain local seasonal advice if a replacement would fall outside the selected route.

Continue with [care and root-defect checks](care-for-parsnip.md). Numeric container depth and plant count require separate evidence. [Crop card](../crops/parsnip.md).


[^rhs-parsnip]: [RHS Advice Team — How to grow parsnips](https://www.rhs.org.uk/vegetables/parsnips/grow-your-own).
[^usu-parsnip]: [Dan Drost, Utah State University Extension — How to Grow Parsnips in Your Garden (June 2020)](https://extension.usu.edu/yardandgarden/research/parsnips-in-the-garden).
