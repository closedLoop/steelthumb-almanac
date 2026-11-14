---
type: Procedure
title: Establish and care for bitter gourd
description: Supplier nursery route and regional maintenance with a pollination investigation.
status: draft
sources:
- id: tournesol-bitter-melon
  title: Tourne-Sol — Bitter Melon, SQ806
  resource: https://fermetournesol.qc.ca/en/products/sq806
- id: nparks-bitter-gourd
  title: NParks GardeningSG — Bitter Gourd, July 19, 2023
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/bitter-gourd/
- id: uf-bitter-melon
  title: 'Guodong Liu and colleagues — Bitter Melon: an Asian Vegetable Expanding in Florida, HS1271'
  resource: https://ask.ifas.ufl.edu/publication/HS1271
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery
    kind: recommendation
    statement: Tourne-Sol specifies ½-inch seed depth, germination at 24–30°C, and three weeks indoors
      before planting out.
    applicability:
      conditions: SQ806 supplier nursery branch; germination setting, not season-long air target.
    evidence:
    - source_id: tournesol-bitter-melon
      relation: supports
      locator: How to grow — Planting Information; Directions To Start Indoors
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Seed cover; germination 24–30°C and three-week indoor lead.
  - id: harden
    kind: recommendation
    statement: Harden plants for 4–7 days before careful transplanting after frost risk passes.
    applicability:
      conditions: Supplier nursery route; avoid root disturbance.
    evidence:
    - source_id: tournesol-bitter-melon
      relation: supports
      locator: Planting Information; Directions To Start Indoors
    quantity:
      property: hardening_duration
      unit: day
      min: 4
      max: 7
      basis: Before outdoor transplanting, after frost risk passes.
  - id: layout
    kind: recommendation
    statement: For the transplant branch, Tourne-Sol specifies plants 18–24 inches apart in rows 5–6 feet
      apart.
    applicability:
      conditions: Do not substitute the page’s inconsistent direct-seeding thinning instructions.
    evidence:
    - source_id: tournesol-bitter-melon
      relation: supports
      locator: Directions To Start Indoors
    quantity:
      property: plant_spacing
      unit: in
      min: 18
      max: 24
      basis: Within rows; rows 5–6 ft apart.
  - id: support
    kind: recommendation
    statement: NParks recommends a sturdy trellis for bitter gourd.
    applicability:
      conditions: Singapore vine support; structure loads and anchoring need site design.
    evidence:
    - source_id: nparks-bitter-gourd
      relation: supports
      locator: Sun and soil needs
  - id: feed
    kind: recommendation
    statement: NParks suggests feeding monthly after first flowering with a fertilizer high in phosphorus
      and potassium.
    applicability:
      conditions: Singapore guidance; product rate remains an input.
    evidence:
    - source_id: nparks-bitter-gourd
      relation: supports
      locator: Growing
    quantity:
      property: feeding_interval
      unit: month
      value: 1
      basis: After first flower; no universal dose.
  - id: flowers
    kind: descriptive
    statement: Female bitter-melon flowers have a small fruit between flower and vine; pollen must reach
      them for fruit set.
    applicability:
      conditions: Garden identification of flower function, not a diagnosis of all fruit loss.
    evidence:
    - source_id: uf-bitter-melon
      relation: supports
      locator: Planting — flower and pollination paragraphs
  relations:
  - predicate: applies_to
    target: /crops/bitter-gourd.md
---

# Establish and care for bitter gourd

Use labeled [bitter-gourd](../crops/bitter-gourd.md) seed, draining nursery containers, germination medium, water, light and temperature measurement. This initial branch uses Tourne-Sol SQ806. A separate [Taiwan direct-sowing reference](direct-sow-bitter-gourd-taiwan.md) supplies an alternative starting method; do not combine its settings with this nursery branch. Select a sunny bed and plan trellis access before transplanting; the supplier specifies full sun.[^tournesol-bitter-melon]

<a id="nursery"></a>
Tourne-Sol specifies ½-inch seed depth, germination at 24–30°C, and three weeks indoors before planting out.[^tournesol-bitter-melon]

<a id="harden"></a>
Harden plants for 4–7 days before careful transplanting after frost risk passes.[^tournesol-bitter-melon]

<a id="layout"></a>
For the transplant branch, Tourne-Sol specifies plants 18–24 inches apart in rows 5–6 feet apart.[^tournesol-bitter-melon]

<a id="support"></a>
NParks recommends a sturdy trellis for bitter gourd.[^nparks-bitter-gourd]

<a id="feed"></a>
NParks suggests feeding monthly after first flowering with a fertilizer high in phosphorus and potassium.[^nparks-bitter-gourd]

<a id="flowers"></a>
Female bitter-melon flowers have a small fruit between flower and vine; pollen must reach them for fruit set.[^uf-bitter-melon]

Editorial implementation: keep nursery medium damp and inspect emergence; pot size and nursery feed must follow the chosen medium/product. Place the intact rootball into a prepared hole, settle soil around it and water. Exact rootball-depth guidance remains a research input rather than a stem-burial recommendation. Monitor root-zone moisture and drainage during growth; no fixed irrigation volume is supplied. Match fertilizer use to medium and label, not flower absence alone.

<a id="investigate"></a>
## Investigate fruit-set failure

Distinguish no flowers, only one flower type, and simultaneous male/female flowers without enlarging fruit. Observe visiting insects and whether covers obstruct access. Tourne-Sol directs removal of insect netting at flowering.[^tournesol-bitter-melon] UF describes manual pollen transfer from male to female flowers during active daytime flowering as an option where pollinators are lacking.[^uf-bitter-melon] This is not a complete controlled-pollination protocol. Observe subsequent fruit development after changing access; refer persistent decline or damaged fruit for local diagnosis.

Follow [harvest](harvest-bitter-gourd.md). Container width/count, medium-specific water/feed, trellis loads and protected systems remain unresolved. [Source differences](../sources/bitter-gourd-research.md).


[^tournesol-bitter-melon]: [Tourne-Sol — Bitter Melon, SQ806](https://fermetournesol.qc.ca/en/products/sq806).
[^nparks-bitter-gourd]: [NParks GardeningSG — Bitter Gourd, July 19, 2023](https://gardeningsg.nparks.gov.sg/gardening-resource-library/bitter-gourd/).
[^uf-bitter-melon]: [Guodong Liu and colleagues — Bitter Melon: an Asian Vegetable Expanding in Florida, HS1271](https://ask.ifas.ufl.edu/publication/HS1271).
