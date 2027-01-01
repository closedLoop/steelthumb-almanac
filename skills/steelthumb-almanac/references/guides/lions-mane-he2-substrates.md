---
type: Guide
title: Interpret the He-2 lion’s mane substrate study
description: Separate culture stages and a documented supplement comparison from unresolved block-production
  inputs.
status: draft
sources:
- id: nguyen-he2-2018
  title: Nguyen Thi Bich Thuy et al. — Identification of Optimal Culture Conditions for Mycelial Growth
    and Cultivation of Monkey Head Mushrooms; Vietnam Journal of Agricultural Sciences 1(2), 117–126 (2018),
    DOI 10.31817/vjas.2018.1.2.01
  resource: https://eng.vjas.vn/index.php/vjas/article/download/24/14/64
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: strain
    kind: descriptive
    statement: The study used Hericium erinaceus He-2 supplied by the NN08 project.
    applicability:
      conditions: He-2 study in Nguyen Thi Bich Thuy et al. (2018); treatment comparison, not a universal
        substrate optimum or a complete home block-production protocol.
    evidence:
    - source_id: nguyen-he2-2018
      relation: supports
      locator: Page 118, Mushroom strain; page 125, Acknowledgements
  - id: stages
    kind: descriptive
    statement: The study tested mother-spawn media separately from cultivation substrates.
    applicability:
      conditions: He-2 study in Nguyen Thi Bich Thuy et al. (2018); treatment comparison, not a universal
        substrate optimum or a complete home block-production protocol.
    evidence:
    - source_id: nguyen-he2-2018
      relation: supports
      locator: Page 119, Experiments 4 and 5
  - id: comparison
    kind: descriptive
    statement: Experiment 5 exchanged rice bran for wheat bran while holding sawdust, corn powder and
      calcium carbonate proportions constant.
    applicability:
      conditions: He-2 study in Nguyen Thi Bich Thuy et al. (2018); treatment comparison, not a universal
        substrate optimum or a complete home block-production protocol.
    evidence:
    - source_id: nguyen-he2-2018
      relation: supports
      locator: Page 119, Experiment 5, Treatments I–V
  - id: selected
    kind: descriptive
    statement: The authors selected Treatment I, containing rice bran but no wheat bran, as their preferred
      cultivation mixture.
    applicability:
      conditions: He-2 study in Nguyen Thi Bich Thuy et al. (2018); treatment comparison, not a universal
        substrate optimum or a complete home block-production protocol.
    evidence:
    - source_id: nguyen-he2-2018
      relation: supports
      locator: Page 119, Treatment I; page 125, Figure 9, results and Conclusions
---

# Interpret the He-2 lion’s mane substrate study

Use this guide when choosing whether to buy colonized blocks or develop a substrate-production method for [lion’s mane](../crops/lions-mane.md). It evaluates what one original cultivation study supports; it is not a recipe to execute.

## Keep identity and stages together

<a id="strain"></a>The study used Hericium erinaceus He-2 supplied by the NN08 project.[^nguyen-he2-2018]

<a id="stages"></a>The study tested mother-spawn media separately from cultivation substrates.[^nguyen-he2-2018]

The study’s agar-medium growth experiments are another separate stage. An agar growth optimum does not establish fruiting-room temperature, block pH or a fruiting yield. He-2 is not identified as Mycelia M9514 or as the North Spore kit culture. Use the [environmental monitoring task](../procedures/check-lions-mane-fruiting-environment.md) with its own culture and stage boundaries.

## What the supplement comparison supports

<a id="comparison"></a>Experiment 5 exchanged rice bran for wheat bran while holding sawdust, corn powder and calcium carbonate proportions constant.[^nguyen-he2-2018]

<a id="selected"></a>The authors selected Treatment I, containing rice bran but no wheat bran, as their preferred cultivation mixture.[^nguyen-he2-2018]

That result supports investigating this combination for He-2 under the study’s conditions. It does not isolate every ingredient’s effect or establish that wheat bran is universally harmful. The trial did not test every wood species, substrate moisture, strain or room environment. The authors’ preference is not a yield forecast for a household block.

## Resolve inputs before producing blocks

The abstract calls the corn ingredient bran, while the methods and conclusion call it powder. Do not silently substitute one for the other. Ask for the actual material specification. The preparation prose also needs clarification on wood identity, lime material, ingredient moisture basis, and the moisture measurement used. Its reported bottle preparation and later bag-surface observations do not give a complete, unambiguous fruiting-container setup. Obtain the inoculum amount, container/filter specification, validated treatment for the actual load and fruiting-environment/harvest protocol before attempting reproduction.

The reported biological-efficiency formula uses mushroom weight divided by substrate weight, without explicitly labeling fresh versus dry basis in that formula. It is therefore not converted here into expected mushrooms per purchased wet block or compared numerically with the M9514 supplier estimate. The paper’s graph and conclusions were inspected, but no yield coefficient is adopted.

For immediate cultivation, the [purchased-block kit task](../procedures/fruit-lions-mane-kit.md) remains a distinct supported starting point. If developing a substrate route, settle the missing inputs with the culture supplier or researchers and use equipment instructions for the actual treatment load. Keep material preparation, colonization, fruiting and harvested output as separate records. If colonization is patchy or material deteriorates, compare preparation and inoculation records before blaming the supplement; obtain an assessment rather than calling the batch successful from a white surface alone. No trial or field outcome is invented by this guide.

[Source inspection](../sources/lions-mane-he2-research.md) · [Indoor-block system](../systems/indoor-mushroom-fruiting-blocks.md).

[^nguyen-he2-2018]: [Nguyen Thi Bich Thuy et al. — Identification of Optimal Culture Conditions for Mycelial Growth and Cultivation of Monkey Head Mushrooms; Vietnam Journal of Agricultural Sciences 1(2), 117–126 (2018), DOI 10.31817/vjas.2018.1.2.01](https://eng.vjas.vn/index.php/vjas/article/download/24/14/64).
