---
type: Procedure
title: 'Transplant gboma: GBioS Benin branch'
description: Regional transplant stage, layout and watering with explicit local handling inputs.
status: draft
sources:
- id: gbios-gboma2018
  title: Lys A. Aglinglo, Eric C. Legba, Despolo Kansoulo, Rachidi A. Francisco, Carlos A. Houdégbé, Nicodème
    V. Fassinou Hotègni and Enoch G. Achigan-Dako (2018) — Fiche technique synthétique pour la production
    de Gboma; author-uploaded 2020
  resource: https://www.researchgate.net/publication/346345907_Fiche_technique_synthetique_pour_la_production_de_Gboma_Solanum_marcocarpon_L
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prewater
    kind: recommendation
    statement: Water both the nursery and receiving beds before lifting and planting seedlings.
    applicability:
      conditions: GBioS 2018 Benin leaf-purpose gboma guidance; cultivated Solanum macrocarpon. This branch
        differs from INRAB transplant stage and spacing.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Préparation du sol et semis
  - id: stage
    kind: recommendation
    statement: Select healthy vigorous seedlings with 3–4 true leaves.
    applicability:
      conditions: GBioS 2018 Benin leaf-purpose gboma guidance; cultivated Solanum macrocarpon. This branch
        differs from INRAB transplant stage and spacing.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Préparation du sol et semis
  - id: layout
    kind: recommendation
    statement: Set one seedling per position, with 20 cm between positions and rows.
    applicability:
      conditions: GBioS 2018 Benin leaf-purpose gboma guidance; cultivated Solanum macrocarpon. This branch
        differs from INRAB transplant stage and spacing.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Préparation du sol et semis
    quantity:
      property: transplant_spacing
      unit: cm
      value: 20
      basis: Square spacing; one seedling per position in GBioS branch.
  - id: move
    kind: recommendation
    statement: Transplant preferably in the afternoon and water immediately afterward.
    applicability:
      conditions: GBioS 2018 Benin leaf-purpose gboma guidance; cultivated Solanum macrocarpon. This branch
        differs from INRAB transplant stage and spacing.
    evidence:
    - source_id: gbios-gboma2018
      relation: supports
      locator: Printed p. 3, Préparation du sol et semis
  relations:
  - predicate: applies_to
    target: /crops/gboma-eggplant.md
---

# Transplant gboma: GBioS Benin branch

For identified leaf-purpose [gboma](../crops/gboma-eggplant.md) seedlings and a prepared bed with a locally appropriate nutrient plan. Have water available before lifting any plants. Keep this branch separate from the [INRAB nursery/field layout](start-gboma-benin-nursery.md); the different densities are not proven equivalent.

<a id="prewater"></a>
Water both the nursery and receiving beds before lifting and planting seedlings.[^gbios-gboma2018]

<a id="stage"></a>
Select healthy vigorous seedlings with 3–4 true leaves.[^gbios-gboma2018]

<a id="layout"></a>
Set one seedling per position, with 20 cm between positions and rows.[^gbios-gboma2018]

<a id="move"></a>
Transplant preferably in the afternoon and water immediately afterward.[^gbios-gboma2018]

Editorial handling and follow-up: lift carefully with a hand tool supporting the roots, avoid pulling the stem, and make a hole large enough for the roots without forcing them. These are handling adaptations; the source does not specify root-ball dimensions, planting depth or a hardening schedule. Resolve those inputs with the nursery or local extension before moving plants. Record transplant date, leaf count, layout and any handling deviations.

Inspect establishment, soil moisture and new growth after planting. If plants collapse, compare moist versus dry planting positions and check for root or stem injury; persistent decline needs diagnosis before a nutrient or pesticide response. Count surviving plants rather than equating completed planting with success. Follow [nursery and field care](tend-gboma-benin.md). Continue to the [leaf-harvest choices](harvest-gboma-leafy-shoots.md), retaining the chosen source route and observed regrowth. [Source notes](../sources/gboma-research.md).


[^gbios-gboma2018]: [Lys A. Aglinglo, Eric C. Legba, Despolo Kansoulo, Rachidi A. Francisco, Carlos A. Houdégbé, Nicodème V. Fassinou Hotègni and Enoch G. Achigan-Dako (2018) — Fiche technique synthétique pour la production de Gboma; author-uploaded 2020](https://www.researchgate.net/publication/346345907_Fiche_technique_synthetique_pour_la_production_de_Gboma_Solanum_marcocarpon_L).
