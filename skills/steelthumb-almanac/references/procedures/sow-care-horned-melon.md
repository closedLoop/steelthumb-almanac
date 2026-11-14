---
type: Procedure
title: Sow and care for horned melon
description: General supplier ground route, with unresolved packet and nutrient inputs.
status: draft
sources:
- id: rhs-horned
  title: RHS — Cucumis metuliferus plant profile
  resource: https://www.rhs.org.uk/plants/158213/cucumis-metuliferus-f/details
- id: baker-jelly
  title: Shannon McCabe — How To Grow Jelly Melon Seeds, Baker Creek
  resource: https://www.rareseeds.com/blog/post/how-to-grow-jelly-melon
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a warm, sheltered, sunny site with moist but well-drained soil.
    applicability:
      conditions: RHS horned-melon cultivation; not a complete greenhouse climate recipe.
    evidence:
    - source_id: rhs-horned
      relation: supports
      locator: Cultivation
  - id: sow
    kind: recommendation
    statement: Direct-sow after frost danger has passed, placing seed ½ inch deep.
    applicability:
      conditions: Baker Creek general jelly-melon route, not a global calendar.
    evidence:
    - source_id: baker-jelly
      relation: supports
      locator: START
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Direct sowing after frost danger.
  - id: spacing
    kind: recommendation
    statement: Space plants 18 inches apart.
    applicability:
      conditions: General Baker Creek guide; not final container volume or row spacing.
    evidence:
    - source_id: baker-jelly
      relation: supports
      locator: GROW
    quantity:
      property: plant_spacing
      unit: in
      value: 18
      basis: General guide, not all named selections.
  - id: care
    kind: recommendation
    statement: Provide compost-amended rich soil, regular watering and summer mulch; trellis or fencing
      can support vines.
    applicability:
      conditions: General supplier ground-care guidance; no numerical nutrient or irrigation prescription.
    evidence:
    - source_id: baker-jelly
      relation: supports
      locator: GROW
  - id: pollination
    kind: recommendation
    statement: Keep flowers accessible to insects; remove any night-time pest-exclusion cover during the
      day.
    applicability:
      conditions: Supplier insect-pollination guidance; not evidence that covers control every pest.
    evidence:
    - source_id: baker-jelly
      relation: supports
      locator: PESTS/SPECIAL CONSIDERATIONS; SAVE
  relations:
  - predicate: applies_to
    target: /crops/horned-melon.md
---

# Sow and care for horned melon

Gather labeled cultivated [horned melon](../crops/horned-melon.md) seed, measuring tools, water, prepared ground and a support plan. Match the seed selection and season to the site. For [Kiwano Rund](../cultivars/kiwano-rund.md), resolve its actual packet instructions instead of assuming this general guide overrides them.

<a id="site"></a>
Use a warm, sheltered, sunny site with moist but well-drained soil.[^rhs-horned]

<a id="sow"></a>
Direct-sow after frost danger has passed, placing seed ½ inch deep.[^baker-jelly]

<a id="spacing"></a>
Space plants 18 inches apart.[^baker-jelly]

<a id="care"></a>
Provide compost-amended rich soil, regular watering and summer mulch; trellis or fencing can support vines.[^baker-jelly]

<a id="pollination"></a>
Keep flowers accessible to insects; remove any night-time pest-exclusion cover during the day.[^baker-jelly]

Editorial sequence: prepare the planting area, mark plant positions, sow and cover at the stated depth, water gently and label the seed lot/date. Check moisture and emergence. Seed count per station and thinning are not specified by the inspected guide; obtain that packet input rather than infer a hill count from cucumber instructions. Train vines onto the chosen support without constricting stems. Inspect soil moisture, drainage, growth and fruit load before changing watering or nutrients; obtain local soil-test interpretation and product-label doses if additional feeding is needed.

## Investigate lack of fruit

Check whether flowers are present, insects can reach them and covers are being removed as specified. Record flowering and weather before assuming lack of fruit means nutrient deficiency. Restore obstructed access, then watch subsequent flowers for developing fruit. These are editorial checks based on the source's pollination requirement, not a complete hand-pollination or pest-treatment protocol.

If emergence fails, inspect moisture, temperature and an affected seed before resowing. Do not equate a calendar delay with dead seed. Exact germination temperature, transplant stage and container geometry remain unresolved. [Harvest](harvest-horned-melon.md) · [Sources](../sources/horned-melon-research.md).


[^rhs-horned]: [RHS — Cucumis metuliferus plant profile](https://www.rhs.org.uk/plants/158213/cucumis-metuliferus-f/details).
[^baker-jelly]: [Shannon McCabe — How To Grow Jelly Melon Seeds, Baker Creek](https://www.rareseeds.com/blog/post/how-to-grow-jelly-melon).
