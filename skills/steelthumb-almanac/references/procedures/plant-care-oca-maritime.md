---
type: Procedure
title: Plant and care for oca in a maritime garden
description: A whole-tuber field route based on Pacific Northwest grower instructions.
status: draft
sources:
- id: cultivariable-oca
  title: Cultivariable — Oca (Oxalis tuberosa), growing guide
  resource: https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-oca/
- id: go-oca
  title: Garden Organic — Oca growing guide
  resource: https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-oca
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant whole tubers outdoors in spring after frost risk has passed.
    applicability:
      conditions: Cultivariable grower guidance based on the maritime Pacific Northwest; whole-tuber outdoor
        crop, not universal climate suitability.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Planting; Growing from Tubers
  - id: site
    kind: recommendation
    statement: In cool maritime conditions, use full sun and loose soil; compost or a suitable complete
      organic fertilizer can supply nutrients.
    applicability:
      conditions: Cultivariable grower guidance based on the maritime Pacific Northwest; whole-tuber outdoor
        crop, not universal climate suitability.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Climate Tolerance; Soil Requirements
  - id: depth
    kind: recommendation
    statement: Cultivariable gives a planting depth of 5–7.5 cm, shallower for smaller planting pieces
      and deeper for larger ones.
    applicability:
      conditions: Cultivariable grower guidance based on the maritime Pacific Northwest; whole-tuber outdoor
        crop, not universal climate suitability.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Growing from Tubers
    quantity:
      property: planting_depth
      unit: cm
      min: 5
      max: 7.5
      basis: Grower-stated depth; source does not define a tuber top-versus-base datum.
  - id: layout
    kind: recommendation
    statement: Cultivariable uses 46 cm within rows and offers 122 cm between rows for a comfortable walkway.
    applicability:
      conditions: Cultivariable grower guidance based on the maritime Pacific Northwest; whole-tuber outdoor
        crop, not universal climate suitability.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Planting, spacing paragraph
    quantity:
      property: within_row_spacing
      unit: cm
      value: 46
      basis: Paired here with 122 cm row spacing; source also describes closer alternatives.
  - id: rows
    kind: recommendation
    statement: The selected row spacing is 122 cm.
    applicability:
      conditions: Cultivariable grower guidance based on the maritime Pacific Northwest; whole-tuber outdoor
        crop, not universal climate suitability.
    evidence:
    - source_id: cultivariable-oca
      relation: supports
      locator: Planting, spacing paragraph
    quantity:
      property: row_spacing
      unit: cm
      value: 122
      basis: Editorial choice of the source’s wider walkway layout, not an optimum.
  - id: water
    kind: recommendation
    statement: Water during dry spells, including the autumn tuber-forming period.
    applicability:
      conditions: UK guidance combined editorially with the maritime planting route; water volume and
        interval depend on site.
    evidence:
    - source_id: go-oca
      relation: supports
      locator: Transplanting oca, final paragraph
  relations:
  - predicate: applies_to
    target: /crops/oca.md
---

# Plant and care for oca in a maritime garden

Have labeled culinary [oca](../crops/oca.md) tubers, a prepared drained bed, measuring tools and a water supply. Resolve soil amendments with a local soil assessment or applicable product instructions; the source gives no universal fertilizer dose. Choose this route only where there is a plausible autumn tuber-growing window before severe cold. [Harvest planning](harvest-oca-tubers.md) belongs before planting.

<a id="season"></a>
Plant whole tubers outdoors in spring after frost risk has passed.[^cultivariable-oca]

<a id="site"></a>
In cool maritime conditions, use full sun and loose soil; compost or a suitable complete organic fertilizer can supply nutrients.[^cultivariable-oca]

<a id="depth"></a>
Cultivariable gives a planting depth of 5–7.5 cm, shallower for smaller planting pieces and deeper for larger ones.[^cultivariable-oca]

<a id="layout"></a>
Cultivariable uses 46 cm within rows and offers 122 cm between rows for a comfortable walkway.[^cultivariable-oca]

<a id="rows"></a>
The selected row spacing is 122 cm.[^cultivariable-oca]

<a id="water"></a>
Water during dry spells, including the autumn tuber-forming period.[^go-oca]

Editorial sequence: mark the layout, make planting positions using the supplier's interpretation of planting depth, place whole tubers and cover them. Record actual soil coverage because the published depth has no explicit reference point. Do not silently reinterpret it as a precision requirement. Monitor emergence and soil moisture; retain stock labels.

## Investigate and follow up

For weak growth, inspect moisture and drainage before adding fertilizer. Compare summer conditions with the intended cool-maritime scope. For lush foliage but few tubers, review the season and [short-day requirement](harvest-oca-tubers.md#short-days) before treating the plant as diseased. Record the date and condition of a sample harvest rather than digging the entire crop to test readiness. Unexpected lesions or decay need a supplier/local diagnostic review; this page supplies no pesticide prescription.

The water advice is an explicit synthesis from the UK guide, not an independent trial of this exact layout. Soil amendment rate, exact irrigation volume and protection design remain local inputs. Other sources use different spacing and light conditions; [source comparisons](../sources/oca-research.md) retain them rather than averaging them. Container dimensions and soilless solutions cannot be inferred from this field layout.


[^cultivariable-oca]: [Cultivariable — Oca (Oxalis tuberosa), growing guide](https://www.cultivariable.com/instructions/andean-roots-tubers/how-to-grow-oca/).
[^go-oca]: [Garden Organic — Oca growing guide](https://www.gardenorganic.org.uk/expert-advice/how-to-grow/growing-guides/vegetables-herbs-guides/how-to-grow-oca).
