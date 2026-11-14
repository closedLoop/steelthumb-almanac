---
type: Procedure
title: 'Plant pole snap beans: California route'
description: Soil-temperature gate and trellis establishment; local timing and fertility remain site inputs.
status: draft
sources:
- id: uc-bean
  title: UC IPM — Cultural Tips for Growing Beans
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-beans/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: temperature
    kind: recommendation
    statement: Sow after frost risk with soil at least 60°F.
    applicability:
      conditions: UC IPM California pole snap-bean direct-sowing guidance; site climate and cultivar still
        require local selection.
    evidence:
    - source_id: uc-bean
      relation: supports
      locator: Time to Plant; Planting
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degF
      value: 60
      basis: Soil temperature, not minimum night air temperature.
  - id: layout
    kind: recommendation
    statement: Use a 6–10 ft trellis; sow 1 inch deep and 4 inches apart on both sides, then thin to 6
      inches.
    applicability:
      conditions: UC IPM California pole snap-bean direct-sowing guidance; site climate and cultivar still
        require local selection.
    evidence:
    - source_id: uc-bean
      relation: supports
      locator: Planting, For pole varieties
    quantity:
      property: sowing_depth
      unit: in
      value: 1
      basis: California pole-bean sowing; final within-row spacing 6 inches.
  - id: local-season
    kind: descriptive
    statement: UC cautions that its California regional planting dates are approximate because local climates
      vary.
    applicability:
      conditions: UC IPM California pole snap-bean direct-sowing guidance; site climate and cultivar still
        require local selection.
    evidence:
    - source_id: uc-bean
      relation: supports
      locator: Time to Plant, footnote below planting-date table
  relations:
  - predicate: applies_to
    target: /crops/pole-bean.md
---

# Plant pole snap beans: California route

Prepare labeled climbing common snap-bean seed, a soil-temperature measurement, a drained amended bed, irrigation and a stable trellis. Obtain local soil-test and nutrient guidance before planting; the source's generic fertilizer section is not treated as a crop-specific prescription. This route is relevant to California research, but it does not establish a single Oakland-wide calendar.

<a id="temperature"></a>
Sow after frost risk with soil at least 60°F.[^uc-bean]

<a id="layout"></a>
Use a 6–10 ft trellis; sow 1 inch deep and 4 inches apart on both sides, then thin to 6 inches.[^uc-bean]

<a id="local-season"></a>
UC cautions that its California regional planting dates are approximate because local climates vary.[^uc-bean]

The distance of each row from the trellis is not specified; choose it with the actual support and access arrangement, labeling that layout decision as an adaptation. Do not import the UK wigwam density into this two-sided trellis pattern. Record sowing, emergence, thinning and local conditions. If establishment fails, inspect actual soil temperature and moisture and refer the lot to its supplier.

Continue with [care and investigation](care-for-pole-bean.md); using its cross-regional observation sequence here is an editorial synthesis, not a tested combined protocol. [Harvest](harvest-pole-snap-bean.md) · [Crop hub](../crops/pole-bean.md).


[^uc-bean]: [UC IPM — Cultural Tips for Growing Beans](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-beans/).
