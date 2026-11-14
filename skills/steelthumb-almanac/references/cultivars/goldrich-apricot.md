---
type: Cultivar
title: Goldrich apricot
description: A named apricot requiring explicit pollen-partner planning.
status: draft
sources:
- id: herrera-apricot-2018
  title: Sara Herrera, Jorge Lora, José I. Hormaza, Maria Herrero and Javier Rodrigo — Optimizing Production
    in the New Generation of Apricot Cultivars, Frontiers in Plant Science 9:527 (2018)
  resource: https://doi.org/10.3389/fpls.2018.00527
- id: fps-goldrich
  title: UC Davis Foundation Plant Services — Goldrich cultivar record
  resource: https://fps.ucdavis.edu/treedetails.cfm?v=3434
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: self-incompatible
    kind: descriptive
    statement: Goldrich was classified as self-incompatible in the laboratory pollen-tube study.
    applicability:
      conditions: Herrera et al. 2018, laboratory self-pollination and pollen-tube microscopy; cultivar
        accessions studied, not regional yield performance.
    evidence:
    - source_id: herrera-apricot-2018
      relation: supports
      locator: Table 1, Goldrich row (PDF p. 3); Pollination experiments; Discussion
  relations:
  - predicate: cultivar_of
    target: /crops/apricot.md
---

# Goldrich apricot

<a id="self-incompatible"></a>
Goldrich was classified as self-incompatible in the laboratory pollen-tube study.[^herrera-apricot-2018]

This is a selection of [apricot](../crops/apricot.md). Retain the purchased cultivar/rootstock identity; the finding does not identify an unknown backyard tree. The UC Davis FPS record also flags the selection as not self-compatible, while its historical descriptive paragraph uses partial self-fertility wording and recommends cross-pollination.[^fps-goldrich]

Use the [compatibility guide](../guides/apricot-pollination-compatibility.md) before choosing a pollen donor. A second Goldrich tree or any arbitrarily chosen apricot is not an evidence-backed partner selection. The current collection does not yet provide a locally verified compatible pair and bloom calendar.

Generic [bare-root planting](../procedures/plant-bare-root-apricot.md) and [harvest](../procedures/harvest-apricots.md) may be used with actual stock/site inputs; these are crop-level transfers. No numeric chilling target, yield prediction, maturity date, disease-resistance rating or container suitability is inferred here. [Evidence and limits](../sources/apricot-pollination-research.md).


[^herrera-apricot-2018]: [Sara Herrera, Jorge Lora, José I. Hormaza, Maria Herrero and Javier Rodrigo — Optimizing Production in the New Generation of Apricot Cultivars, Frontiers in Plant Science 9:527 (2018)](https://doi.org/10.3389/fpls.2018.00527).
[^fps-goldrich]: [UC Davis Foundation Plant Services — Goldrich cultivar record](https://fps.ucdavis.edu/treedetails.cfm?v=3434).
