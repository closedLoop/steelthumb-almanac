---
type: Cultivar
title: Runner bean Moonlight
description: Named runner/French hybrid; supplier pollination claims remain attributed.
status: draft
sources:
- id: rhs-runner
  title: RHS Advice Team — How to grow runner beans
  resource: https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own
- id: rhs-moonlight
  title: RHS — Phaseolus coccineus Moonlight
  resource: https://www.rhs.org.uk/plants/295018/phaseolus-coccineus-moonlight/details
- id: tm-moonlight
  title: Thompson & Morgan — Runner Bean Moonlight seeds
  resource: https://www.thompson-morgan.com/p/runner-bean-moonlight-seeds/4905TM
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: parentage
    kind: descriptive
    statement: RHS describes Moonlight as a runner/French bean cross.
    applicability:
      conditions: Named Moonlight selection; not every runner bean.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Choosing What To Grow; Recommended Varieties, Moonlight
  - id: flowers
    kind: descriptive
    statement: Moonlight is a twining climber with white flowers and long, smooth pods.
    applicability:
      conditions: RHS named cultivar description.
    evidence:
    - source_id: rhs-moonlight
      relation: supports
      locator: Opening plant description
  - id: set
    kind: descriptive
    statement: Thompson & Morgan describes Moonlight plants as predominantly self-setting.
    applicability:
      conditions: Supplier description, not independently tested performance or a guarantee.
    evidence:
    - source_id: tm-moonlight
      relation: supports
      locator: Description, opening sentence
  relations:
  - predicate: cultivar_of
    target: /crops/runner-bean.md
---

# Runner bean Moonlight

<a id="parentage"></a>
RHS describes Moonlight as a runner/French bean cross.[^rhs-runner]

<a id="flowers"></a>
Moonlight is a twining climber with white flowers and long, smooth pods.[^rhs-moonlight]

<a id="set"></a>
Thompson & Morgan describes Moonlight plants as predominantly self-setting.[^tm-moonlight]

Retain the actual seed label. This [runner-bean crop](../crops/runner-bean.md) relationship is a practical crop grouping, not a claim of pure Phaseolus coccineus ancestry. The supplier's crop guarantee and comparative weather-performance language are not adopted as established outcomes.

Use [UK establishment](../procedures/plant-runner-bean-uk.md), [care](../procedures/care-for-runner-bean.md) and [pod harvest](../procedures/harvest-runner-bean-pods.md) as general crop guidance, with the actual packet taking precedence for its specific route. This connection is an editorial application, not a trial of the combined instructions. Supplier indoor germination temperature, spacing and acclimation directions were read but are not blended into the RHS direct-sowing route. The RHS ornamental “time to maturity” field does not establish days from seed to edible pods.

Current regional stock, sowing-to-harvest timing and pollination performance under greenhouse or soilless conditions remain unresolved; inspect local supplier and trial evidence before relying on self-setting as a controlled-system design assumption. [Source notes](../sources/runner-bean-research.md).


[^rhs-runner]: [RHS Advice Team — How to grow runner beans](https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own).
[^rhs-moonlight]: [RHS — Phaseolus coccineus Moonlight](https://www.rhs.org.uk/plants/295018/phaseolus-coccineus-moonlight/details).
[^tm-moonlight]: [Thompson & Morgan — Runner Bean Moonlight seeds](https://www.thompson-morgan.com/p/runner-bean-moonlight-seeds/4905TM).
