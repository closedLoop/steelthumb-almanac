---
type: Procedure
title: Care for Capsicum frutescens peppers
description: Moisture, fruit-stage feeding and a distinguishing mite check.
status: draft
sources:
- id: rhs-frutescens
  title: RHS — Capsicum frutescens species profile
  resource: https://www.rhs.org.uk/plants/157406/capsicum-frutescens/details
- id: rhs-chilli-growing
  title: RHS Advice Team — How to grow chilli peppers
  resource: https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own
- id: rhs-glasshouse-mite
  title: RHS Advice Team — Glasshouse red spider mite
  resource: https://www.rhs.org.uk/biodiversity/glasshouse-red-spider-mite
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Keep chilli soil or potting compost evenly moist.
    applicability:
      conditions: RHS general chilli guidance linked from species profile.
    evidence:
    - source_id: rhs-chilli-growing
      relation: supports
      locator: Plant Care — Watering
  - id: feed
    kind: recommendation
    statement: Use a high-potassium liquid feed after the first fruit sets.
    applicability:
      conditions: RHS species-page feeding stage; product dose not specified.
    evidence:
    - source_id: rhs-frutescens
      relation: supports
      locator: Cultivation
    - source_id: rhs-chilli-growing
      relation: qualifies
      locator: Plant Care — Feeding; general container advice starts at flowering instead
  - id: mites
    kind: descriptive
    statement: Fine pale leaf mottling warrants checking undersides with a 10× lens
      for mites and cast skins; heavy infestations can produce webbing.
    applicability:
      conditions: Potential glasshouse red spider mite; not diagnosis by mottling
        alone.
    evidence:
    - source_id: rhs-glasshouse-mite
      relation: supports
      locator: Symptoms
  - id: remove
    kind: recommendation
    statement: Remove severely mite-affected plants from glasshouses.
    applicability:
      conditions: Confirmed severe glasshouse red spider mite infestation.
    evidence:
    - source_id: rhs-glasshouse-mite
      relation: supports
      locator: Management
  relations:
  - predicate: applies_to
    target: /crops/capsicum-frutescens-peppers.md
---

# Care for Capsicum frutescens peppers

Record cultivar, location and stage. Monitor actual root-zone condition; the following is home-growing guidance, not a nutrient-solution or automated irrigation recipe.

<a id="water"></a>
Keep soil or potting compost **evenly moist**.[^rhs-chilli-growing] Check drainage and moisture before adjusting watering; a fixed volume or frequency is not established for every pot or climate.

<a id="feed"></a>
The species page advises **high-potassium liquid feed after the first fruit sets**.[^rhs-frutescens] Choose a product labeled for edible fruiting crops and follow its dilution and frequency. The linked general guide starts container feeding earlier, at flowering.[^rhs-chilli-growing] Preserve that difference: this page follows the species-page stage and does not establish which performs better for Tabasco. Record the selected approach.

## Investigate mottled foliage

<a id="mites"></a>
For fine pale mottling, inspect leaf undersides with a **10× lens** for mites and cast skins; heavy infestations may produce webbing.[^rhs-glasshouse-mite] Mottling alone does not establish the cause. If signs are absent or identification uncertain, submit photographs and growing records to a diagnostic service before intervention.

<a id="remove"></a>
Remove severely mite-affected plants from the glasshouse.[^rhs-glasshouse-mite] For less severe confirmed infestations, obtain locally suitable control guidance; no pesticide or biological-release prescription is supplied here. Editorial follow-up: inspect neighboring plants, record affected leaves and recheck for new injury after the chosen action. No actual treatment outcome is claimed.

Temperature/humidity controls, pollination management, other pests and perennial overwintering need further regional evidence. [Crop hub](../crops/capsicum-frutescens-peppers.md) · [Planting](plant-frutescens-peppers.md) · [Harvest](harvest-frutescens-peppers.md) · [Sources](../sources/frutescens-research.md).

[^rhs-frutescens]: [RHS — Capsicum frutescens species profile](https://www.rhs.org.uk/plants/157406/capsicum-frutescens/details).
[^rhs-chilli-growing]: [RHS Advice Team — How to grow chilli peppers](https://www.rhs.org.uk/vegetables/chilli-pepper/grow-your-own).
[^rhs-glasshouse-mite]: [RHS Advice Team — Glasshouse red spider mite](https://www.rhs.org.uk/biodiversity/glasshouse-red-spider-mite).
