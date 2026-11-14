---
type: Procedure
title: Care for camelina and investigate patchy decline
description: Establishment and winter observations with a stem-health diagnostic route.
status: draft
sources:
- id: wi-camelina
  title: University of Wisconsin Extension — Winter Camelina
  resource: https://cropsandsoils.extension.wisc.edu/winter-camelina/
- id: nrcs-camelina
  title: Richard A. Fleenor — Plant Guide for Camelina, USDA NRCS, September 2011; Montana-hosted original
  resource: https://agresearch.montana.edu/wtarc/producerinfo/agronomy-nutrient-management/Camelina/NRCSPlantGuide.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: winter-stage
    kind: descriptive
    statement: Wisconsin describes autumn rosettes followed by winter dormancy and reports some winterkill
      without snow cover.
    applicability:
      conditions: Winter camelina in the Upper Midwest; no guaranteed survival temperature.
    evidence:
    - source_id: wi-camelina
      relation: supports
      locator: Production, seedling paragraph
  - id: weed-site
    kind: recommendation
    statement: NRCS recommends selecting fields with low prior weed pressure for camelina.
    applicability:
      conditions: Historical agronomy; current chemical permissions are not inferred.
    evidence:
    - source_id: nrcs-camelina
      relation: supports
      locator: PDF page 2, Establishment
  - id: stem-decline
    kind: descriptive
    statement: NRCS describes Sclerotinia stem rot as weakening camelina stems, with lodging and early
      ripening.
    applicability:
      conditions: Symptom association; lodging or early colour alone does not identify disease.
    evidence:
    - source_id: nrcs-camelina
      relation: supports
      locator: PDF page 3, Pests and Potential Problems
  relations:
  - predicate: applies_to
    target: /crops/camelina.md
---

# Care for camelina and investigate patchy decline

<a id="winter-stage"></a>
Wisconsin describes autumn rosettes followed by winter dormancy and reports some winterkill without snow cover.[^wi-camelina]

<a id="weed-site"></a>
NRCS recommends selecting fields with low prior weed pressure for camelina.[^nrcs-camelina]

<a id="stem-decline"></a>
NRCS describes Sclerotinia stem rot as weakening camelina stems, with lodging and early ripening.[^nrcs-camelina]

Editorial observations: map emergence before winter, record seedbed moisture and residue, and compare spring regrowth with those original patches. Missing plants after winter differ from stations that never emerged. Review snow exposure and local weather, but do not assign winterkill from a bare patch alone. Inspect roots and crowns and seek local assessment if the cause remains uncertain.

For lodged or prematurely coloured plants, compare stems and pods with upright plants elsewhere in the bed. Record whether tissue damage accompanies lodging and whether a weather event preceded it. Obtain plant-health diagnosis before treatment and track subsequent new symptoms. A normal maturity cue and disease-associated early ripening must be separated before deciding to harvest.

Resolve nutrient and water interventions from local evidence. The spring dryland literature's fertilizer amounts do not automatically apply to an overwintered garden plot. Current disease management and lot-specific winter survival remain open. Keep crop and seed-lot records for the [harvest plan](plan-camelina-harvest.md). [Crop hub](../crops/camelina.md).


[^wi-camelina]: [University of Wisconsin Extension — Winter Camelina](https://cropsandsoils.extension.wisc.edu/winter-camelina/).
[^nrcs-camelina]: [Richard A. Fleenor — Plant Guide for Camelina, USDA NRCS, September 2011; Montana-hosted original](https://agresearch.montana.edu/wtarc/producerinfo/agronomy-nutrient-management/Camelina/NRCSPlantGuide.pdf).
