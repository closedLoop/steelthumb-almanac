---
type: Procedure
title: Train established muntries on a low trellis
description: Supplier-scoped vertical support and careful branch training, with follow-up
  for crowding.
status: draft
sources:
- id: tucker-muntries
  title: Tucker Bush — Muntries, Kunzea pomifera, undated supplier page
  resource: https://tuckerbush.com.au/muntries-kunzea-pomifera/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: height
    kind: recommendation
    statement: Use a vertical trellis 1 m high.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol. Supplier trellis branch.
    evidence:
    - source_id: tucker-muntries
      relation: supports
      locator: 'FAQ: How do I train my Muntrie onto a trellis?'
    quantity:
      property: trellis_height
      unit: m
      value: 1
      basis: Vertical support height, not plant spacing.
  - id: wires
    kind: recommendation
    statement: Space trellis wires about 10–20 cm apart.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol. Supplier trellis branch.
    evidence:
    - source_id: tucker-muntries
      relation: supports
      locator: 'FAQ: trellis'
    quantity:
      property: wire_spacing
      unit: cm
      min: 10
      max: 20
      basis: Spacing between support wires; not between plants.
  - id: weave
    kind: recommendation
    statement: Weave branches carefully along and through wires; tie if necessary.
    applicability:
      conditions: Identified cultivated Kunzea pomifera for fruit; no named nursery
        clone or globally transferable operating protocol. Supplier trellis branch.
    evidence:
    - source_id: tucker-muntries
      relation: supports
      locator: 'FAQ: trellis'
---

# Train established muntries on a low trellis

Use for an already established, identified [muntries plant](../crops/muntries.md). Resolve planting and nutrition separately; [irrigated-layout examples](../guides/muntries-irrigated-layout.md) distinguish plant distances from support dimensions. Have a stable support and suitable ties ready; anchoring, wire gauge and structural loads are not specified by the source. Do not treat this as a construction certification or an automatic planter layout.

1. <a id="height"></a><a id="wires"></a>Use a 1 m vertical support with wires about 10–20 cm apart.[^tucker-muntries]
2. <a id="weave"></a>Carefully guide branches through and along it, securing with ties where needed.[^tucker-muntries] Stop if a branch cannot be positioned without damage; seek nursery advice rather than forcing it.

<a id="follow-up"></a>
## Follow up

Check the training after growth and weather events: look for slipping branches, tight ties and crowding, then adjust the support or ties without forcing stems. These are editorial inspection steps, not reported trial outcomes. The supplier places trellised-plant pruning just before winter.[^tucker-muntries] It does not give a cut position or removal fraction; obtain a local pruning demonstration before substantial cutting. Do not export this seasonal wording as a worldwide month.

Trellising does not establish fruit set. If flowers produce little fruit, work through [pollination questions](../guides/muntries-pollination.md). Record actual observations before changing multiple inputs. Mature load and planter size remain [open](../sources/muntries-research.md); the [hand-harvest task](harvest-muntries.md) now supplies scoped collection guidance.

[^tucker-muntries]: [Tucker Bush — Muntries, Kunzea pomifera, undated supplier page](https://tuckerbush.com.au/muntries-kunzea-pomifera/).
