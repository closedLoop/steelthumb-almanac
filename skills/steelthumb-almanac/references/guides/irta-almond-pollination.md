---
type: Guide
title: Choose pollen arrangements for IRTA almonds
description: Resolve named cultivar compatibility before applying general almond advice.
status: draft
sources:
- id: irta2009
  title: Vargas, Romero, Clavé, Alegre and Miarnau — Variedades de almendro IRTA; manuscript June 2009
  resource: https://repositori.irta.cat/bitstream/handle/20.500.12327/4267/Vargas_2009.pdf?isAllowed=y&sequence=1
- id: irta-overview
  title: IRTA Transfer — Almond varieties
  resource: https://transferencia.irta.cat/en/serveis/almond-varieties/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: incompatible-pair
    kind: descriptive
    statement: Tarraco and Masbovera share an incompatibility genotype and cannot pollinate each other.
    applicability:
      conditions: Named pair; genetic compatibility is distinct from local bloom overlap.
    evidence:
    - source_id: irta2009
      relation: supports
      locator: Printed page 4, Table 3 genotype footnote
  - id: overview-conflict
    kind: descriptive
    statement: IRTA’s general webpage groups Tarraco with self-fertile releases, conflicting with its
      cultivar-specific report.
    applicability:
      conditions: The technical report explicitly classifies Tarraco as self-incompatible.
    evidence:
    - source_id: irta-overview
      relation: supports
      locator: Almond varieties, introductory release description
    - source_id: irta2009
      relation: supports
      locator: Printed pages 3–4, pollination prose and Table 3
---

# Choose pollen arrangements for IRTA almonds

<a id="incompatible-pair"></a>
Tarraco and Masbovera share an incompatibility genotype and cannot pollinate each other.[^irta2009]

<a id="overview-conflict"></a>
IRTA’s general webpage groups Tarraco with self-fertile releases, conflicting with its cultivar-specific report.[^irta-overview]

## Apply the cultivar-specific evidence

Editorial decision: treat [Tarraco](../cultivars/tarraco-almond.md) as requiring a compatible pollen source. Obtain a nursery or local orchard plan documenting both genetic compatibility and actual flowering overlap. [Marinada](../cultivars/marinada-almond.md) is a candidate to investigate locally; the technical report discusses their combined planting. Do not infer that any second almond, or another Tarraco, solves the requirement.

[Vairo](../cultivars/vairo-almond.md) and Marinada have self-fertility evidence, but local bloom conditions and pollen transfer still require attention. Do not translate bagged-branch results into guaranteed unassisted production in a greenhouse. For an orchard with flowers but little set, record labels, flowering overlap, weather and insect activity; compare these with the chosen arrangement and seek a local assessment before replacing a tree. Observe the next flowering/set period after a justified change.

The report's local flowering comparisons are not calendars for Cyprus, Poland or other regions. No planting proportion, hive stocking rate or pollinator spacing is supplied. These remain decisions for region-specific production evidence. [Crop navigation](../crops/almond.md) · [Source scope](../sources/irta-almond-research.md).


[^irta2009]: [Vargas, Romero, Clavé, Alegre and Miarnau — Variedades de almendro IRTA; manuscript June 2009](https://repositori.irta.cat/bitstream/handle/20.500.12327/4267/Vargas_2009.pdf?isAllowed=y&sequence=1).
[^irta-overview]: [IRTA Transfer — Almond varieties](https://transferencia.irta.cat/en/serveis/almond-varieties/).
