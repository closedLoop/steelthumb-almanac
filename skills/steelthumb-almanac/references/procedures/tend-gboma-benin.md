---
type: Procedure
title: 'Tend gboma nursery and field beds: Benin guidance'
description: Nursery transition, watering and weeding, with historical fertility evidence and local decisions.
status: draft
sources:
- id: gbios-gboma2018
  title: Lys A. Aglinglo, Eric C. Legba, Despolo Kansoulo, Rachidi A. Francisco, Carlos A. Houdégbé, Nicodème
    V. Fassinou Hotègni and Enoch G. Achigan-Dako (2018) — Fiche technique synthétique pour la production
    de Gboma; author-uploaded 2020
  resource: https://www.researchgate.net/publication/346345907_Fiche_technique_synthetique_pour_la_production_de_Gboma_Solanum_marcocarpon_L
- id: inrab-gboma2016
  title: Françoise Assogba Komlan, Rachidatou Sikirou, Tiemoko Yo, Jean Adanguidi and Armel C. G. Mensah
    (2016) — La culture de la Grande morelle au Bénin; FAO/INRAB, No. 4
  resource: https://agritheque.chambreagri.bj/ebooks/13-ft-grande_morelle/download/4d6a4578
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nursery-water
    kind: recommendation
    statement: GBioS calls for regular nursery watering morning and evening, with weeding as needed.
    applicability:
      conditions: GBioS 2018 Benin leafy gboma guidance, nursery and established soil beds. Regional instructions,
        not fixed irrigation amounts for other climates or systems.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Gestion de la pépinière continuation
  - id: emergence
    kind: recommendation
    statement: After germination, remove the straw mulch and provide nursery shade.
    applicability:
      conditions: GBioS 2018 Benin leafy gboma guidance, nursery and established soil beds. Regional instructions,
        not fixed irrigation amounts for other climates or systems.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Gestion de la pépinière continuation
  - id: field-water
    kind: recommendation
    statement: For field beds, GBioS describes morning and evening watering, especially during hot or
      dry periods.
    applicability:
      conditions: GBioS 2018 Benin leafy gboma guidance, nursery and established soil beds. Regional instructions,
        not fixed irrigation amounts for other climates or systems.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 4, Opérations d’entretiens — Irrigation
  - id: weed
    kind: recommendation
    statement: Weed the beds and keep the paths between them clear.
    applicability:
      conditions: GBioS 2018 Benin leafy gboma guidance, nursery and established soil beds. Regional instructions,
        not fixed irrigation amounts for other climates or systems.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 4, Désherbage
  - id: compost
    kind: descriptive
    statement: INRAB describes incorporating well-decomposed organic amendment at 10–20 t/ha, splitting
      it into two applications on sandy soils.
    applicability:
      conditions: FAO/INRAB 2016 Benin leafy crop guidance; local soil and amendment suitability required.
    evidence:
    - source_id: inrab-gboma2016
      relation: supports
      locator: Printed pp. 7–8, Quelle fertilisation pour la culture de Gboma ?
    quantity:
      property: organic_amendment_rate
      unit: t/ha
      min: 10
      max: 20
      basis: Total amendment mass per field area; not elemental nutrient mass.
  - id: urea-record
    kind: descriptive
    statement: The 2016 INRAB brochure specifies 75 kg/ha of urea one week after the organic amendment
      for commercial production.
    applicability:
      conditions: Historical regional application instruction, retained to interpret later conversion
        discrepancy; not an automatic dose for any garden.
    evidence:
    - source_id: inrab-gboma2016
      relation: supports
      locator: Printed p. 8, fertilisation paragraph
    quantity:
      property: reported_urea_product_rate
      unit: kg/ha
      value: 75
      basis: Urea product mass, not kg of nitrogen; historical regional instruction.
  relations:
  - predicate: applies_to
    target: /crops/gboma-eggplant.md
---

# Tend gboma nursery and field beds: Benin guidance

Use this with identified cultivated leaf-purpose [gboma](../crops/gboma-eggplant.md). Keep the [INRAB nursery](start-gboma-benin-nursery.md) and [GBioS transplant](transplant-gboma-gbios.md) settings distinguishable in the garden record. Applying GBioS maintenance to an INRAB-established stand is an editorial combination, not a tested package.

## Nursery and field care

<a id="nursery-water"></a>
GBioS calls for regular nursery watering morning and evening, with weeding as needed.[^gbios-gboma2018]

<a id="emergence"></a>
After germination, remove the straw mulch and provide nursery shade.[^gbios-gboma2018]

<a id="field-water"></a>
For field beds, GBioS describes morning and evening watering, especially during hot or dry periods.[^gbios-gboma2018]

<a id="weed"></a>
Weed the beds and keep the paths between them clear.[^gbios-gboma2018]

Editorial execution: inspect the soil before each watering and record rain, drainage and plant response. The source supplies a frequency but no volume; do not interpret it as requiring irrigation into already saturated soil. Use gentle watering in the nursery and inspect the resulting moisture rather than assuming the schedule delivers enough water. Shade density and removal/hardening timing remain local nursery inputs.

## Plan nutrition before applying it

<a id="compost"></a>
INRAB describes incorporating well-decomposed organic amendment at 10–20 t/ha, splitting it into two applications on sandy soils.[^inrab-gboma2016]

<a id="urea-record"></a>
The 2016 INRAB brochure specifies 75 kg/ha of urea one week after the organic amendment for commercial production.[^inrab-gboma2016]

These records help a local adviser select a soil- and product-specific plan. Choose a known compost product or characterized amendment and account for previous inputs. Do not treat product mass as nitrogen mass or copy a hectare rate into a pot. No manure-handling or fertigation recipe is established here.

The 2016 urea amount corroborates the hectare number in the 2019 manual. Arithmetic gives 7.5 g/m², whereas 2019 prints 0.75 g/m². That inconsistency is a transcription/conversion concern, not evidence for choosing either as a universal garden dose. The 2018 GBioS source uses a different nutrient schedule; do not stack those schedules. Obtain an applicable nutrient plan before feeding.

## Investigate and follow up

For yellowing or poor regrowth, record which leaves are affected, moisture in the root zone, recent cutting and amendments, and visible root or stem damage. Check whether decline follows a wet patch, dry patch or recent application before adding more fertilizer. Persistent collapse or unexplained damage needs local diagnosis; the sources do not make yellowing diagnostic of one cause. Record the next new growth and any further losses after an agreed response.

Continue to [leafy-shoot harvest](harvest-gboma-leafy-shoots.md), with the selected regional cutting method. GBioS separately advises a post-cut watering interruption; its applicability under water stress is unresolved here, so the daily schedule above must not be presented as an examined post-cut regimen. [Source comparison](../sources/gboma-research.md).


[^gbios-gboma2018]: [Lys A. Aglinglo, Eric C. Legba, Despolo Kansoulo, Rachidi A. Francisco, Carlos A. Houdégbé, Nicodème V. Fassinou Hotègni and Enoch G. Achigan-Dako (2018) — Fiche technique synthétique pour la production de Gboma; author-uploaded 2020](https://www.researchgate.net/publication/346345907_Fiche_technique_synthetique_pour_la_production_de_Gboma_Solanum_marcocarpon_L).
[^inrab-gboma2016]: [Françoise Assogba Komlan, Rachidatou Sikirou, Tiemoko Yo, Jean Adanguidi and Armel C. G. Mensah (2016) — La culture de la Grande morelle au Bénin; FAO/INRAB, No. 4](https://agritheque.chambreagri.bj/ebooks/13-ft-grande_morelle/download/4d6a4578).
