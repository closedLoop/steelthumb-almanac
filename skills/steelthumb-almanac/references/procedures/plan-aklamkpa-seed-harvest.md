---
type: Procedure
title: Plan Aklamkpa seed harvest and handling
description: Selection-specific maturity context with explicit processing and transfer limits.
status: draft
sources:
- id: benin-egusi-trial
  title: Achigan Dako, Fanou, Kouke, Avohou, Vodouhe and Ahanchede (2006) — Evaluation agronomique de
    trois espèces de Egusi au Bénin
  resource: https://popups.uliege.be/1780-4507/index.php?id=1207
- id: loukou-seed-gourd
  title: Loukou, Koffi and Zoro — Effect of harvest time on Lagenaria siceraria seed in Côte d’Ivoire,
    AAS 7(1):51–59
  resource: https://aagri.org/effect-of-harvest-time-on-germination-power-seedlings-vigour-and-yield-of-the-oleaginous-gourd-lagenaria-siceraria-seed-in-the-rainforest-of-cote-divoire/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: trial-harvest
    kind: descriptive
    statement: The Benin trial harvested plants after complete leaf senescence.
    applicability:
      conditions: Sékou, South Benin, 2003 field trial of six egusi varieties including Aklamkpa; methods,
        not an optimized spacing trial. Observed protocol, not a test comparing harvest triggers.
    evidence:
    - source_id: benin-egusi-trial
      relation: supports
      locator: Evaluation agronomique paragraph 7
  - id: other-accessions
    kind: descriptive
    statement: Loukou and colleagues studied harvest timing in NI354 and NI260, not named Aklamkpa material.
    applicability:
      conditions: Round- and oval-fruited Côte d’Ivoire research accessions; applicability boundary.
    evidence:
    - source_id: loukou-seed-gourd
      relation: supports
      locator: Materials and Methods 2.1
  relations:
  - predicate: applies_to
    target: /crops/seed-bottle-gourd.md
  - predicate: applies_to
    target: /cultivars/aklamkpa.md
---

# Plan Aklamkpa seed harvest and handling

<a id="trial-harvest"></a>
The Benin trial harvested plants after complete leaf senescence.[^benin-egusi-trial]

<a id="other-accessions"></a>
Loukou and colleagues studied harvest timing in NI354 and NI260, not named Aklamkpa material.[^loukou-seed-gourd]

Before collection, obtain a local maturity assessment and seed-food processing route for the actual lot. Record fruit development and leaf senescence over time. Compare widespread normal aging with sudden wilt, stem damage or rotting fruit; use the [care observations](plan-aklamkpa-establishment.md#care) and seek diagnosis when these are unclear.

Editorial hand-collection proposal after maturity is confirmed: support each fruit, cut its attachment with clean shears and lift gently into a labeled container. Its [fragile mature rind](../cultivars/aklamkpa.md#fragile-rind) rules out treating shell hardness as an automatic readiness test. This proposed collection method was not independently tested in the sources.

The separate Côte d’Ivoire study uses days after fruit set for its main harvest treatments but switches to days after sowing in part of its discussion. Those starting events are different; no timing number is transferred here. The study concerns seed quality and later plants, not a complete food-safety protocol.

The Benin sources describe pulp breakdown before seed extraction. This is not adopted as a controlled household fermentation recipe. Water quality, extraction hygiene, measured drying/storage, dehulling and cooking remain unresolved. Arrange these before preparing a food batch. Seed for next season requires separate identity/viability controls. [Crop hub](../crops/seed-bottle-gourd.md).


[^benin-egusi-trial]: [Achigan Dako, Fanou, Kouke, Avohou, Vodouhe and Ahanchede (2006) — Evaluation agronomique de trois espèces de Egusi au Bénin](https://popups.uliege.be/1780-4507/index.php?id=1207).
[^loukou-seed-gourd]: [Loukou, Koffi and Zoro — Effect of harvest time on Lagenaria siceraria seed in Côte d’Ivoire, AAS 7(1):51–59](https://aagri.org/effect-of-harvest-time-on-germination-power-seedlings-vigour-and-yield-of-the-oleaginous-gourd-lagenaria-siceraria-seed-in-the-rainforest-of-cote-divoire/).
