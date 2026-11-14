---
type: Procedure
title: Sow and care for Miyashige daikon
description: Supplier ground layout with explicitly supplemental Minnesota depth and care guidance.
status: draft
sources:
- id: johnny-miyashige
  title: Johnny’s Selected Seeds — Miyashige, item 625
  resource: https://www.johnnyseeds.com/vegetables/radishes/miyashige-radish-seed-625.html
- id: umn-radish
  title: Marissa Schuh and Jill MacKenzie — Growing radishes in home gardens, UMN Extension, reviewed
    2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soil
    kind: recommendation
    statement: Prepare deep, friable, well-drained soil; raised beds can ease long-root development and
      harvest.
    applicability:
      conditions: Long daikon route; no universal bed depth implied.
    evidence:
    - source_id: johnny-miyashige
      relation: supports
      locator: Growing Information — CULTURE
  - id: density
    kind: recommendation
    statement: Sow about ten seeds per foot, thin to 4–6 inches between plants and space rows 18 inches
      apart.
    applicability:
      conditions: Supplier specialty/daikon instructions applied to Miyashige.
    evidence:
    - source_id: johnny-miyashige
      relation: supports
      locator: Growing Information — DIRECT SEEDING
    quantity:
      property: sowing_density
      unit: seed/ft
      value: 10
      basis: Thin to 4–6 inches; rows 18 inches.
  - id: depth
    kind: recommendation
    statement: Minnesota permits sowing larger radish varieties up to 1 inch deep.
    applicability:
      conditions: Supplemental larger-radish depth limit; not a Miyashige supplier setting.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Direct seeding and thinning, step 4
    quantity:
      property: sowing_depth_limit
      unit: in
      value: 1
      basis: Upper depth stated for larger varieties, not a universal optimum.
  - id: moisture
    kind: recommendation
    statement: Check moisture below the surface and water deeply enough to wet the root zone.
    applicability:
      conditions: Regional radish guidance; rainfall and soil change frequency.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Watering
  - id: weeds
    kind: recommendation
    statement: Control young weeds with shallow cultivation that avoids root damage.
    applicability:
      conditions: Daikon ground crop.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Controlling weeds
  - id: crust
    kind: recommendation
    statement: If crusted soil impedes emergence, lightly wet the surface to soften it.
    applicability:
      conditions: Observed surface crust after rain or excessive irrigation; not every failed emergence.
    evidence:
    - source_id: umn-radish
      relation: supports
      locator: Direct seeding and thinning, step 5
  relations:
  - predicate: applies_to
    target: /crops/daikon.md
---

# Sow and care for Miyashige daikon

Use labeled [Miyashige](../cultivars/miyashige-daikon.md) [daikon](../crops/daikon.md) seed, prepared soil, measuring tools and water. Confirm a locally suitable fall-crop sowing window and nutrient plan from a soil test. The supplier specifies season and layout but omits depth; Minnesota's larger-radish limit below is a disclosed supplement, not a trial of the combined method.

<a id="soil"></a>
Prepare deep, friable, well-drained soil; raised beds can ease long-root development and harvest.[^johnny-miyashige]

<a id="density"></a>
Sow about ten seeds per foot, thin to 4–6 inches between plants and space rows 18 inches apart.[^johnny-miyashige]

<a id="depth"></a>
Minnesota permits sowing larger radish varieties up to 1 inch deep.[^umn-radish]

<a id="moisture"></a>
Check moisture below the surface and water deeply enough to wet the root zone.[^umn-radish]

<a id="weeds"></a>
Control young weeds with shallow cultivation that avoids root damage.[^umn-radish]

<a id="crust"></a>
If crusted soil impedes emergence, lightly wet the surface to soften it.[^umn-radish]

Editorial sequence: prepare and mark the rows, sow and cover within the stated depth limit, water gently and label the lot/date. Thin to the supplier's retained spacing as seedlings establish. The precise thinning stage and a stock-specific sowing depth remain packet/local inputs. Inspect moisture and weeds throughout root enlargement, and follow soil-test/product directions for any nutrient addition.

<a id="investigate"></a>
## Investigate poor emergence or small roots

For patchy emergence, distinguish a hard surface crust from dry seedbed or damaged seed; apply the supported softening response only when crust is present, then recheck emergence. For small roots, measure spacing before assuming fertilizer deficiency. Minnesota identifies crowding as a cause of roots failing to develop.[^umn-radish] Correct crowding toward the retained layout and inspect later root enlargement. Check seasonal suitability if plants flower early; Johnny's advises matching the variety's planting season to reduce bolting.[^johnny-miyashige] A bolted root is not promised to recover by extra feeding. Persistent damage needs local diagnosis.

[Harvest](harvest-daikon.md) · [Sources](../sources/daikon-research.md). Final pot depth, count, medium and feed regime remain incomplete; the salad-radish container recipe is not transferred to this long selection.


[^johnny-miyashige]: [Johnny’s Selected Seeds — Miyashige, item 625](https://www.johnnyseeds.com/vegetables/radishes/miyashige-radish-seed-625.html).
[^umn-radish]: [Marissa Schuh and Jill MacKenzie — Growing radishes in home gardens, UMN Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-radishes).
