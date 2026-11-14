---
type: Procedure
title: Care for lima beans and investigate failed pod production
description: Root-zone moisture, weed control and preliminary flower/pod checks.
status: draft
sources:
- id: uh-beans
  title: Richard Ebesu — Home Garden Beans, HGV-8, May 2004
  resource: https://www.ctahr.hawaii.edu/oc/freepubs/pdf/HGV-8.pdf
- id: il-beans
  title: 'University of Illinois Extension — Beans: Hort Answers, undated'
  resource: https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9
- id: usu-borer
  title: Utah State University — Lima Bean Pod Borer, undated
  resource: https://extension.usu.edu/planthealth/ipm/notes_ag/veg-lima-bean-pod-borer
- id: umn-beans
  title: Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Maintain available soil moisture without waterlogging; direct irrigation to soil rather
      than foliage where possible.
    applicability:
      conditions: Hawaiian bean guidance including lima; monitoring-based care, not a fixed volume.
    evidence:
    - source_id: uh-beans
      relation: supports
      locator: PDF p.2, Irrigation
  - id: weed
    kind: recommendation
    statement: Use shallow weed cultivation and avoid deep work close to bean stems.
    applicability:
      conditions: Mixed common/lima-bean guidance.
    evidence:
    - source_id: il-beans
      relation: supports
      locator: Culture; Additional Notes
  - id: borer
    kind: descriptive
    statement: USU describes lima bean pod-borer larvae feeding inside pods and on buds or flowers, with
      damaged pods sometimes dropping.
    applicability:
      conditions: Western-US legume pest; symptoms do not alone identify Etiella zinckenella.
    evidence:
    - source_id: usu-borer
      relation: supports
      locator: Symptoms; Biology
  - id: heat
    kind: descriptive
    statement: Hot days and nights can cause bean flowers to abort.
    applicability:
      conditions: Mixed-bean guidance; possible cause, not a diagnosis of every failed lima pod set.
    evidence:
    - source_id: umn-beans
      relation: supports
      locator: Disorders
  relations:
  - predicate: applies_to
    target: /crops/lima-bean.md
---

# Care for lima beans and investigate failed pod production

Use the chosen planting route, actual cultivar habit and soil-based nutrition plan. This care sequence combines regional advice editorially; no single field trial of the sequence is implied.

<a id="water"></a>
Maintain available soil moisture without waterlogging; direct irrigation to soil rather than foliage where possible.[^uh-beans]

<a id="weed"></a>
Use shallow weed cultivation and avoid deep work close to bean stems.[^il-beans]

<a id="borer"></a>
USU describes lima bean pod-borer larvae feeding inside pods and on buds or flowers, with damaged pods sometimes dropping.[^usu-borer]

<a id="heat"></a>
Hot days and nights can cause bean flowers to abort.[^umn-beans]

Editorial investigation: distinguish no flowers, flowers that fall without pods, and pods that formed but are damaged. Record weather and root-zone moisture at each stage. For damaged pods, inspect a sample for feeding, larvae and internal debris, keeping it separate from the harvest. For flower loss, compare the timing with heat and moisture stress; it does not establish a fertilizer deficiency.

Correct observed moisture or drainage problems within the supported care guidance and inspect subsequent flowers and pods. Persistent damage, unexplained lesions or larvae require local identification before treatment. The USU page's browser title says Pea Weevil despite its lima-borer heading, and its final pesticide sentence mentions aphids; those mismatched elements are not adopted as control advice. No pesticide schedule or guaranteed recovery is supplied.

[Planting](plant-lima-bean.md) · [Hawaiʻi branch](../guides/lima-bean-hawaii.md) · [Harvest](harvest-lima-beans.md) · [Crop](../crops/lima-bean.md).


[^uh-beans]: [Richard Ebesu — Home Garden Beans, HGV-8, May 2004](https://www.ctahr.hawaii.edu/oc/freepubs/pdf/HGV-8.pdf).
[^il-beans]: [University of Illinois Extension — Beans: Hort Answers, undated](https://web.extension.illinois.edu/hortanswers/plantdetail.cfm?PlantID=287&PlantTypeID=9).
[^usu-borer]: [Utah State University — Lima Bean Pod Borer, undated](https://extension.usu.edu/planthealth/ipm/notes_ag/veg-lima-bean-pod-borer).
[^umn-beans]: [Marissa Schuh and Jill MacKenzie — Growing beans in home gardens, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-beans).
