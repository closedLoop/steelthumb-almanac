---
type: Procedure
title: Store chicory roots before forcing
description: A supplier cold-storage branch with humidity, packaging and inspection controls.
status: draft
sources:
- id: johnny-witloof-pdf
  title: Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trim
    kind: recommendation
    statement: Leave at least 1 inch of foliage above the root when trimming for storage; do not wash
      the roots.
    applicability:
      conditions: Johnny’s generic Belgian-endive root-storage branch; harvested living roots for later
        forcing, not edible chicons after harvest.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — STORAGE OF HARVESTED ROOTS, first paragraph
    quantity:
      property: minimum_retained_foliage
      unit: in
      value: 1
      basis: Protect the growing point before root storage.
  - id: humidity
    kind: recommendation
    statement: Maintain 96–98% relative humidity during cold root storage.
    applicability:
      conditions: Johnny’s generic Belgian-endive root-storage branch; harvested living roots for later
        forcing, not edible chicons after harvest.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — STORAGE OF HARVESTED ROOTS, second paragraph
    quantity:
      property: root_storage_relative_humidity
      unit: '%'
      min: 96
      max: 98
      basis: Root vernalization/storage; not forcing-room humidity.
  - id: pack
    kind: recommendation
    statement: Pack roots in slightly ventilated or woven plastic bags.
    applicability:
      conditions: Johnny’s generic Belgian-endive root-storage branch; harvested living roots for later
        forcing, not edible chicons after harvest.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — STORAGE OF HARVESTED ROOTS, bag paragraph
  - id: monitor
    kind: recommendation
    statement: Inspect roots regularly; sprinkle drying roots with water and increase ventilation if slime
      or mold appears.
    applicability:
      conditions: Johnny’s generic Belgian-endive root-storage branch; harvested living roots for later
        forcing, not edible chicons after harvest.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — STORAGE OF HARVESTED ROOTS, monitoring paragraph
  - id: discard
    kind: recommendation
    statement: Discard roots with noticeable mold.
    applicability:
      conditions: Johnny’s generic Belgian-endive root-storage branch; harvested living roots for later
        forcing, not edible chicons after harvest.
    evidence:
    - source_id: johnny-witloof-pdf
      relation: supports
      locator: Page 2 — STORAGE OF HARVESTED ROOTS, monitoring paragraph
  relations:
  - predicate: applies_to
    target: /crops/chicory-forcing.md
---

# Store chicory roots before forcing

Use labeled forcing-chicory roots selected for the intended cultivar and root condition. Have a cold store with measured temperature/humidity, ventilated bags and batch labels. This is the supplier branch, separate from the RHS sand-in-shed holding method in [root preparation](prepare-chicory-for-forcing.md).

Use the maintained [32°F (0°C), 6–10-week supplier branch](../sources/chicory-forcing-research.md#supplier-cold) for the temperature and planning interval. The PDF’s malformed colder commercial Fahrenheit/Celsius pair is not an alternative setpoint. Measure the storage environment; a refrigerator or shed label alone does not establish that it meets the stated conditions.

<a id="trim"></a>
Leave at least 1 inch of foliage above the root when trimming for storage; do not wash the roots.[^johnny-witloof-pdf]

<a id="humidity"></a>
Maintain 96–98% relative humidity during cold root storage.[^johnny-witloof-pdf]

<a id="pack"></a>
Pack roots in slightly ventilated or woven plastic bags.[^johnny-witloof-pdf]

<a id="monitor"></a>
Inspect roots regularly; sprinkle drying roots with water and increase ventilation if slime or mold appears.[^johnny-witloof-pdf]

<a id="discard"></a>
Discard roots with noticeable mold.[^johnny-witloof-pdf]

## Decide when to force

Record harvest date, cultivar/lot, storage start, measured conditions and any discarded roots. Inspect condition before moving a batch to forcing. Editorial investigation: distinguish drying from visible deterioration and pre-sprouting; compare recent temperature, humidity and ventilation records, apply the supported response above, and check the remaining batch. Ventilation is not a treatment that makes a visibly moldy root acceptable.

The PDF notes that earlier forcing may sometimes work; this procedure does not assign that exception to an untested cultivar. [Bingo](../cultivars/chicory-bingo.md) has an unresolved qualitative “shortly after harvest” description. The planning interval is not a maximum shelf life, guaranteed survival or proof of complete vernalization for every variety. Extended commercial storage and tolerance to temperature excursions need separate evidence.

Use a forcing protocol whose cultivar and conditions have been selected explicitly. The [RHS home-pot route](force-chicory-chicons.md) is a separately scoped option, not validation of every cross-source combination. [Crop hub](../crops/chicory-forcing.md) · [Source review](../sources/chicory-forcing-research.md).


[^johnny-witloof-pdf]: [Johnny’s Selected Seeds — Belgian Endive Production, revision 3 April 2024](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3f3a1c79/assets/information/belgian-endive-production.pdf).
