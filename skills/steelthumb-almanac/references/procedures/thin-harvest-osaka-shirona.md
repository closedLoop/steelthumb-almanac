---
type: Procedure
title: Thin and select Osaka shirona for harvest
description: Thinning, maturity selection and whole-plant lifting for identified Osaka shirona
  in soil.
status: draft
sources:
- id: hattori-shirona
  title: Kazuo and Aiko Hattori — 大阪シロナの栽培, Banraisha
  resource: https://www.banraisha.co.jp/saien/yasai/02/shirona/index.html
- id: hanahiroba-shirona
  title: 高井尽 / Hanahiroba Online — しろ菜の特徴と育て方
  resource: https://naegibu.com/qrc/tanez181/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: thin
    kind: recommendation
    statement: The Hattoris advise thinning broadcast Osaka shirona to 5 cm spacing when true
      leaves start appearing.
    applicability:
      conditions: Existing soil bed; not tray microgreens.
    evidence:
    - source_id: hattori-shirona
      relation: supports
      locator: Broadcast sowing and thinning paragraph
  - id: harvest
    kind: recommendation
    statement: The Hattoris give 5–6 true leaves and about 25 cm height as the harvest stage,
      taking the larger plants first as thinning harvests.
    applicability:
      conditions: Japanese home-garden guidance; not repeated leaf stripping or a guaranteed
        interval.
    evidence:
    - source_id: hattori-shirona
      relation: supports
      locator: Final harvest paragraph
  - id: lift
    kind: recommendation
    statement: Hanahiroba advises pulling shirona with its roots, then cutting off the roots.
    applicability:
      conditions: The retailer explicitly describes non-heading Osaka shirona with close spacing;
        not repeated leaf picking.
    evidence:
    - source_id: hanahiroba-shirona
      relation: supports
      locator: その他豆知識
  relations:
  - predicate: applies_to
    target: /crops/osaka-shirona.md
---

# Thin and select Osaka shirona for harvest

Use on an established, identified [Osaka shirona](../crops/osaka-shirona.md) soil bed. Have the seed selection record, a ruler, a clean cutting tool, a harvest container and a way to distinguish true leaves from seed leaves. This task does not supply missing sowing or feeding instructions.

<a id="thin"></a>
## Thin seedlings

The Hattoris advise thinning a broadcast stand to **5 cm spacing when true leaves begin appearing**.[^hattori-shirona] Mark which seedlings will remain before removing excess plants. If true leaves or separate plants cannot be distinguished, seek local guidance before thinning. No tray stocking rate is inferred from this distance.

<a id="harvest"></a>
## Select plants at the harvest stage

Their harvest cue is **5–6 true leaves and approximately 25 cm height**, taking larger plants first in thinning harvests.[^hattori-shirona] Inspect both cues rather than applying a fixed number of days. This is selection of plants, not an allowance for repeated stripping of leaves from every plant.

<a id="lift"></a>
## Lift selected plants

Hanahiroba describes non-heading Osaka shirona in a close-spaced soil stand and advises pulling plants with their roots, then cutting off the roots.[^hanahiroba-shirona] Use that whole-plant method for selected plants. Keep the cut greens in the harvest container and follow the [food handling task](prepare-osaka-shirona.md).

This combines the Hattoris' stage selection with a separate retailer's physical method; it is not a jointly tested protocol or proof of seed-lot equivalence. If lifting selected plants also moves retained neighbors, pause and obtain advice for separating the roots without disturbing the remaining stand. No root-loosening technique or repeated leaf-harvest allowance is established here.

## Follow-up

Record spacing and the size of retained plants. If the stand is uneven, use the [emergence and growth review](../guides/osaka-shirona-emergence.md) before deciding that fertilizer is the cause. Do not remove all smaller plants solely because another seed lot behaved differently in a trial. Recheck the remaining stand after a change and retain failures in your own garden record.

See the [care guide](../guides/osaka-shirona-care.md) for light, water and protected-crop boundaries. Continued feeding and preservation remain incomplete; these harvest decisions do not establish a full growing route.

[^hattori-shirona]: [Kazuo and Aiko Hattori — 大阪シロナの栽培, Banraisha](https://www.banraisha.co.jp/saien/yasai/02/shirona/index.html).

[^hanahiroba-shirona]: [高井尽 / Hanahiroba Online — しろ菜の特徴と育て方](https://naegibu.com/qrc/tanez181/).
