---
type: Procedure
title: Lift root parsley
description: Physical lifting at a chosen root size with damage inspection.
status: draft
sources:
- id: johnny-root-parsley
  title: Johnny’s Selected Seeds — Root Parsley Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/herbs/parsley/root-parsley-key-growing-information.html
- id: poland-parsley-2025
  title: Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej
    i naciowej (September 2025)
  resource: https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lift
    kind: recommendation
    statement: When roots reach the desired size, loosen the soil with a spading fork and lift the roots.
    applicability:
      conditions: Fresh-root harvest; size is grower-selected, not a promised maturity interval.
    evidence:
    - source_id: johnny-root-parsley
      relation: supports
      locator: HARVEST
  - id: storage-selection
    kind: recommendation
    statement: For storage, select developed roots before they become overgrown and spongy; harvest in
      rain-free weather without bruising.
    applicability:
      conditions: Polish root-parsley storage guidance, September 2025; not leaf parsley or a validated
        household storage trial.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Section 7.1, printed page 52, maturity and harvest paragraphs
  - id: storage-sort
    kind: recommendation
    statement: At hand harvest, exclude diseased, damaged and rotten roots from the storage lot, then
      cool promptly and protect against wilting.
    applicability:
      conditions: Polish root-parsley storage guidance, September 2025; not leaf parsley or a validated
        household storage trial.
    evidence:
    - source_id: poland-parsley-2025
      relation: supports
      locator: Section 7.1, printed page 52, selection and cooling paragraphs
  relations:
  - predicate: applies_to
    target: /crops/root-parsley.md
---

# Lift root parsley

Use labeled cultivated root parsley, a spading fork and a collection container. Sample a plant to assess whether its root size suits the intended fresh use.

<a id="lift"></a>
When roots reach the desired size, loosen the soil with a spading fork and lift the roots.[^johnny-root-parsley]

Inspect lifted roots for branching, scars, tunnels and decay, and record size and condition with the sowing date. Use the [root-defect checks](care-for-root-parsley.md) to inform the remaining crop or next planting. Do not classify unexplained damage as harmless from this page alone.

For a storage lot, also apply the following Polish selection guidance.

<a id="storage-selection"></a>
For storage, select developed roots before they become overgrown and spongy; harvest in rain-free weather without bruising.[^poland-parsley-2025]

<a id="storage-sort"></a>
At hand harvest, exclude diseased, damaged and rotten roots from the storage lot, then cool promptly and protect against wilting.[^poland-parsley-2025]

See the [storage evidence and transfer limits](../guides/root-parsley-storage-evidence.md). Trimming, washing and packaging for a household setup remain unresolved; this lifting procedure does not establish storage performance. No overwintering, yield or leaf-stripping effect is established here. [Crop card](../crops/root-parsley.md).


[^johnny-root-parsley]: [Johnny’s Selected Seeds — Root Parsley Key Growing Information](https://www.johnnyseeds.com/growers-library/herbs/parsley/root-parsley-key-growing-information.html).

[^poland-parsley-2025]: [Skubij-led author team, IO-PIB / PIORiN — Metodyka integrowanej produkcji pietruszki korzeniowej i naciowej (September 2025)](https://www.gov.pl/attachment/a418d107-96f6-45a0-a043-c9457d06eab3).
