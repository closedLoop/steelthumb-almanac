---
type: Cultivar
title: Łutówka sour cherry
description: Polish processing-oriented cultivar with a distinct unresolved pruning input.
status: draft
sources:
- id: inhort-wisnia
  title: Instytut Ogrodnictwa – PIB — Metodyka integrowanej ochrony wiśni, producer edition; 2013, updated
    2023
  resource: https://www.inhort.pl/files/sor/metodyki_ior/Metodyka_integrowanej_ochrony_wisni_producenci.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: fertility
    kind: descriptive
    statement: Łutówka is a self-fertile sour-cherry cultivar.
    applicability:
      conditions: Polish cultivar guidance; pollen transfer and flowering conditions still matter.
    evidence:
    - source_id: inhort-wisnia
      relation: supports
      locator: Section 2.8, printed page 16
  - id: use
    kind: descriptive
    statement: The Polish manual describes Łutówka primarily as a processing cherry, also used fresh.
    applicability:
      conditions: Use category, not a preservation recipe or universal consumer preference.
    evidence:
    - source_id: inhort-wisnia
      relation: supports
      locator: Section 2.8, printed page 16
  - id: shortening
    kind: descriptive
    statement: The manual calls for Łutówka-specific shoot shortening as part of pruning.
    applicability:
      conditions: The passage does not specify the shortening length or fraction.
    evidence:
    - source_id: inhort-wisnia
      relation: supports
      locator: Section 2.7, printed page 15, Cięcie drzew rosnących
  relations:
  - predicate: cultivar_of
    target: /crops/sour-cherry.md
---

# Łutówka sour cherry

<a id="fertility"></a>
Łutówka is a self-fertile sour-cherry cultivar.[^inhort-wisnia]

<a id="use"></a>
The Polish manual describes Łutówka primarily as a processing cherry, also used fresh.[^inhort-wisnia]

<a id="shortening"></a>
The manual calls for Łutówka-specific shoot shortening as part of pruning.[^inhort-wisnia]

Retain the cultivar name and nursery rootstock; verify local suitability and mature layout before planting. No synonym with another named sour cherry is assumed. The source's historical market share and yield-reliability statements are not adopted as current or universal facts.

Use the [Polish pruning context](../guides/sour-cherry-pruning-context-poland.md) to distinguish young-tree training from established-tree maintenance. Obtain a cultivar-specific demonstration before shortening shoots; a ratio from sweet cherry or a bush hybrid is not evidence for this cultivar. The [crop hub](../crops/sour-cherry.md) provides separately scoped establishment and harvest tasks. Exact local harvest maturity, nutrition, disease management and container/protected production still need evidence. [Source scope](../sources/sour-cherry-poland-research.md).


[^inhort-wisnia]: [Instytut Ogrodnictwa – PIB — Metodyka integrowanej ochrony wiśni, producer edition; 2013, updated 2023](https://www.inhort.pl/files/sor/metodyki_ior/Metodyka_integrowanej_ochrony_wisni_producenci.pdf).
