---
type: Cultivar
title: Kpinman (BenGbo-01) gboma
description: Named Benin gboma selection with regional descriptive traits and linked growing decisions.
status: draft
sources:
- id: inrab-gboma-oueme2017
  title: Armel C. G. Mensah, Françoise Assogba Komlan, Hyacinthe Eke, Rémi Agbozo, D. S. Narcisse Aholoukpe
    and Issa Amoussou (2017) — Deux (2) variétés de gboma pour la Vallée de l’Ouémé; INRAB/PAIA-VO
  resource: https://agritheque.chambreagri.bj/ebooks/6-livret_gboma/download/4d546b33
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: name
    kind: descriptive
    statement: The Ouémé Valley leaflet identifies BenGbo-01 as Kpinman.
    applicability:
      conditions: INRAB 2017 Ouémé Valley Benin leaflet; regional named selections, not authentication
        of a current seed lot or worldwide comparative performance.
    evidence:
    - source_id: inrab-gboma-oueme2017
      relation: supports
      locator: Printed p. 3, variety table, Synonyme row
  - id: traits
    kind: descriptive
    statement: The leaflet describes BenGbo-01 as having large dark-green leaves and early fruiting.
    applicability:
      conditions: INRAB 2017 Ouémé Valley Benin leaflet; regional named selections, not authentication
        of a current seed lot or worldwide comparative performance.
    evidence:
    - source_id: inrab-gboma-oueme2017
      relation: supports
      locator: Printed p. 4, Critères d’appréciation table
  relations:
  - predicate: cultivar_of
    target: /crops/gboma-eggplant.md
---

# Kpinman (BenGbo-01) gboma

<a id="name"></a>
The Ouémé Valley leaflet identifies BenGbo-01 as Kpinman.[^inrab-gboma-oueme2017]

<a id="traits"></a>
The leaflet describes BenGbo-01 as having large dark-green leaves and early fruiting.[^inrab-gboma-oueme2017]

A named selection of [gboma eggplant](../crops/gboma-eggplant.md). Keep seed supplier, lot and intended leafy harvest recorded; leaf appearance alone does not authenticate a variety. Fruiting earliness is qualitative and does not provide a sowing-to-leaf-harvest interval.

| Decision | Reference / unresolved input |
| --- | --- |
| Local timing | [Ouémé lowland cue](../guides/gboma-establishment.md#oueme-water) |
| Nursery | [INRAB regional sowing](../procedures/start-gboma-benin-nursery.md); confirm applicability to stock and nursery |
| Field care | [Benin maintenance and fertility evidence](../procedures/tend-gboma-benin.md) |
| Leaf harvest | [Separate picking/cutting methods](../procedures/harvest-gboma-leafy-shoots.md); select locally appropriate method |
| Containers / protected systems | No cultivar-specific operational route established |

These linked sources were not tested together as one cultivar package. Hardening, planting depth, local soil/product matching and post-cut water management remain open. Track regrowth and moisture when investigating failed recovery; seek local diagnosis for unexplained collapse. No yield advantage, resistance or guaranteed cut count is claimed. [Source review](../sources/gboma-research.md).


[^inrab-gboma-oueme2017]: [Armel C. G. Mensah, Françoise Assogba Komlan, Hyacinthe Eke, Rémi Agbozo, D. S. Narcisse Aholoukpe and Issa Amoussou (2017) — Deux (2) variétés de gboma pour la Vallée de l’Ouémé; INRAB/PAIA-VO](https://agritheque.chambreagri.bj/ebooks/6-livret_gboma/download/4d546b33).
