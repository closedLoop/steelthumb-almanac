---
type: Procedure
title: Establish and monitor large cardamom in Sikkim
description: Sawney field branch with explicit source conflicts and disease-screening limits.
status: draft
sources:
- id: sikkim-soil
  title: 'Sikkim Agriculture — Large cardamom: Soil requirement'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=119
- id: sikkim-field
  title: 'Sikkim Agriculture — Large cardamom: Field preparation and sowing'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=121
- id: sikkim-water
  title: 'Sikkim Agriculture — Large cardamom: Water and irrigation'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=123
- id: board-protection
  title: Spices Board — Plant Protection Code for Large Cardamom, January 2024, version 2.0
  resource: https://www.indianspices.com/sites/default/files/plant_protection_large.pdf
- id: sikkim-climate
  title: 'Sikkim Agriculture — Large cardamom: Climatic requirement'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=118
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stock
    kind: recommendation
    statement: Use a mature tiller with 2–3 immature tillers or vegetative buds as the planting unit.
    applicability:
      conditions: Selected planting paragraph; introductory paragraph gives 1–2 instead.
    evidence:
    - source_id: sikkim-soil
      relation: supports
      locator: Planting
    quantity:
      property: developing_tillers_or_buds
      unit: count
      min: 2
      max: 3
      basis: Per planting unit in the selected Planting paragraph.
  - id: site
    kind: recommendation
    statement: Establish shade before planting and avoid waterlogged sites.
    applicability:
      conditions: Regional shaded field cultivation.
    evidence:
    - source_id: sikkim-field
      relation: supports
      locator: Canopy Requirement
  - id: spacing
    kind: recommendation
    statement: Use 1.8 × 1.8 m spacing for the Sawney field branch.
    applicability:
      conditions: Publisher groups Sawney with other robust cultivars.
    evidence:
    - source_id: sikkim-field
      relation: supports
      locator: Field Preparation and Sowing, wider-spacing sentence
    quantity:
      property: plant_spacing
      unit: m
      value: 1.8
      basis: Square field layout for robust cultivars; not nursery spacing.
  - id: placement
    kind: recommendation
    statement: Plant to the collar zone, avoid deep burial, stake against lodging and mulch the base.
    applicability:
      conditions: Field planting after sufficient soil moisture.
    evidence:
    - source_id: sikkim-soil
      relation: supports
      locator: Planting
  - id: weed-care
    kind: recommendation
    statement: Hand-pull weeds close to the clump and slash between plants; avoid clean weeding.
    applicability:
      conditions: Regional plantation maintenance.
    evidence:
    - source_id: sikkim-water
      relation: supports
      locator: Weed Control
  - id: virus-signs
    kind: descriptive
    statement: Chirke is associated with parallel pale stripes on young leaves; foorkey with bushy, stunted
      new tillers and small pale leaves.
    applicability:
      conditions: Symptom comparison, not diagnostic confirmation.
    evidence:
    - source_id: board-protection
      relation: supports
      locator: Printed page 25 — Viral diseases, Identification by symptoms
  - id: stock-exclusion
    kind: recommendation
    statement: Do not collect planting material from infected gardens, including apparently healthy plants
      in severely affected gardens.
    applicability:
      conditions: Disease prevention when sourcing stock.
    evidence:
    - source_id: board-protection
      relation: supports
      locator: Printed page 26 — Management of viral diseases, item 3
  relations:
  - predicate: applies_to
    target: /crops/large-cardamom.md
---

# Establish and monitor large cardamom in Sikkim

Start with a site assessed for this regional crop, identified nursery stock, existing shade, drainage, water access and a local soil-based amendment plan. This procedure begins with planting units, not a seed nursery. Confirm local slope stability and erosion controls before earthworks.

<a id="stock"></a>
Use a mature tiller with 2–3 immature tillers or vegetative buds as the planting unit.[^sikkim-soil]

<a id="site"></a>
Establish shade before planting and avoid waterlogged sites.[^sikkim-field]

<a id="spacing"></a>
Use 1.8 × 1.8 m spacing for the Sawney field branch.[^sikkim-field]

<a id="placement"></a>
Plant to the collar zone, avoid deep burial, stake against lodging and mulch the base.[^sikkim-soil]

Editorial sequence: mark the selected layout along the site's contours; prepare planting stations, preserving soil cover and drainage; place the rooted unit with its collar at the surface, settle the backfill, water and label. The Sikkim Soil Requirement page specifies a 30 cm cube pit, while Field Preparation lists only two dimensions. Pit excavation is not burial depth. This draft does not infer a third dimension for the latter description.[^sikkim-soil][^sikkim-field]

The regional planting window is June–July with adequate soil moisture. Site preparation timing and compost quantities differ across the departmental pages. Obtain a local amendment recommendation before planting; do not sum the different pit and maintenance doses. Neither a final pot size nor a container feeding conversion is established here.[^sikkim-soil][^sikkim-field]

## Maintain and investigate

<a id="weed-care"></a>
Hand-pull weeds close to the clump and slash between plants; avoid clean weeding.[^sikkim-water]

<a id="virus-signs"></a>
Chirke is associated with parallel pale stripes on young leaves; foorkey with bushy, stunted new tillers and small pale leaves.[^board-protection]

<a id="stock-exclusion"></a>
Do not collect planting material from infected gardens, including apparently healthy plants in severely affected gardens.[^board-protection]

Editorial monitoring: check root-zone moisture and drainage regularly, especially after dry spells or heavy rain; adjust watering to prevent prolonged drying without saturating the site. Record mulch, shade and irrigation changes. The source's first-year dry-season interval is not adopted as a universal irrigation schedule.[^sikkim-water]

Distinguish uniform yellowing or wilting from striped new leaves and clustered stunted shoots. Record affected clumps, photograph new growth and obtain local plant-health diagnosis before attributing symptoms to a virus. Keep suspect stock out of propagation and avoid moving sap-contaminated tools onto healthy plants. The Board recommends removal of diagnosed diseased plants; agree a local disposal and implement-sanitation method rather than relying on its unqualified “hot water” wording.[^board-protection]

For poor capsule set, record whether flowers formed, rainfall during flowering and observed pollinator visits. Sikkim describes persistent flowering-season rain as a constraint on bee activity and capsule set; this is a possible cause to investigate, not proof for an individual clump.[^sikkim-climate]

Observe and record subsequent new growth and flowering separately from the action taken. Persistent decline requires diagnosis rather than repeated blind fertilizer additions. [Crop](../crops/large-cardamom.md) · [Harvest](harvest-large-cardamom-spikes.md).


[^sikkim-soil]: [Sikkim Agriculture — Large cardamom: Soil requirement](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=119).
[^sikkim-field]: [Sikkim Agriculture — Large cardamom: Field preparation and sowing](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=121).
[^sikkim-water]: [Sikkim Agriculture — Large cardamom: Water and irrigation](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=123).
[^board-protection]: [Spices Board — Plant Protection Code for Large Cardamom, January 2024, version 2.0](https://www.indianspices.com/sites/default/files/plant_protection_large.pdf).

[^sikkim-climate]: [Sikkim Agriculture — Large cardamom: Climatic requirement](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=118).
