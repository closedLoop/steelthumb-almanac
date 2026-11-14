---
type: Crop
title: Fennel microgreens
description: Young fennel shoots with a Bronze substrate-tray route and separate experimental evidence.
status: draft
sources:
- id: johnny-bronze-fennel-micro
  title: Johnny’s Selected Seeds — Bronze Fennel Organic Microgreen Seed, 784MG
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/fennel-bronze-organic-microgreen-seed-784MG.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: Johnny’s offers Foeniculum vulgare Bronze seed for microgreens.
    applicability:
      conditions: Named supplier microgreen material; no botanical equivalence with Aganarpo or Orazio
        asserted.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: Title; Quick Facts — Latin Name
  - id: maturity
    kind: descriptive
    statement: The Bronze microgreen product lists 16–25 days from sowing to harvest.
    applicability:
      conditions: Supplier estimate, dependent on conditions and desired stage; not a guaranteed date.
    evidence:
    - source_id: johnny-bronze-fennel-micro
      relation: supports
      locator: Quick Facts — Days To Maturity
    quantity:
      property: supplier_harvest_interval
      unit: day
      min: 16
      max: 25
      basis: From sowing; not transplant age.
---

# Fennel microgreens

<a id="material"></a>
Johnny’s offers Foeniculum vulgare Bronze seed for microgreens.[^johnny-bronze-fennel-micro]

<a id="maturity"></a>
The Bronze microgreen product lists 16–25 days from sowing to harvest.[^johnny-bronze-fennel-micro]

This crop is defined by harvest stage. It does not inherit the [mature bulb-fennel route](bulb-fennel.md). Retain the actual seed label, treatment status and lot; a sales title alone does not establish lot-level suitability or pathogen testing.

| Decision | Maintained guidance |
| --- | --- |
| Material | Bronze microgreen seed for the initial route; study Aganarpo remains separate |
| System | [Draining substrate tray](../systems/indoor-microgreen-trays.md) |
| Fill / sow | [Medium depth](../procedures/grow-fennel-microgreens.md#medium-depth); [surface spacing](../procedures/grow-fennel-microgreens.md#spacing) |
| Environment | [Generic medium-temperature stages](../procedures/grow-fennel-microgreens.md#temperature); [air range](../procedures/grow-fennel-microgreens.md#air); light intensity unresolved |
| Care | [Water](../procedures/grow-fennel-microgreens.md#water); [medium-dependent feed decision](../procedures/grow-fennel-microgreens.md#feed) |
| Harvest | [Leaf stage and cutting](../procedures/grow-fennel-microgreens.md#cut); supplier interval above is an estimate |
| Trouble / handling | [Water, hygiene and discard decisions](../guides/microgreen-water-and-handling.md) |

[Grow the tray crop](../procedures/grow-fennel-microgreens.md) · [Zagreb floating experiment](../guides/fennel-microgreens-floating-evidence.md) · [Sources](../sources/fennel-microgreens-research.md).

This initial route combines generic supplier tray instructions with labeled fennel seed; it is not an independently tested Bronze protocol. Exact light/feed control, named regional performance, validated storage, aquaponics and aeroponics remain open. Floating-study timing ambiguity does not determine this substrate crop’s harvest date.


[^johnny-bronze-fennel-micro]: [Johnny’s Selected Seeds — Bronze Fennel Organic Microgreen Seed, 784MG](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/fennel-bronze-organic-microgreen-seed-784MG.html).
