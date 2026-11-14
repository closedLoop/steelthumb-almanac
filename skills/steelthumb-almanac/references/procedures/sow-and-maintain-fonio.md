---
type: Procedure
title: Sow and maintain white fonio
description: Rainfed field orientation with separate sowing options and local input gaps.
status: draft
sources:
- id: fibl-fonio
  title: La culture biologique du fonio — Adeoluwa and Weidmann, FiBL, version 1.0, 2021
  resource: https://www.organic-africa.net/fileadmin/organic-africa/documents/training-manual/French/chapitre-09/Manuel_M09-05_Fonio.pdf
- id: av-cvf109
  title: 'Fiche technique: production conventionnelle du fonio CVF 109 — Afrique Verte, January 2011'
  resource: https://www.afriqueverte.org/r2_public/media/fck/File/Documentation/Semences/production-conventionnelle-fonio-cvf-109.pdf
- id: benin-fonio2026
  title: Genotype-by-environment interaction analysis for flowering, maturity time and yield in fonio
    across traditional and prospective production areas in Northern Benin — Akponikpè et al., accepted
    manuscript, 22 July 2026
  resource: https://www.nature.com/articles/s41598-026-61573-9_reference.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Sow near the beginning of the local rainy season.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 5, section 3
  - id: bed
    kind: recommendation
    statement: Prepare a shallowly loosened soil surface.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 5, section 3
  - id: cover
    kind: recommendation
    statement: After broadcasting, cover seed lightly by hoeing or brushing soil over it.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 5, section 3
  - id: rows
    kind: recommendation
    statement: The row-sown option uses 15–20 cm between rows for hoe access.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 5, section 3
    quantity:
      property: row_spacing
      unit: cm
      min: 15
      max: 20
      basis: Row option; source does not supply within-row spacing here.
  - id: weed
    kind: recommendation
    statement: Weed 4–7 weeks after sowing; another pass may be needed at flowering.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 9, section 6, Désherbage
    quantity:
      property: first_weeding_interval
      unit: week
      min: 4
      max: 7
      basis: Time after sowing; observe earlier pressure rather than waiting through damaging competition.
  - id: clumps
    kind: descriptive
    statement: Broadcasting can produce poorly developing clumps.
    applicability:
      conditions: FiBL 2021 West African fonio training guidance, initial white-fonio field scope; local
        cultivar and soil inputs required.
    evidence:
    - source_id: fibl-fonio
      relation: supports
      locator: Printed p. 5, section 3
  - id: cvf-rate
    kind: recommendation
    statement: For broadcasting CVF 109, mix 6 kg seed with 25 kg sand per hectare.
    applicability:
      conditions: Afrique Verte January 2011 sheet for INERA-developed white-fonio CVF 109; historical
        cultivar-specific directions, local applicability and current seed identity to be confirmed.
    evidence:
    - source_id: av-cvf109
      relation: supports
      locator: PDF p. 1, Préparation des semences
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 6
      basis: CVF 109 broadcast mixture; sand carrier separately 25 kg/ha. Not a row rate.
  - id: cvf-depth
    kind: recommendation
    statement: The sheet covers seed 2–3 cm deep.
    applicability:
      conditions: Afrique Verte January 2011 sheet for INERA-developed white-fonio CVF 109; historical
        cultivar-specific directions, local applicability and current seed identity to be confirmed.
    evidence:
    - source_id: av-cvf109
      relation: supports
      locator: PDF p. 2, Mode–densité de Semis
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: CVF 109 sheet; not a universal fonio depth.
  - id: cvf-weed
    kind: recommendation
    statement: Its first two weedings are at 30 and 50 days after sowing.
    applicability:
      conditions: Afrique Verte January 2011 sheet for INERA-developed white-fonio CVF 109; historical
        cultivar-specific directions, local applicability and current seed identity to be confirmed.
    evidence:
    - source_id: av-cvf109
      relation: supports
      locator: PDF p. 2, Entretien–désherbage manuel
    quantity:
      property: first_weeding
      unit: day
      value: 30
      basis: Days after sowing; second operation day 50. Observe pressure rather than waiting through
        damaging competition.
  - id: benin-row-layout
    kind: descriptive
    statement: The trial placed five seeds per hole, with 20 cm between holes and between rows.
    applicability:
      conditions: Benin 2023 field experiment; eleven genotypes across six locations. Descriptive trial
        methods, not an optimized home-growing recommendation.
    evidence:
    - source_id: benin-fonio2026
      relation: supports
      locator: PDF p. 9, Experimental design, management and data collection (first manuscript copy)
    quantity:
      property: row_spacing
      unit: cm
      value: 20
      basis: Trial rows; hole interval also 20 cm, five seeds per hole.
  - id: benin-weed
    kind: descriptive
    statement: Manual weeding began three weeks after planting and continued regularly until harvest.
    applicability:
      conditions: Benin 2023 field experiment; eleven genotypes across six locations. Descriptive trial
        methods, not an optimized home-growing recommendation.
    evidence:
    - source_id: benin-fonio2026
      relation: supports
      locator: PDF p. 9, Experimental design, management and data collection (first manuscript copy)
    quantity:
      property: first_weeding
      unit: week
      value: 3
      basis: Elapsed from planting in this trial; later intervals unspecified.
  - id: benin-inputs
    kind: descriptive
    statement: The rainfed experiment received no fertilizer, pesticide or irrigation applications.
    applicability:
      conditions: Benin 2023 field experiment; eleven genotypes across six locations. Descriptive trial
        methods, not an optimized home-growing recommendation.
    evidence:
    - source_id: benin-fonio2026
      relation: supports
      locator: PDF p. 9, Experimental design, management and data collection (first manuscript copy)
  relations:
  - predicate: applies_to
    target: /crops/fonio.md
---

# Sow and maintain white fonio

## Choose seed and establishment method

Obtain identified [white fonio](../crops/fonio.md) seed and local advice on cultivar duration, light, sowing density and rainfall reliability. Have a prepared seedbed and a local water/nutrient plan. This is partial regional guidance; density and numerical covering depth need resolution for an unfamiliar lot; the CVF 109 alternative below supplies those settings only for its named scope.

<a id="season"></a>
Sow near the beginning of the local rainy season.[^fibl-fonio]

<a id="bed"></a>
Prepare a shallowly loosened soil surface.[^fibl-fonio]

<a id="cover"></a>
After broadcasting, cover seed lightly by hoeing or brushing soil over it.[^fibl-fonio]

<a id="rows"></a>
The row-sown option uses 15–20 cm between rows for hoe access.[^fibl-fonio]

Choose broadcasting or rows with the seed producer. Do not transfer a broadcast mass rate into a row spacing without evidence. Mark the sown area and date and retain the actual method. A small preliminary emergence check using the intended seed and medium is an editorial investigation option, not a validated germination test.

## Named alternative: CVF 109

<a id="cvf-rate"></a>
For broadcasting CVF 109, mix 6 kg seed with 25 kg sand per hectare.[^av-cvf109]

<a id="cvf-depth"></a>
The sheet covers seed 2–3 cm deep.[^av-cvf109]

<a id="cvf-weed"></a>
Its first two weedings are at 30 and 50 days after sowing.[^av-cvf109]

These directions address two missing inputs for this named cultivar. Verify the actual seed lot and local season before choosing them. Use the broadcast mixture with its own preparation and covering directions; the sheet recommends rows but supplies no row-specific rate or spacing, so it does not validate combining this mass rate with FiBL’s row option. Current seed availability is unknown. Local water and nutrient inputs still need a plan.

## Benin research method: separate row option

<a id="benin-row-layout"></a>
The trial placed five seeds per hole, with 20 cm between holes and between rows.[^benin-fonio2026]

<a id="benin-weed"></a>
Manual weeding began three weeks after planting and continued regularly until harvest.[^benin-fonio2026]

<a id="benin-inputs"></a>
The rainfed experiment received no fertilizer, pesticide or irrigation applications.[^benin-fonio2026]

These are documented experimental conditions, not evidence that withholding inputs is appropriate for a new site. Seed accession availability and a local water/nutrient plan remain unresolved. This study does not compare row densities or provide a sowing depth in the inspected methods. Do not fill that gap with CVF 109’s depth or broadcast mixture and call the combination a tested route. Seek the accession-specific protocol before attempting replication.

## Maintain and investigate

<a id="weed"></a>
Weed 4–7 weeks after sowing; another pass may be needed at flowering.[^fibl-fonio]

<a id="clumps"></a>
Broadcasting can produce poorly developing clumps.[^fibl-fonio]

<a id="investigate"></a>
Inspect sparse patches separately from dense clumps, recording seed distribution, soil moisture, crusting, weeds and evidence of disturbance. These are observations to investigate, not a diagnosis from appearance. Ask a local grower to distinguish young crop from grass weeds before hoeing. Compare subsequent growth in marked patches; do not invent a thinning distance or fertilizer dose to repair poor growth.

Use local soil analysis and product directions for nutrient decisions and an irrigation plan if seasonal rain fails. No universal watering interval or depth is supplied. Confirm cultivar maturity before proceeding to [harvest](harvest-and-process-fonio.md). [Source notes](../sources/fonio-research.md) retain evidence boundaries; pot geometry and controlled systems remain unresolved.


[^fibl-fonio]: [La culture biologique du fonio — Adeoluwa and Weidmann, FiBL, version 1.0, 2021](https://www.organic-africa.net/fileadmin/organic-africa/documents/training-manual/French/chapitre-09/Manuel_M09-05_Fonio.pdf).

[^av-cvf109]: [Fiche technique: production conventionnelle du fonio CVF 109 — Afrique Verte, January 2011](https://www.afriqueverte.org/r2_public/media/fck/File/Documentation/Semences/production-conventionnelle-fonio-cvf-109.pdf).

[^benin-fonio2026]: [Genotype-by-environment interaction analysis for flowering, maturity time and yield in fonio across traditional and prospective production areas in Northern Benin — Akponikpè et al., accepted manuscript, 22 July 2026](https://www.nature.com/articles/s41598-026-61573-9_reference.pdf).
