---
type: Guide
title: Ginger regional production routes
description: Keep Florida containers, Delaware baby ginger and Tamil Nadu soil guidance distinct.
status: draft
sources:
- id: uf-ginger
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
- id: ud-ginger
  title: Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware
  resource: https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf
- id: uh-ginger
  title: Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2,
    January 2015
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf
- id: tnau-ginger
  title: 'TNAU — Horticulture: Spice crops: Ginger, May 2014'
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: delaware-layout
    kind: recommendation
    statement: Delaware uses 10 × 10-inch plant spacing and 3-foot walking alleys for its baby-ginger
      route.
    applicability:
      conditions: University of Delaware Mid-Atlantic baby-ginger soil production; local frost-free season
        and transplants.
    evidence:
    - source_id: ud-ginger
      relation: supports
      locator: PDF page 2, Transplanting
    quantity:
      property: plant_spacing
      unit: in
      value: 10
      basis: Both directions; walking alley is separate.
  - id: delaware-hill
    kind: recommendation
    statement: Delaware starts hilling at 30 days after planting and uses 30% shade over tunnels.
    applicability:
      conditions: University of Delaware Mid-Atlantic baby-ginger soil production; local frost-free season
        and transplants.
    evidence:
    - source_id: ud-ginger
      relation: supports
      locator: PDF page 3, Earthing up and Shading
    quantity:
      property: hilling_start_after_planting
      unit: day
      value: 30
      basis: Soil ridging; shade percentage is a distinct setting.
  - id: india-season
    kind: recommendation
    statement: TNAU places planting in May–June in warm, humid conditions and well-drained, humus-rich
      loam.
    applicability:
      conditions: Tamil Nadu extension guidance, updated May 2014; do not transplant calendar worldwide.
    evidence:
    - source_id: tnau-ginger
      relation: supports
      locator: Season; Soil and climate
  - id: india-layout
    kind: recommendation
    statement: TNAU gives irrigated ridges/furrows 40 × 20 cm spacing, versus rainfed raised-bed spacings
      of 20 × 20 or 25 × 25 cm.
    applicability:
      conditions: TNAU regional ginger field layouts.
    evidence:
    - source_id: tnau-ginger
      relation: supports
      locator: Spacing
    quantity:
      property: irrigated_row_spacing
      unit: cm
      value: 40
      basis: 20 cm within row; rainfed layouts remain separate.
  - id: india-harvest
    kind: recommendation
    statement: TNAU describes harvest at 8–9 months as foliage yellows and dries.
    applicability:
      conditions: TNAU regional ginger maturity guidance.
    evidence:
    - source_id: tnau-ginger
      relation: supports
      locator: Harvest
    quantity:
      property: crop_duration
      unit: month
      min: 8
      max: 9
      basis: Regional expectation, with foliage cues; not tunnel baby harvest.
---

# Ginger regional production routes

The [crop hub](../crops/ginger.md) leads to a Florida container sequence. The regional claims below are field/tunnel evidence, not interchangeable settings for the same recipe.

<a id="delaware-layout"></a>
Delaware uses 10 × 10-inch plant spacing and 3-foot walking alleys for its baby-ginger route.[^ud-ginger]

<a id="delaware-hill"></a>
Delaware starts hilling at 30 days after planting and uses 30% shade over tunnels.[^ud-ginger]

<a id="india-season"></a>
TNAU places planting in May–June in warm, humid conditions and well-drained, humus-rich loam.[^tnau-ginger]

<a id="india-layout"></a>
TNAU gives irrigated ridges/furrows 40 × 20 cm spacing, versus rainfed raised-bed spacings of 20 × 20 or 25 × 25 cm.[^tnau-ginger]

<a id="india-harvest"></a>
TNAU describes harvest at 8–9 months as foliage yellows and dries.[^tnau-ginger]

## Decisions still needed

Delaware: obtain local frost protection, actual transplanting depth and a soil-test-based nutrient plan before treating the tunnel branch as complete. The handout's moisture percentage refers to field capacity, not air humidity; this guide does not turn it into an uncalibrated sensor target. Hilling here differs from Florida guidance, whose authors report no benefit under their shorter season; retain system context rather than asserting either practice universal.[^uf-ginger][^ud-ginger]

Tamil Nadu: the inspected page supplies spacing but no planting depth. Obtain current regional planting-depth and nutrient guidance before a complete soil route; old chemical protection instructions are not adopted. A cultivar name in its list is not an independently demonstrated performance comparison.

Ontario, Sweden, Osaka, Nairobi and other requested anchors require their own season, cultivar and system research. The presence of greenhouse and hydroponic mentions in the Delaware handout supplies no nutrient-solution, aeration or aquaculture operating protocol. These systems remain unassessed here.

[Source scope](../sources/ginger-research.md) · [Harvest task](../procedures/harvest-ginger.md).


[^uf-ginger]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
[^ud-ginger]: [Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf).
[^uh-ginger]: [Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2, January 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf).
[^tnau-ginger]: [TNAU — Horticulture: Spice crops: Ginger, May 2014](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_ginger.html).
