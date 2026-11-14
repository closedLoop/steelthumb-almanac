---
type: Procedure
title: Harvest pomegranates
description: Recognize cultivar-dependent ripeness and clip fruit without tearing it from the tree.
status: draft
sources:
- id: scc-pomegranate
  title: UC Santa Clara — Picking Pomegranates Properly
  resource: https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/all-gardening-tips
- id: napa-pomegranate
  title: Susanne von Rosenberg — Pomegranates, UC Napa (2021)
  resource: https://ucanr.edu/blog/napa-master-gardener-column/article/pomegranates
- id: alata-pom
  title: Nesrin Karataş — Nar Yetiştiriciliği, Alata (Mersin, 2022)
  resource: https://arastirma.tarimorman.gov.tr/alata/Belgeler/brosurler/brosur2022/NarYeti%C5%9Ftiricili%C4%9Fi-NesrinKARATA%C5%9E.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ripe
    kind: descriptive
    statement: Pomegranates do not continue ripening after picking.
    applicability:
      conditions: Home fruit harvest; not a storage-life claim.
    evidence:
    - source_id: scc-pomegranate
      relation: supports
      locator: Picking Pomegranates Properly
    - source_id: alata-pom
      relation: supports
      locator: PDF p.2, Hasat ve Pazara Hazırlama
  - id: clues
    kind: recommendation
    statement: Look for deepening cultivar-appropriate color, a metallic tapping sound and skin that scratches
      under gentle pressure.
    applicability:
      conditions: Combined readiness clues, not a single universal color threshold.
    evidence:
    - source_id: scc-pomegranate
      relation: supports
      locator: Picking Pomegranates Properly
  - id: color
    kind: descriptive
    statement: Mature skin color varies among cultivars and can be green, yellow, pink or red.
    applicability:
      conditions: Cultivar identity required when interpreting ripeness.
    evidence:
    - source_id: napa-pomegranate
      relation: supports
      locator: Paragraph beginning The fruits’ skin color also varies
  - id: clip
    kind: recommendation
    statement: Clip the stem close to the fruit rather than pulling the fruit from the tree.
    applicability:
      conditions: Physical harvest of mature reachable fruit.
    evidence:
    - source_id: scc-pomegranate
      relation: supports
      locator: Picking Pomegranates Properly
    - source_id: alata-pom
      relation: supports
      locator: PDF p.2, Hasat ve Pazara Hazırlama
  - id: calyx
    kind: recommendation
    statement: In many cultivars, outward-opening calyx tips and dried stamens accompany cultivar-appropriate
      fruit color and size at harvest readiness.
    applicability:
      conditions: Alata Horticultural Research Institute, Türkiye, 2022 regional pomegranate advisory;
        not a global production protocol.
    evidence:
    - source_id: alata-pom
      relation: supports
      locator: PDF p.2, Hasat ve Pazara Hazırlama
  - id: packing
    kind: recommendation
    statement: For packing, arrange fruit in one layer in size-matched compartments without fruit-to-fruit
      contact, with crowns upward or uniformly tilted sideways.
    applicability:
      conditions: Alata Horticultural Research Institute, Türkiye, 2022 regional pomegranate advisory;
        not a global production protocol.
    evidence:
    - source_id: alata-pom
      relation: supports
      locator: PDF p.2, Muhafaza — final paragraph
  relations:
  - predicate: applies_to
    target: /crops/pomegranate.md
---

# Harvest pomegranates

Use an identified fruiting [pomegranate](../crops/pomegranate.md), its cultivar label and suitable pruning snips. Obtain the cultivar's local harvest window as an observation cue, not a fixed maturity guarantee.

<a id="ripe"></a>
Pomegranates do not continue ripening after picking.[^scc-pomegranate]

<a id="clues"></a>
Look for deepening cultivar-appropriate color, a metallic tapping sound and skin that scratches under gentle pressure.[^scc-pomegranate]

<a id="color"></a>
Mature skin color varies among cultivars and can be green, yellow, pink or red.[^napa-pomegranate]

<a id="clip"></a>
Clip the stem close to the fruit rather than pulling the fruit from the tree.[^scc-pomegranate]

Editorial execution: support the fruit while cutting its stem without gouging the rind. Place it gently in a container and record the cultivar, date and readiness cues. If cues disagree or cultivar identity is missing, seek local guidance before stripping the crop. Do not translate advice to avoid overripeness into permission to pick immature fruit for indoor ripening.

Watch remaining fruit after late rain or changes in irrigation; [the care guide](../guides/pomegranate-ground-care.md) owns the splitting investigation. Keep split or decaying fruit separate for assessment. Storage duration, food preparation and preservation are not established by this picking procedure. [Inspected sources](../sources/pomegranate-research.md); no harvest result is fabricated.


[^scc-pomegranate]: [UC Santa Clara — Picking Pomegranates Properly](https://www.ucanr.edu/site/uc-master-gardeners-santa-clara-county/all-gardening-tips).
[^napa-pomegranate]: [Susanne von Rosenberg — Pomegranates, UC Napa (2021)](https://ucanr.edu/blog/napa-master-gardener-column/article/pomegranates).

## Turkish harvest additions

<a id="calyx"></a>
In many cultivars, outward-opening calyx tips and dried stamens accompany cultivar-appropriate fruit color and size at harvest readiness.[^alata-pom]

These are supplementary cues, not proof from any one sign or a cultivar-independent date. Alata also supports picking ripe fruit and clipping the stem short, as recorded in the existing claims above.[^alata-pom]

<a id="packing"></a>
For packing, arrange fruit in one layer in size-matched compartments without fruit-to-fruit contact, with crowns upward or uniformly tilted sideways.[^alata-pom]

Editorial handling: use clean containers that fit the harvested fruit and avoid forcing fruit into undersized compartments. Check for rind damage during sorting. This packaging step does not validate cold storage, shelf life or any fungicide treatment. [Turkish source inspection](../sources/pomegranate-turkey-research.md).

[^alata-pom]: [Nesrin Karataş — Nar Yetiştiriciliği, Alata (Mersin, 2022)](https://arastirma.tarimorman.gov.tr/alata/Belgeler/brosurler/brosur2022/NarYeti%C5%9Ftiricili%C4%9Fi-NesrinKARATA%C5%9E.pdf).
