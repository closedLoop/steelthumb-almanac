---
type: Procedure
title: Care for guar and investigate leaf damage
description: Root-zone observation and leaf-lesion referral with a retained support uncertainty.
status: draft
sources:
- id: prosea-guar
  title: L. J. Wong and C. Parmar — Cyamopsis tetragonoloba, PROSEA; Pl@ntUse hosted monograph
  resource: https://plantuse.plantnet.org/en/Cyamopsis_tetragonoloba_(PROSEA)
- id: tnau-guar
  title: TNAU — Clusterbeans, updated December 2022
  resource: https://agritech.tnau.ac.in/horticulture/horti_vegetables_clusterbeans.html
- id: uf-guar
  title: Craig Frey and colleagues, UF/IFAS — Chapter 11, Legume Production
  resource: https://ask.ifas.ufl.edu/publication/CV125
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage
    kind: descriptive
    statement: Guar does not tolerate waterlogging.
    applicability:
      conditions: Soil-grown guar; not evidence for a soilless oxygen setting.
    evidence:
    - source_id: prosea-guar
      relation: supports
      locator: Ecology
  - id: water-start
    kind: recommendation
    statement: TNAU advises irrigation immediately after sowing.
    applicability:
      conditions: Tamil Nadu branch; subsequent water volume must reflect site conditions.
    evidence:
    - source_id: tnau-guar
      relation: supports
      locator: Irrigation
  - id: leaf-lesions
    kind: descriptive
    statement: PROSEA describes bacterial-blight lesions beginning as transparent oily spots and becoming
      brown, angular dead areas.
    applicability:
      conditions: Historical symptom description, not a diagnosis from appearance alone.
    evidence:
    - source_id: prosea-guar
      relation: supports
      locator: Diseases and pests
  relations:
  - predicate: applies_to
    target: /crops/guar.md
---

# Care for guar and investigate leaf damage

<a id="drainage"></a>
Guar does not tolerate waterlogging.[^prosea-guar]

<a id="water-start"></a>
TNAU advises irrigation immediately after sowing.[^tnau-guar]

<a id="leaf-lesions"></a>
PROSEA describes bacterial-blight lesions beginning as transparent oily spots and becoming brown, angular dead areas.[^prosea-guar]

Editorial care sequence: inspect moisture after watering or rain, check whether drainage is functioning and record weed competition and plant development. Resolve local watering and feeding with the soil assessment and crop stage. TNAU's subsequent weekly interval is regional field advice; this collection does not transplant it into pots or another climate.

For leaf spots, compare surfaces and lesion edges on affected and healthy plants; record weather, planting-stock source and whether young plants collapse. Distinguish lesions from uniform aging or root-zone decline. Seek local plant-health diagnosis before treatment, retain photographs, and track new lesions after any recommended action. Neither a symptom match nor an old cultivar resistance label proves the cause or effective control.

## Support decision

UF/IFAS Table 6 marks guar as needing trellising; PROSEA describes erect bushy plants.[^uf-guar][^prosea-guar] These observations do not establish one universal support requirement. Confirm actual cultivar habit, expected height, wind exposure and support instructions with the supplier. Do not classify guar as a climbing vine solely from the table. Current pest treatments and a cultivar-specific support design remain open.

[Planting](plant-guar.md) · [Harvest](harvest-guar-pods.md) · [Crop hub](../crops/guar.md).


[^prosea-guar]: [L. J. Wong and C. Parmar — Cyamopsis tetragonoloba, PROSEA; Pl@ntUse hosted monograph](https://plantuse.plantnet.org/en/Cyamopsis_tetragonoloba_(PROSEA)).
[^tnau-guar]: [TNAU — Clusterbeans, updated December 2022](https://agritech.tnau.ac.in/horticulture/horti_vegetables_clusterbeans.html).

[^uf-guar]: [Craig Frey and colleagues, UF/IFAS — Chapter 11, Legume Production](https://ask.ifas.ufl.edu/publication/CV125), Table 6.
