---
type: Procedure
title: Sow and establish Malabar spinach
description: Separate direct-seed and transplant routes for cultivated leaf production.
status: draft
sources:
- id: johnny-malabar
  title: Johnny’s Selected Seeds — Malabar Spinach Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/malabar-spinach-key-growing-information.html
- id: wisconsin-malabar
  title: Susan Mahr — Malabar spinach, Basella alba; Wisconsin Extension
  resource: https://hort.extension.wisc.edu/articles/malabar-spinach-basella-alba/
- id: sakata-malabar923080
  title: Sakata Seed — ツルムラサキ つるむらさき, product 923080 (undated)
  resource: https://www.sakataseed.co.jp/product/item/?code=923080
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: direct
    kind: recommendation
    statement: After frost danger has passed, Johnny’s directs sowing 1–2 inches apart and ¼ inch deep
      in rows 36 inches apart, then thinning to 6 inches.
    applicability:
      conditions: Johnny’s Malabar spinach ground route, labeled Basella rubra.
    evidence:
    - source_id: johnny-malabar
      relation: supports
      locator: SOWING — direct sowing paragraph
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Seed depth; plant and row spacing remain in the statement.
  - id: indoor
    kind: recommendation
    statement: For transplants, Johnny’s starts seed 5–6 weeks before transplanting, in flats ¼ inch deep
      and ¼ inch apart; plant outdoors after frost danger at 6-inch spacing in 36-inch rows.
    applicability:
      conditions: Supplier flat route; weeks are measured before transplanting, not before last frost.
    evidence:
    - source_id: johnny-malabar
      relation: supports
      locator: SOWING — indoor flats and transplant paragraph
    quantity:
      property: indoor_lead_time
      unit: week
      min: 5
      max: 6
      basis: Before intended transplant date.
  - id: wisconsin
    kind: recommendation
    statement: Wisconsin Extension starts seed 6–8 weeks before last frost, delays outdoor planting until
      a few weeks after frost danger, and spaces transplants at least 1 foot apart in warmed soil.
    applicability:
      conditions: Wisconsin summer annual route; separate from supplier density.
    evidence:
    - source_id: wisconsin-malabar
      relation: supports
      locator: Seed-starting and transplant paragraphs
    quantity:
      property: indoor_lead_time
      unit: week
      min: 6
      max: 8
      basis: Before last frost, not before transplanting.
  - id: sakata-soak
    kind: recommendation
    statement: Sakata’s product instructions soak seed overnight in running water before sowing.
    applicability:
      conditions: Sakata product 923080, sold as a purple/green mixture in Japan; identified cultivated
        Basella, supplier ground route. Confirm actual packet and local season; not a Singapore cutting
        or global-density recommendation.
    evidence:
    - source_id: sakata-malabar923080
      relation: supports
      locator: タネまき, final note
  - id: sakata-sow
    kind: recommendation
    statement: On a 1 m-wide bed, sow 3–4 seeds per station about 1 cm deep, with 40 cm between rows and
      35 cm between stations; cover and press lightly.
    applicability:
      conditions: Sakata product 923080, sold as a purple/green mixture in Japan; identified cultivated
        Basella, supplier ground route. Confirm actual packet and local season; not a Singapore cutting
        or global-density recommendation.
    evidence:
    - source_id: sakata-malabar923080
      relation: supports
      locator: タネまき
  - id: sakata-thin
    kind: recommendation
    statement: At 3–4 true leaves, thin each station to one plant.
    applicability:
      conditions: Sakata product 923080, sold as a purple/green mixture in Japan; identified cultivated
        Basella, supplier ground route. Confirm actual packet and local season; not a Singapore cutting
        or global-density recommendation.
    evidence:
    - source_id: sakata-malabar923080
      relation: supports
      locator: 栽培管理, opening sentence
  relations:
  - predicate: applies_to
    target: /crops/malabar-spinach.md
---

# Sow and establish Malabar spinach

## Prepare and choose

Have labeled seed, a prepared well-drained bed, water and the [support and site](care-for-malabar-spinach.md#site). Indoor starts additionally need seed-starting flats and suitable growing conditions; a complete heated propagation recipe is not established here. Record the actual sowing and intended transplant dates. Choose one route below; do not average its timing or spacing with another source.

<a id="direct"></a>
After frost danger has passed, Johnny’s directs sowing 1–2 inches apart and ¼ inch deep in rows 36 inches apart, then thinning to 6 inches.[^johnny-malabar]

<a id="indoor"></a>
For transplants, Johnny’s starts seed 5–6 weeks before transplanting, in flats ¼ inch deep and ¼ inch apart; plant outdoors after frost danger at 6-inch spacing in 36-inch rows.[^johnny-malabar]

<a id="wisconsin"></a>
Wisconsin Extension starts seed 6–8 weeks before last frost, delays outdoor planting until a few weeks after frost danger, and spaces transplants at least 1 foot apart in warmed soil.[^wisconsin-malabar]

## Japanese supplier ground branch

Use Sakata's identified packet mixture and its locally applicable sowing season. The supplier describes purple and green material together; this is not a separate named cultivar or evidence that both colours perform identically.[^sakata-malabar923080] Prepare a bed with a local soil/input plan and access to water; follow the actual packet's emergence conditions rather than importing a Wisconsin calendar.

<a id="sakata-soak"></a>
Sakata’s product instructions soak seed overnight in running water before sowing.[^sakata-malabar923080]

<a id="sakata-sow"></a>
On a 1 m-wide bed, sow 3–4 seeds per station about 1 cm deep, with 40 cm between rows and 35 cm between stations; cover and press lightly.[^sakata-malabar923080]

<a id="sakata-thin"></a>
At 3–4 true leaves, thin each station to one plant.[^sakata-malabar923080]

Keep this station-sowing layout separate from the earlier supplier routes and the [Yokohama planter comparison](../guides/malabar-spinach-japan-planters.md). The green-curtain page uses a later thinning cue than this product page; choose the instructions matching the actual packet rather than averaging stages. Record emergence and surviving stations, maintain appropriate moisture without washing out seed, then use the [Sakata support and pinching branch](care-for-malabar-spinach.md#sakata-support).


## Follow up

Record emergence and surviving plants, then follow [care](care-for-malabar-spinach.md). Check soil warmth and moisture when establishment stalls; investigate seed condition and packet instructions before assuming failure from elapsed days alone. No guaranteed germination interval or indoor temperature/light setting is adopted here. Obtain the actual seed supplier’s propagation conditions if controlled germination is required.

The [Japanese planter comparison](../guides/malabar-spinach-japan-planters.md) now documents a separate size/layout proposal and unresolved height/input differences; it does not establish a universal pot or bag recipe. A nursery flat is not evidence for a final container. For stem material, choose the separate [Taiwan field cutting task](plant-malabar-spinach-cuttings-taiwan.md) or [Singapore planter task](plant-malabar-spinach-cuttings-singapore.md), retaining their unresolved local inputs. [Crop card](../crops/malabar-spinach.md).


[^johnny-malabar]: [Johnny’s Selected Seeds — Malabar Spinach Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/malabar-spinach-key-growing-information.html).
[^wisconsin-malabar]: [Susan Mahr — Malabar spinach, Basella alba; Wisconsin Extension](https://hort.extension.wisc.edu/articles/malabar-spinach-basella-alba/).


[^sakata-malabar923080]: [Sakata Seed — ツルムラサキ つるむらさき, product 923080 (undated)](https://www.sakataseed.co.jp/product/item/?code=923080).
