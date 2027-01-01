---
type: Guide
title: Marama seed and water decisions
description: Preserve contrasting seed-water treatments and distinguish vegetative experiments
  from food production.
status: draft
sources:
- id: echo-marama
  title: ECHO — Tylosema esculentum, Marama Bean, Plant Information Sheet; undated
  resource: https://assets-global.echocommunity.org/pdf/9e6b7a74-93c9-428e-928a-00b6dcb65d63/en/tylosema-esculentum.pdf?v=04a39a959a025e057db3a225f02830e4
- id: takundwa2014
  title: 'Mutsa M. Takundwa — Domestication in Marama Bean (Tylosema esculentum): Agronomy, Phenotypic
    and Molecular Characterization for its Improvement; University of Namibia PhD dissertation,
    March 2014'
  resource: https://repository.unam.edu.na/bitstream/handle/11070/1605/Takundwa2014.pdf
- id: travlos2008
  title: I. S. Travlos and A. J. Karamanos — Growth Responses of Marama Bean (Tylosema esculentum)
    to Water Deficit Conditions; International Journal of Agricultural Research 3:155–160, 2008
  resource: https://scialert.net/fulltext/?doi=ijar.2008.155.160
- id: prota-marama2006
  title: L. J. G. van der Maesen — Tylosema esculentum; PROTA, edited by M. Brink and G. Belay,
    2006; Pl@ntUse article revision 198613
  resource: https://plantuse.plantnet.org/en/Tylosema_esculentum_%28PROTA%29
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: file
    kind: descriptive
    statement: ECHO recommends scratching the seed exterior with a file.
    applicability:
      conditions: Reported propagation advice; abrasion endpoint and seed-lot response are unspecified.
    evidence:
    - source_id: echo-marama
      relation: supports
      locator: p. 1 — Cultivation, advice attributed to Dr. Stanford
  - id: soaking
    kind: descriptive
    statement: ECHO advises against soaking marama seed in water.
    applicability:
      conditions: One propagation account; contrast with the named thesis method below.
    evidence:
    - source_id: echo-marama
      relation: supports
      locator: p. 1 — Cultivation
  - id: medium
    kind: descriptive
    statement: ECHO calls for moist, not wet, soil or potting medium and warns against waterlogging.
    applicability:
      conditions: No quantitative moisture target, pot geometry or sowing depth supplied.
    evidence:
    - source_id: echo-marama
      relation: supports
      locator: p. 1 — Cultivation
  - id: thesis-soak
    kind: descriptive
    statement: Takundwa’s Group 2 seeds were flooded in individual Petri dishes for 24 hours before
      sowing.
    applicability:
      conditions: January 2011 University of Namibia material from Aminius, Uitschot and Okomombonde;
        reported method, not an optimal or universally effective treatment.
    evidence:
    - source_id: takundwa2014
      relation: supports
      locator: Section 3.1, Group 2, printed p. 38; continuation p. 39
    quantity:
      property: reported_seed_water_pretreatment_duration
      value: 24
      unit: hour
      basis: Group 2 Petri-dish pretreatment before sowing; not a general recommendation.
  - id: vegetative
    kind: descriptive
    statement: Plants remained vegetative throughout the Athens pot experiments.
    applicability:
      conditions: Summer 2002/2003 glasshouse experiments using Letlhakane, Botswana seed; not
        seed-yield evidence.
    evidence:
    - source_id: travlos2008
      relation: supports
      locator: Materials and Methods — Data Measurements
  - id: prota-soak
    kind: descriptive
    statement: PROTA warns that soaking kills marama seed.
    applicability:
      conditions: A categorical statement in a 2006 synthesis, not a matched test of the later
        thesis seed lots.
    evidence:
    - source_id: prota-marama2006
      relation: supports
      locator: Propagation and planting
  - id: sprouts
    kind: descriptive
    statement: PROTA describes sprout-based vegetative propagation as preliminary laboratory work.
    applicability:
      conditions: No reproducible home propagation protocol or garden survival outcome supplied
        in the entry.
    evidence:
    - source_id: prota-marama2006
      relation: supports
      locator: Propagation and planting
---

# Marama seed and water decisions

Use with the [crop hub](../crops/marama-bean.md). Choose the actual stock, growing purpose and local establishment plan before applying any seed treatment. These accounts do not supply one reconciled sowing protocol.

## Seed treatment differs between sources

<a id="file"></a>ECHO recommends scratching the seed exterior with a file.[^echo-marama]

<a id="soaking"></a>ECHO advises against soaking marama seed in water.[^echo-marama]

<a id="thesis-soak"></a>Takundwa’s Group 2 seeds were flooded in individual Petri dishes for 24 hours before sowing.[^takundwa2014]

The thesis continuation reports losses and terminated monitoring; its treatment is not a guarantee of successful establishment. It is not a matched comparison establishing that soaking beats the ECHO method. Ask the seed producer to specify stock history, treatment, moisture and emergence assessment together. Do not combine filing, prolonged soaking and other treatments simply because they appear in separate accounts. The numerical duration above describes that experiment, not an instruction to soak your seed.

<a id="prota-soak"></a>PROTA warns that soaking kills marama seed.[^prota-marama2006]

That categorical warning cannot be reconciled with a later reported soaking treatment simply by counting publications. Keep the disagreement explicit; obtain comparative methods and outcomes for the actual lot before choosing a treatment. Agreement between summaries is not proof of independent testing.

## Choosing propagation material

<a id="sprouts"></a>PROTA describes sprout-based vegetative propagation as preliminary laboratory work.[^prota-marama2006]

Do not treat this as instructions to divide a tuber or root a vine cutting. Before buying material for vegetative propagation, ask for its identity, the exact propagule and a demonstrated establishment method. A source saying an approach is possible does not supply the wound handling, rooting conditions or transplant criteria needed to attempt it. Seed propagation remains the documented route under discussion here, with its treatment conflict unresolved.

## Establishment moisture and research scope

<a id="medium"></a>ECHO calls for moist, not wet, soil or potting medium and warns against waterlogging.[^echo-marama]

<a id="vegetative"></a>Plants remained vegetative throughout the Athens pot experiments.[^travlos2008]

A controlled water experiment can inform questions about early growth without establishing a garden irrigation schedule or harvested-food performance. No treatment dose, greenhouse temperature or experimental harvest day is adopted as an operating setting. Obtain field evidence for the intended climate and root or seed objective before transferring a pot method.

## Next checks

If emergence fails, retain the lot label and record treatment, elapsed time, sowing placement and whether the medium drains. Compare these with the producer’s method before retreating seed or changing watering. If seedlings deteriorate, inspect water delivery and drainage and seek diagnosis; a wet medium or slow emergence alone does not establish the cause. Follow the same marked sample after the agreed change and record the actual outcome.

Blocking inputs remain: a usable abrasion endpoint, germination-versus-emergence criteria, sowing depth, retained plant layout, water delivery, later care and food harvest. [Source notes](../sources/marama-research.md) identify the unresolved primary leads. The [Namibian context guide](marama-namibia-context.md) adds attribution without filling these operational gaps. This is a decision guide, not a completed Procedure or proof of failure in any region.

[^echo-marama]: [ECHO — Tylosema esculentum, Marama Bean, Plant Information Sheet; undated](https://assets-global.echocommunity.org/pdf/9e6b7a74-93c9-428e-928a-00b6dcb65d63/en/tylosema-esculentum.pdf?v=04a39a959a025e057db3a225f02830e4).

[^takundwa2014]: [Mutsa M. Takundwa — Domestication in Marama Bean (Tylosema esculentum): Agronomy, Phenotypic and Molecular Characterization for its Improvement; University of Namibia PhD dissertation, March 2014](https://repository.unam.edu.na/bitstream/handle/11070/1605/Takundwa2014.pdf).

[^travlos2008]: [I. S. Travlos and A. J. Karamanos — Growth Responses of Marama Bean (Tylosema esculentum) to Water Deficit Conditions; International Journal of Agricultural Research 3:155–160, 2008](https://scialert.net/fulltext/?doi=ijar.2008.155.160).

[^prota-marama2006]: [L. J. G. van der Maesen — Tylosema esculentum, PROTA, 2006](https://plantuse.plantnet.org/en/Tylosema_esculentum_%28PROTA%29).
