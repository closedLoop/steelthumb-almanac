---
type: Cultivar
title: Groninger Brussels sprouts
description: Polish supplier selection and field-layout guidance, with a mild-winter qualification.
status: draft
sources:
- id: legutko-groninger
  title: W. Legutko — Kapusta brukselska Groninger 1g; undated product guidance, inspected 2026-09-28
  resource: https://www.esklep.legutko.com.pl/nasiona/197-kapusta-brukselska-groninger-5903837439607.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: selection
    kind: descriptive
    statement: Legutko describes Groninger as medium-late, with dark-green, fairly compact sprouts, intended
      for early-winter harvest.
    applicability:
      conditions: Groninger Brussels sprouts, Polish supplier product EAN 5903837439607; calendar is a
        supplier regional example, not all climates.
    evidence:
    - source_id: legutko-groninger
      relation: supports
      locator: Product description paragraph
  - id: calendar
    kind: recommendation
    statement: The product narrative calls for April nursery sowing and transplanting in late May or early
      June.
    applicability:
      conditions: Groninger Brussels sprouts, Polish supplier product EAN 5903837439607; calendar is a
        supplier regional example, not all climates.
    evidence:
    - source_id: legutko-groninger
      relation: supports
      locator: Product description paragraph
  - id: spacing
    kind: recommendation
    statement: The supplier specifies a 40–50 cm × 40–50 cm transplant layout.
    applicability:
      conditions: Groninger Brussels sprouts, Polish supplier product EAN 5903837439607; calendar is a
        supplier regional example, not all climates.
    evidence:
    - source_id: legutko-groninger
      relation: supports
      locator: Product description paragraph
    quantity:
      property: plant_spacing
      unit: cm
      min: 40
      max: 50
      basis: Same interval on both axes of supplier layout; not container dimensions.
  - id: winter
    kind: descriptive
    statement: Legutko qualifies successful in-ground overwintering of Groninger as applying to a mild
      winter.
    applicability:
      conditions: Groninger Brussels sprouts, Polish supplier product EAN 5903837439607; calendar is a
        supplier regional example, not all climates.
    evidence:
    - source_id: legutko-groninger
      relation: supports
      locator: Product description paragraph
  relations:
  - predicate: cultivar_of
    target: /crops/brussels-sprouts.md
---

# Groninger Brussels sprouts

A named selection of [Brussels sprouts](../crops/brussels-sprouts.md), scoped here to Legutko's product description. Keep the actual supplier and packet identity with the planting record; this is not comparative performance evidence.

## Selection and regional plan

<a id="selection"></a>
Legutko describes Groninger as medium-late, with dark-green, fairly compact sprouts, intended for early-winter harvest.[^legutko-groninger]

<a id="calendar"></a>
The product narrative calls for April nursery sowing and transplanting in late May or early June.[^legutko-groninger]

<a id="spacing"></a>
The supplier specifies a 40–50 cm × 40–50 cm transplant layout.[^legutko-groninger]

<a id="winter"></a>
Legutko qualifies successful in-ground overwintering of Groninger as applying to a mild winter.[^legutko-groninger]

## Quick reference and task continuation

| Decision | Supported input |
| --- | --- |
| Intended crop | [Medium-late, early-winter selection](#selection) |
| Nursery / transplant calendar | [Polish supplier narrative](#calendar) |
| Field layout | [Both axes 40–50 cm](#spacing) |
| Winter holding | [Mild-winter condition](#winter); no quantified exposure limit |

The product attribute list broadens sowing to April–May, including direct sowing, whereas its narrative specifies April nursery sowing. This profile retains the narrative branch; obtain the actual packet's depth, nursery conditions and transplant-readiness instructions before treating it as a complete establishment procedure. No days-to-maturity value is inferred from “medium-late.”

The existing [Swedish nursery procedure](../procedures/start-brussels-sprouts-sweden.md) and [Minnesota procedure](../procedures/start-brussels-sprouts-minnesota.md) are separate regional alternatives, not missing steps proven for this product. General [care investigation](../procedures/tend-brussels-sprouts.md) and [physical harvest](../procedures/harvest-brussels-sprouts.md) are available as explicitly cross-source continuations. For loose sprouts, examine heat, moisture and nutrient history rather than diagnosing solely from cultivar name.

Before winter holding, establish the site's expected exposure and a local protection/harvest plan. “Mild” has no numerical definition here. Topping effects, winter survival thresholds, soil-specific feed, container suitability and controlled-system settings remain unresolved. The [Swedish topping guide](../guides/brussels-sprouts-sweden-harvest.md) does not prove a Polish Groninger response.

Record packet identity, sowing/transplant dates, layout, weather exposure and actual harvest condition. These would be new observations; none are supplied here. [Source context](../sources/brussels-sprouts-research.md).


[^legutko-groninger]: [W. Legutko — Kapusta brukselska Groninger 1g; undated product guidance, inspected 2026-09-28](https://www.esklep.legutko.com.pl/nasiona/197-kapusta-brukselska-groninger-5903837439607.html).
