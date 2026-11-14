---
type: Procedure
title: Harvest baby or mature ginger
description: Choose the rhizome stage and physically lift, trim and clean the crop.
status: draft
sources:
- id: ud-ginger
  title: Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware
  resource: https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf
- id: uh-ginger
  title: Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2,
    January 2015
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: baby-time
    kind: recommendation
    statement: Delaware gives baby harvest at 4–5 months after tunnel transplanting, or 5–6 months after
      field transplanting.
    applicability:
      conditions: University of Delaware Mid-Atlantic baby-ginger soil production; local frost-free season
        and transplants.
    evidence:
    - source_id: ud-ginger
      relation: supports
      locator: PDF page 3, Harvesting
    quantity:
      property: tunnel_time_after_transplanting
      unit: month
      min: 4
      max: 5
      basis: Baby stage; distinct field interval retained in statement, not time since presprouting.
  - id: lift
    kind: recommendation
    statement: Loosen soil with a shovel, lift the whole plant steadily by its foliage, move into shade,
      trim stems and roots with pruners, and wash.
    applicability:
      conditions: University of Delaware Mid-Atlantic baby-ginger soil production; local frost-free season
        and transplants.
    evidence:
    - source_id: ud-ginger
      relation: supports
      locator: PDF pages 3–4, Harvesting
  - id: mature
    kind: recommendation
    statement: For mature harvest, look for declining tops and plump rhizomes with dry yellow-brown skin.
    applicability:
      conditions: Mature ginger rhizomes; premature decline alone does not establish maturity.
    evidence:
    - source_id: uh-ginger
      relation: supports
      locator: PDF page 1, Horticultural Maturity Indices
  - id: young
    kind: descriptive
    statement: Young ginger has little fiber; mature rhizomes are fibrous and used as a culinary spice.
    applicability:
      conditions: Culinary ginger harvest stages; not a processing or preservation recipe.
    evidence:
    - source_id: uh-ginger
      relation: supports
      locator: PDF page 1, opening paragraphs and Quality Characteristics
  relations:
  - predicate: applies_to
    target: /crops/ginger.md
---

# Harvest baby or mature ginger

Have a shovel, clean pruners, washing water and a shaded work area. Choose the intended stage before harvesting; do not use a mature-storage promise for baby rhizomes.

<a id="baby-time"></a>
Delaware gives baby harvest at 4–5 months after tunnel transplanting, or 5–6 months after field transplanting.[^ud-ginger]

<a id="lift"></a>
Loosen soil with a shovel, lift the whole plant steadily by its foliage, move into shade, trim stems and roots with pruners, and wash.[^ud-ginger]

<a id="mature"></a>
For mature harvest, look for declining tops and plump rhizomes with dry yellow-brown skin.[^uh-ginger]

<a id="young"></a>
Young ginger has little fiber; mature rhizomes are fibrous and used as a culinary spice.[^uh-ginger]

For the Florida container route, loosening and lifting from a pot is an editorial transfer of the soil harvest action: support the container and rhizome mass, and free the medium before pulling. Container-specific harvest efficiency has not been tested here. Record harvest date, time since transplanting and actual rhizome condition. The Delaware calendar is an expectation for its route, not a Florida or worldwide maturity clock.

If foliage declines early, consult [care and diagnosis](care-for-ginger.md) before calling the crop mature. A representative rhizome check helps distinguish desired stage from crop failure; neither age nor yellow leaves alone establish sound produce. Follow [storage guidance](store-ginger.md) for sound mature rhizomes; long-term baby storage remains unresolved.

[Crop hub](../crops/ginger.md) · [Regional guidance](../guides/ginger-regional-routes.md).


[^ud-ginger]: [Shem Elias and Gordon Johnson — Growing Baby Ginger, University of Delaware](https://bpb-us-w2.wpmucdn.com/sites.udel.edu/dist/f/9280/files/2023/01/General_7_S_Elias_handout.pdf).
[^uh-ginger]: [Robert E. Paull and Ching Cheng Chen — Ginger Postharvest Quality-Maintenance Guidelines, VC-2, January 2015](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/VC-2.pdf).
