---
type: Procedure
title: Harvest established udo shoots
description: Young-shoot harvest with retained growth and a disclosed cutting-method adaptation.
status: draft
sources:
- id: komeri-udo
  title: Komeri — ウドのつくり方 (Growing udo)
  resource: https://www.komeri.com/contents/howto/html/04000.html
- id: tajima-udo2018
  title: JA Tajima — 収穫最盛期 豊岡市但東町産「山うど」, 7 March 2018
  resource: https://www.ja-tajima.or.jp/agricultural/report/2018/03/post_695.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: wait
    kind: recommendation
    statement: Do not harvest during the planting year; allow the crown to develop.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 4. 収穫
  - id: stage
    kind: recommendation
    statement: Pick young shoots when they are about 30 cm long from the base.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 4. 収穫
    quantity:
      property: shoot_harvest_length
      unit: cm
      value: 30
      basis: Approximate young-shoot length from the base in the home-garden branch.
  - id: retain
    kind: recommendation
    statement: Leave at least one stem for the following year’s crown growth.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 4. 収穫
    quantity:
      property: minimum_retained_stems
      unit: stem/plant
      value: 1
      basis: Komeri retained-stem instruction; not proof of sustainable maximum removal.
  - id: cut-example
    kind: descriptive
    statement: In the reported Tanto greenhouse crop, the grower cuts each harvested shoot at its base
      with a dedicated blade.
    applicability:
      conditions: JA Tajima 2018 commercial practice; transfer to an outdoor crown is editorial.
    evidence:
    - source_id: tajima-udo2018
      relation: supports
      locator: Matsumoto family harvest paragraph
  relations:
  - predicate: applies_to
    target: /crops/udo.md
---

# Harvest established udo shoots

## Prerequisites

Use identified culinary [udo](../crops/udo.md) in an established planting, with its planting year known, a clean blade and collection container. This task combines Komeri home-garden harvest limits with a cutting action observed in JA Tajima's commercial report; the combined home method has not been field-validated here.

<a id="wait"></a>
Do not harvest during the planting year; allow the crown to develop.[^komeri-udo]

<a id="stage"></a>
Pick young shoots when they are about 30 cm long from the base.[^komeri-udo]

<a id="retain"></a>
Leave at least one stem for the following year’s crown growth.[^komeri-udo]

<a id="cut-example"></a>
In the reported Tanto greenhouse crop, the grower cuts each harvested shoot at its base with a dedicated blade.[^tajima-udo2018]

Before cutting, identify the stem to retain. Editorial adaptation: cut selected shoots individually at their bases, avoiding damage to the crown and retained growth. Do not pull out the crown or use the commercial report as permission to remove every shoot. If there is no growth to retain, skip the harvest. Do not keep taking later shoots on the assumption that this source establishes a repeat-harvest allowance; it does not.

Observe the retained growth after picking and record next season's emergence. If vigor declines, stop removal, review prior harvest and site moisture, and seek local diagnosis if recovery fails. Missing crown-age or poor establishment evidence means defer harvest, not infer readiness from shoot length alone.

Keep the harvested material separate from damaged or unidentified plants and proceed to a suitable culinary preparation for young udo. This is a picking task, not a raw-use, storage or preservation protocol. [Growing orientation](../guides/udo-cultivation.md) · [Source boundaries](../sources/udo-research.md).


[^komeri-udo]: [Komeri — ウドのつくり方 (Growing udo)](https://www.komeri.com/contents/howto/html/04000.html).
[^tajima-udo2018]: [JA Tajima — 収穫最盛期 豊岡市但東町産「山うど」, 7 March 2018](https://www.ja-tajima.or.jp/agricultural/report/2018/03/post_695.html).
