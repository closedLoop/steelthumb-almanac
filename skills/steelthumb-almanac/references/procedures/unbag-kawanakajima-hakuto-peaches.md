---
type: Procedure
title: Remove peach bags and manage leaf cover in Nagano
description: Fruit-stage decisions and staged bag removal from the Nagano cultivar manual.
status: draft
sources:
- id: nagano-colour
  title: JA Green Nagano — 8 袋外し、葉摘み、着色管理、新梢管理等
  resource: https://www.ja-grn.iijan.or.jp/hubfs/8%20_%E8%A2%8B%E5%A4%96%E3%81%97%E3%80%81%E8%91%89%E6%91%98%E3%81%BF%E3%80%81%E7%9D%80%E8%89%B2%E7%AE%A1%E7%90%86%E3%80%81%E6%96%B0%E6%A2%A2%E7%AE%A1%E7%90%86.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: timing
    kind: recommendation
    statement: Use about seven days before expected harvest as a starting estimate, adjusted to the orchard
      and weather.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (1) 除袋目安と管理について
    quantity:
      property: nominal_preharvest_interval
      unit: day
      value: 7
      basis: Approximate lead time for bag removal, not days after bag fitting.
  - id: stage
    kind: recommendation
    statement: Remove bags at a whitish pale-green stage; do not wait until ground colour has cleared
      over the whole fruit.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (1)② and Figure 1
  - id: passes
    kind: recommendation
    statement: Start with large fruit; reassess smaller, lower and inner-canopy fruit later in separate
      passes.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (1)②
  - id: double
    kind: recommendation
    statement: With double bags, remove only the outer layer about three days earlier.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (1)②
    quantity:
      property: outer_layer_lead
      unit: day
      value: 3
      basis: Approximate lead relative to main bag-removal timing; retain the inner layer initially.
  - id: leaves
    kind: recommendation
    statement: Once the fruit tip begins colouring, remove leaves touching fruit, limiting removal to
      about five leaves per fruit.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (2) 着色管理, 葉つみ①–②
    quantity:
      property: leaf_removal_limit
      unit: leaf/fruit
      value: 5
      basis: Approximate ceiling, not a target or mandatory removal count.
  - id: heat
    kind: recommendation
    statement: Avoid excessive leaf removal, particularly during prolonged heat, because fruit quality
      and sunburn risk can worsen.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 1, (2) 葉つみ③–④
  - id: ripeness
    kind: recommendation
    statement: Where colouring precedes maturity, assess ripeness before picking rather than using colour
      alone.
    applicability:
      conditions: JA Green Nagano section linked from Kawanakajima Hakuto cultivar manual; local bagged
        peach colour management, subject to actual fruit development.
    evidence:
    - source_id: nagano-colour
      relation: supports
      locator: PDF page 2, 反射シート②
  relations:
  - predicate: applies_to
    target: /crops/peach.md
---

# Remove peach bags and manage leaf cover in Nagano

Use this [peach](../crops/peach.md) task after [fitting bags](bag-kawanakajima-hakuto-peaches.md) to identified [Kawanakajima Hakuto](../cultivars/kawanakajima-hakuto-peach.md). Record actual bag construction, predicted local harvest stage and canopy position. Have the bag manufacturer's opening instructions and safe access. This route is for developing colour; it is not Okayama's white-fruit practice of retaining shading until harvest.

## Assess before opening

<a id="timing"></a>
Use about seven days before expected harvest as a starting estimate, adjusted to the orchard and weather.[^nagano-colour]

<a id="stage"></a>
Remove bags at a whitish pale-green stage; do not wait until ground colour has cleared over the whole fruit.[^nagano-colour]

Figure 1 depicts ground colour clearing around the fruit tip while green remains near the stem cavity and suture. Use those landmarks as a visual comparison, not a calibrated colour chart. The manual's calendar example does not match the cultivar landing page's typical harvest window closely enough to prescribe fixed dates; local fruit stage and harvest guidance remain necessary.

## Remove in stages

<a id="passes"></a>
Start with large fruit; reassess smaller, lower and inner-canopy fruit later in separate passes.[^nagano-colour]

<a id="double"></a>
With double bags, remove only the outer layer about three days earlier.[^nagano-colour]

Editorial physical action: support the fruit without pulling it, release the bag fastener as its design permits, and withdraw the selected paper layer without scraping the fruit or bending its stem. The source prescribes layer and timing; this gentle handling description is an editorial implementation, not an inspected removal-video transcript. Stop if the closure cannot be released without damage and consult its supplier instructions.

Record which layer was removed and which fruit remain covered. Reinspect later fruit before the next pass rather than stripping every bag on one date. The lead-time settings are approximate and depend on the maturity decision above.

## Retain useful leaf cover and reassess

<a id="leaves"></a>
Once the fruit tip begins colouring, remove leaves touching fruit, limiting removal to about five leaves per fruit.[^nagano-colour]

<a id="heat"></a>
Avoid excessive leaf removal, particularly during prolonged heat, because fruit quality and sunburn risk can worsen.[^nagano-colour]

<a id="ripeness"></a>
Where colouring precedes maturity, assess ripeness before picking rather than using colour alone.[^nagano-colour]

Editorial follow-up: compare colour, firmness and newly exposed skin after each pass. Distinguish slow colouring from softening or visible exposure injury; avoid escalating leaf removal merely to force colour. Seek local advice if damage or maturity is uncertain. Follow the [Japanese harvest assessment](../guides/peach-japan-crop-care.md#harvest) for the cultivar and intended use.

Reflective-sheet installation, branch removal, pesticides and foliar fertilizer are separate tasks and are not prescribed here. No guaranteed colouring interval or yield benefit is established. [Source inspection and calendar boundary](../sources/peach-colour-research.md).


[^nagano-colour]: [JA Green Nagano — 8 袋外し、葉摘み、着色管理、新梢管理等](https://www.ja-grn.iijan.or.jp/hubfs/8%20_%E8%A2%8B%E5%A4%96%E3%81%97%E3%80%81%E8%91%89%E6%91%98%E3%81%BF%E3%80%81%E7%9D%80%E8%89%B2%E7%AE%A1%E7%90%86%E3%80%81%E6%96%B0%E6%A2%A2%E7%AE%A1%E7%90%86.pdf).
