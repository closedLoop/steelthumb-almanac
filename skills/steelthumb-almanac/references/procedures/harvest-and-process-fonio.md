---
type: Procedure
title: Harvest and begin processing white fonio
description: Cutting and handling guidance with readiness and food-processing endpoints still partial.
status: draft
sources:
- id: fibl-fonio
  title: La culture biologique du fonio — Adeoluwa and Weidmann, FiBL, version 1.0, 2021
  resource: https://www.organic-africa.net/fileadmin/organic-africa/documents/training-manual/French/chapitre-09/Manuel_M09-05_Fonio.pdf
- id: av-cvf109
  title: 'Fiche technique: production conventionnelle du fonio CVF 109 — Afrique Verte, January 2011'
  resource: https://www.afriqueverte.org/r2_public/media/fck/File/Documentation/Semences/production-conventionnelle-fonio-cvf-109.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cut
    kind: recommendation
    statement: Cut mature, dried plants with a knife or sickle and gather sheaves.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 11, Récolte
  - id: delay
    kind: descriptive
    statement: Delayed harvest increases risks from shedding, birds and mold.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 11, section 8 opening
  - id: heat
    kind: recommendation
    statement: Check drying sheaves for internal heating; dismantle heating piles.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 12, Pré-séchage
  - id: thresh
    kind: recommendation
    statement: For manual threshing, use a cloth surface to limit sand contamination.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 12, Battage et tamisage
  - id: hull
    kind: descriptive
    statement: Dehulling removes husks; whitening removes the fruit wall and germ.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 13, Décorticage et blanchiment
  - id: cvf-ripe
    kind: descriptive
    statement: The CVF 109 sheet describes whole-plant yellowing and stem bending as maturity signs.
    applicability:
      conditions: Afrique Verte January 2011 sheet for INERA-developed white-fonio CVF 109; historical
        cultivar-specific directions, local applicability and current seed identity to be confirmed.
    evidence:
    - source_id: av-cvf109
      relation: supports
      locator: PDF p. 2, Maturité–récolte–conservation
  - id: cvf-thresh
    kind: descriptive
    statement: It describes manual threshing with flails or sticks on mats or plastic sheets, followed
      by winnowing.
    applicability:
      conditions: Afrique Verte January 2011 sheet for INERA-developed white-fonio CVF 109; historical
        cultivar-specific directions, local applicability and current seed identity to be confirmed.
    evidence:
    - source_id: av-cvf109
      relation: supports
      locator: PDF p. 2, Maturité–récolte–conservation
  relations:
  - predicate: applies_to
    target: /crops/fonio.md
---

# Harvest and begin processing white fonio

Before cutting, obtain an observable maturity test for the named [white-fonio cultivar](../crops/fonio.md). The manual calls for ripe grain without a sufficiently precise novice test; this decision remains blocking for an unidentified cultivar; the separate CVF 109 option below adds named-variety cues. Arrange collection material, protected drying space and access to a processor experienced with the actual grain.

<a id="cut"></a>
Cut mature, dried plants with a knife or sickle and gather sheaves.[^fibl-fonio]

<a id="delay"></a>
Delayed harvest increases risks from shedding, birds and mold.[^fibl-fonio]

Record the readiness evidence and date. Keep abnormal material separate pending grain-quality advice. Tool choice and clean, labeled collection containers are local setup decisions. No universal cutting height or number of growing days is prescribed.

## CVF 109 readiness and separation option

<a id="cvf-ripe"></a>
The CVF 109 sheet describes whole-plant yellowing and stem bending as maturity signs.[^av-cvf109]

<a id="cvf-thresh"></a>
It describes manual threshing with flails or sticks on mats or plastic sheets, followed by winnowing.[^av-cvf109]

Use the cue with identified CVF 109 and local confirmation. Yellowing or a bent stem alone may also require investigation; compare filled grain and the whole planting with an experienced grower before cutting. Retain the existing knife/sickle action above. Confirm tool handling through a small-batch demonstration, catching seed and checking losses after threshing and winnowing. Historical bare-earth/cow-dung threshing surfaces are not adopted. The sheet’s moisture ranges lack a measurement basis/calibration here and do not close storage approval. Neither a calendar day count nor these visual cues certify food quality.

## Dry and separate carefully

<a id="heat"></a>
Check drying sheaves for internal heating; dismantle heating piles.[^fibl-fonio]

<a id="thresh"></a>
For manual threshing, use a cloth surface to limit sand contamination.[^fibl-fonio]

<a id="hull"></a>
Dehulling removes husks; whitening removes the fruit wall and germ.[^fibl-fonio]

Check the collected material and air movement regularly. A heating pile needs the stated response and separate quality assessment; this is not a salvage protocol. Obtain a demonstration of threshing and subsequent dehulling, observing grain left in heads, sand, hull remnants and losses. The distinctions above do not supply a machine setting or prove that finished grain is ready to eat.

The route remains partial until a processor supplies measured drying, cleaning and dehulling endpoints. Do not treat elapsed drying days or a finger-flow test as a calibrated moisture measurement. Require the measurement basis, representative sample and suitable instrument calibration before setting storage conditions. No cooking recipe, shelf-life guarantee or contaminated-grain rescue is established. See [source review](../sources/fonio-research.md).


[^fibl-fonio]: [La culture biologique du fonio — Adeoluwa and Weidmann, FiBL, version 1.0, 2021](https://www.organic-africa.net/fileadmin/organic-africa/documents/training-manual/French/chapitre-09/Manuel_M09-05_Fonio.pdf).

[^av-cvf109]: [Fiche technique: production conventionnelle du fonio CVF 109 — Afrique Verte, January 2011](https://www.afriqueverte.org/r2_public/media/fck/File/Documentation/Semences/production-conventionnelle-fonio-cvf-109.pdf).

For an accepted, cleaned culinary lot, see [steaming fonio](steam-fonio.md). That cooking method does not close the upstream drying, dehulling or food-quality gaps above.

For already hulled and whitened grain, [manual washing and grit separation](wash-and-degrit-fonio.md) now supplies a scoped physical-cleaning task. It does not supply the missing hulling setup, storage endpoint or food-safety assessment.
