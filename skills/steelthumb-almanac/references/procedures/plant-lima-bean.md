---
type: Procedure
title: Plant lima beans in a temperate garden
description: Direct-sowing layout with local frost, cultivar and fertility inputs.
status: draft
sources:
- id: umn-beans
  title: Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans
- id: il-beans
  title: 'University of Illinois Extension — Beans: Hort Answers, undated'
  resource: https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9
- id: uh-beans
  title: Richard Ebesu — Home Garden Beans, HGV-8, May 2004
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/HGV-8.pdf
- id: usu-planting
  title: 'Utah State University — Planting and Spacing: legumes, undated'
  resource: https://extension.usu.edu/vegetableguide/legumes/planting
- id: usu-borer
  title: Utah State University — Lima Bean Pod Borer, undated
  resource: https://extension.usu.edu/planthealth/ipm/notes_ag/veg-lima-bean-pod-borer
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use full sun and moist, well-drained soil.
    applicability:
      conditions: Illinois mixed common/lima-bean garden guidance, explicitly including P. lunatus; ground
        sowing by labeled growth habit.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Soil Conditions; Exposure/Light Requirements
  - id: depth
    kind: recommendation
    statement: Sow bean seeds 1 inch deep.
    applicability:
      conditions: Illinois mixed common/lima-bean garden guidance, explicitly including P. lunatus; ground
        sowing by labeled growth habit.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: Illinois all-variety bean guidance; not a container depth.
  - id: bush
    kind: recommendation
    statement: For bush beans, space seeds 2–4 inches apart in rows at least 18–24 inches apart.
    applicability:
      conditions: Illinois mixed common/lima-bean garden guidance, explicitly including P. lunatus; ground
        sowing by labeled growth habit.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Spacing
    quantity:
      property: bush_seed_spacing
      unit: in
      min: 2
      max: 4
      basis: Seed spacing; row spacing retained in statement.
  - id: pole
    kind: recommendation
    statement: For pole beans in rows, space seeds 4–6 inches apart and rows 30–36 inches apart.
    applicability:
      conditions: Illinois mixed common/lima-bean garden guidance, explicitly including P. lunatus; ground
        sowing by labeled growth habit.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Spacing
    quantity:
      property: pole_seed_spacing
      unit: in
      min: 4
      max: 6
      basis: Illinois row branch; not the alternative hill method.
  - id: warm-soil
    kind: descriptive
    statement: USU groups lima beans with warm-season legumes whose germination is best above 65°F soil
      temperature.
    applicability:
      conditions: Utah warm-season legume guidance; not a lethal threshold or optimum air temperature.
    evidence:
    - source_id: usu-planting
      relation: supports
      locator: Opening paragraph
    quantity:
      property: soil_temperature_for_germination
      unit: degF
      value: 65
      basis: Above this value; source class-level guidance.
  relations:
  - predicate: applies_to
    target: /crops/lima-bean.md
---

# Plant lima beans in a temperate garden

Have labeled seed, a sunny drained bed, water and a support appropriate to the actual pole cultivar if selected. Determine the local frost-free opportunity and cultivar season length before sowing. The Illinois layout is the selected numerical branch; the Utah temperature observation is a disclosed cross-regional planning input, not an experimentally tested combined protocol.

<a id="site"></a>
Use full sun and moist, well-drained soil.[^il-beans]

<a id="depth"></a>
Sow bean seeds 1 inch deep.[^il-beans]

<a id="bush"></a>
For bush beans, space seeds 2–4 inches apart in rows at least 18–24 inches apart.[^il-beans]

<a id="pole"></a>
For pole beans in rows, space seeds 4–6 inches apart and rows 30–36 inches apart.[^il-beans]

<a id="warm-soil"></a>
USU groups lima beans with warm-season legumes whose germination is best above 65°F soil temperature.[^usu-planting]

Use the chosen habit's row pattern and record the seed lot, date and soil conditions. Cover the seed to the selected depth. Final stand adjustments and exact support dimensions should follow the actual cultivar instructions; the generic row patterns do not prove an optimal plant population.

The Illinois page says to water immediately after planting in Culture, but Additional Notes says not to do so. That internal inconsistency is not resolved here. Establishment moisture should be planned for the actual bed and seed instructions; do not interpret the conflicting line as a reason to leave a dry seedbed dry. Check the seed zone and subsequent emergence, recording dry, persistently wet or crusted conditions before deciding to resow.

The regional depth is also not universal: USU's mixed-legume page gives a shallower range, while the Hawaiian branch has its own instructions. Keep source, soil and cultivar context attached. Do not average the depths. Nutrient dose and inoculant selection require local soil/seed guidance; no blanket nitrogen recipe is supplied. Continue with [care](care-for-lima-bean.md) and [harvest](harvest-lima-beans.md). [Crop](../crops/lima-bean.md) · [Hawaiian limits](../guides/lima-bean-hawaii.md) · [Sources](../sources/lima-bean-research.md).


[^umn-beans]: [Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans).
[^il-beans]: [University of Illinois Extension — Beans: Hort Answers, undated](https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9).
[^uh-beans]: [Richard Ebesu — Home Garden Beans, HGV-8, May 2004](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/HGV-8.pdf).
[^usu-planting]: [Utah State University — Planting and Spacing: legumes, undated](https://extension.usu.edu/vegetableguide/legumes/planting).
[^usu-borer]: [Utah State University — Lima Bean Pod Borer, undated](https://extension.usu.edu/planthealth/ipm/notes_ag/veg-lima-bean-pod-borer).
