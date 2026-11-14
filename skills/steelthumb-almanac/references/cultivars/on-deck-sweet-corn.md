---
type: Cultivar
title: On Deck Hybrid sweet corn
description: Supplier-specific container dimensions and distinct seed versus plant counts.
status: draft
sources:
- id: burpee-on-deck
  title: Burpee — On Deck Hybrid corn, product description (undated)
  resource: https://www.burpee.com/vegetables/corn/corn-on-deck-hybrid-prod003168.html
- id: burpee-on-deck-support
  title: Burpee — Why did my On Deck corn not produce ears? (12 August 2022)
  resource: https://support.burpee.com/support/solutions/articles/60000729188-why-did-my-on-deck-corn-not-produce-ears-
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Burpee identifies On Deck as an F1 supersweet (Sh2) corn hybrid.
    applicability:
      conditions: Burpee On Deck Hybrid sweet corn; supplier container guidance, not independent trial
        verification or a rule for other cultivars.
    evidence:
    - source_id: burpee-on-deck
      relation: supports
      locator: Description and F1 Hybrid
  - id: seed-count
    kind: descriptive
    statement: The product description specifies 18 seeds per 24-inch container.
    applicability:
      conditions: Burpee On Deck Hybrid sweet corn; supplier container guidance, not independent trial
        verification or a rule for other cultivars.
    evidence:
    - source_id: burpee-on-deck
      relation: supports
      locator: Description
    quantity:
      property: seeds_per_container
      unit: seed/container
      value: 18
      basis: Seed count; product description does not specify thinning stage or final stand.
  - id: container-stand
    kind: descriptive
    statement: Burpee’s support article describes nine plants in a container 24 inches in diameter and
      depth as its smallest successful trial setup.
    applicability:
      conditions: Burpee On Deck Hybrid sweet corn; supplier container guidance, not independent trial
        verification or a rule for other cultivars.
    evidence:
    - source_id: burpee-on-deck-support
      relation: supports
      locator: Answer, first paragraph
    quantity:
      property: container_diameter
      unit: in
      value: 24
      basis: Supplier-reported setup also 24 inches deep with nine plants; trial methods not available
        in inspected article.
  - id: failure-factors
    kind: descriptive
    statement: For failure to form ears, Burpee lists temperature, fertilizer, water, sunlight, crowding
      and container size as possible factors.
    applicability:
      conditions: Burpee On Deck Hybrid sweet corn; supplier container guidance, not independent trial
        verification or a rule for other cultivars.
    evidence:
    - source_id: burpee-on-deck-support
      relation: supports
      locator: Answer, first and second paragraphs
  relations:
  - predicate: cultivar_of
    target: /crops/sweet-corn.md
---

# On Deck Hybrid sweet corn

<a id="identity"></a>
Burpee identifies On Deck as an F1 supersweet (Sh2) corn hybrid.[^burpee-on-deck]

<a id="seed-count"></a>
The product description specifies 18 seeds per 24-inch container.[^burpee-on-deck]

<a id="container-stand"></a>
Burpee’s support article describes nine plants in a container 24 inches in diameter and depth as its smallest successful trial setup.[^burpee-on-deck-support]

<a id="failure-factors"></a>
For failure to form ears, Burpee lists temperature, fertilizer, water, sunlight, crowding and container size as possible factors.[^burpee-on-deck-support]

## Choosing this route

Keep the current seed packet and cultivar name with the planting record. Eighteen seeds and nine plants are different quantities; the inspected pages do not state when or how to thin between them. Obtain the packet or supplier's complete layout and thinning instructions before treating these as one executable package. Do not simply retain eighteen mature plants in the support article's container.

The supplier reports a trial conclusion, but supplies no replication, medium, site or yield data in the inspected answer. It does not prove a universal minimum volume, independent performance or success in every climate. No cylinder-volume conversion is inferred from external dimensions. The named setup does not resolve the [Takii bag route](../guides/sweet-corn-japan.md), which uses other cultivars and different plant counts.

## Tasks and investigation

Use the [crop hub](../crops/sweet-corn.md) for navigation. Its [outdoor sowing](../procedures/sow-sweet-corn.md) and [care](../procedures/care-for-sweet-corn.md) pages are general US soil guidance, not a validated On Deck container package. Container medium, drainage, water volume, nutrition, seed layout and isolation/pollination instructions still need cultivar-specific evidence. The [fresh-ear harvest action](../procedures/harvest-sweet-corn.md) is a disclosed transfer from general sweet-corn extension guidance.

For no ears, record whether tassels and silks formed, actual container dimensions, surviving plant count, light exposure, moisture and fertilizer history. Compare these observations with the possible factors above; none alone establishes a diagnosis. Send unresolved cases with photographs and the planting record to the supplier. For ears present but poorly filled, use the separate [pollination investigation](../procedures/care-for-sweet-corn.md#poor-fill). Record later ear formation and fill after any change; do not label the response successful before observing an outcome.

Temperature and maturity figures on the product page were not adopted as global thresholds or guaranteed dates. Current availability and regional suitability are not established here. [Source inspection](../sources/sweet-corn-research.md).


[^burpee-on-deck]: [Burpee — On Deck Hybrid corn, product description (undated)](https://www.burpee.com/vegetables/corn/corn-on-deck-hybrid-prod003168.html).
[^burpee-on-deck-support]: [Burpee — Why did my On Deck corn not produce ears? (12 August 2022)](https://support.burpee.com/support/solutions/articles/60000729188-why-did-my-on-deck-corn-not-produce-ears-).
