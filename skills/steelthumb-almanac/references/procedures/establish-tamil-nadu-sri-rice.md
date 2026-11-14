---
type: Procedure
title: Establish Tamil Nadu SRI rice
description: Seed and nursery-water sequence with remaining substrate and transplant-placement inputs.
status: draft
sources:
- id: tnau-rice-sri
  title: Tamil Nadu Agricultural University — System of Rice Intensification, Agritech portal; publication
    date unspecified
  resource: https://agritech.tnau.ac.in/agriculture/agri_cereals_rice_sri.html
- id: tnau-sri-nursery
  title: 'Tamil Nadu Agricultural University — SRI Cultivation: Nursery Management, publication date unspecified'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_rice_sri_nursery_mgmt.html
- id: tnau-sri-transplant2023
  title: 'Tamil Nadu Agricultural University — SRI Cultivation: Transplanting, updated January 2023'
  resource: https://agritech.tnau.ac.in/agriculture/agri_cropproduction_rice_sri_transplanting.html
- id: cornell-sri-faq
  title: 'Cornell SRI-Rice — System of Rice Intensification: Frequently Asked Questions, date unspecified'
  resource: https://sri.cals.cornell.edu/aboutsri/FAQs.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: prepare-seed
    kind: recommendation
    statement: Soak 24 hours, drain, then incubate 24 hours; sow at 2–3 mm root emergence.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Pre-germinating the seeds
    quantity:
      property: seed_soaking_duration
      unit: hour
      value: 24
      basis: Followed by 24-hour incubation; source gives root-length endpoint but no incubation temperature.
  - id: cover
    kind: recommendation
    statement: Cover evenly spread sprouted seed with 5 mm dry soil.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Sowing
    quantity:
      property: seed_cover_depth
      unit: mm
      value: 5
      basis: Soil above seed, not depth of nursery mat.
  - id: density
    kind: recommendation
    statement: Sow 90–100 g of pre-germinated seed per square metre.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Sowing
    quantity:
      property: sowing_mass_density
      unit: g/m²
      min: 90
      max: 100
      basis: Source says pre-germinated seed weight; not dry seed mass.
  - id: moisture
    kind: recommendation
    statement: Sprinkle immediately; maintain moist nursery soil, watering two or three times daily as
      needed.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Sowing; Watering
    quantity:
      property: nursery_watering_frequency
      unit: session/day
      min: 2
      max: 3
      basis: Source frequency example, adjusted to moisture; not a volume guarantee.
  - id: nursery-water
    kind: recommendation
    statement: Protect from heavy rain through day five; surround mats with a thin water film from day
      six.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Watering
    quantity:
      property: nursery_water_film_start
      unit: day
      value: 6
      basis: Days after sowing; water around mats, not an invented standing-water depth.
  - id: drain
    kind: recommendation
    statement: Drain nursery water two days before lifting mats.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 3. Nursery — Watering
    quantity:
      property: nursery_drain_lead
      unit: day
      value: 2
      basis: Before removing mats for transplanting.
  - id: transplant
    kind: recommendation
    statement: Transplant 1–2 seedlings aged 15 days on a 22.5 cm square grid, within 30 minutes of lifting.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 5. Transplanting
    quantity:
      property: hill_spacing
      unit: cm
      value: 22.5
      basis: Square grid; source also prints rounded 9 inches, not an exact conversion.
  - id: mat-base
    kind: recommendation
    statement: Line a shallow raised nursery bed with plastic to limit downward root growth.
    applicability:
      conditions: Dedicated TNAU SRI nursery page, Tamil Nadu regional context; undated. Soil-mixture
        proportions have no explicit mass/volume basis; fertilizer batch interpretation requires confirmation
        before scaling.
    evidence:
    - source_id: tnau-sri-nursery
      relation: supports
      locator: Preparation of nursery area
  - id: mat-frame
    kind: recommendation
    statement: Use a 0.5 × 1 m frame, 4 cm deep, split into four equal sections; fill nearly to its top.
    applicability:
      conditions: Dedicated TNAU SRI nursery page, Tamil Nadu regional context; undated. Soil-mixture
        proportions have no explicit mass/volume basis; fertilizer batch interpretation requires confirmation
        before scaling.
    evidence:
    - source_id: tnau-sri-nursery
      relation: supports
      locator: Blending Soil Mixture
    quantity:
      property: nursery_frame_depth
      unit: cm
      value: 4
      basis: Frame depth, not seed cover; final filled depth is slightly less.
  - id: medium
    kind: descriptive
    statement: The nursery recipe uses 70% soil, 20% well-decomposed pressmud, biogas slurry or farmyard
      manure, and 10% rice hull.
    applicability:
      conditions: Dedicated TNAU SRI nursery page, Tamil Nadu regional context; undated. Soil-mixture
        proportions have no explicit mass/volume basis; fertilizer batch interpretation requires confirmation
        before scaling.
    evidence:
    - source_id: tnau-sri-nursery
      relation: supports
      locator: Preparation of soil Mixture
    quantity:
      property: soil_fraction
      unit: '%'
      value: 70
      basis: Recipe proportion; mass versus volume not stated. Organic fraction alternatives are not independently
        equivalent in nutrient content.
  - id: medium-batch
    kind: descriptive
    statement: The page specifies 4 m³ of mix per 100 m² nursery, alongside 1.5 kg powdered DAP or 2 kg
      17-17-17 fertilizer.
    applicability:
      conditions: Dedicated TNAU SRI nursery page, Tamil Nadu regional context; undated. Soil-mixture
        proportions have no explicit mass/volume basis; fertilizer batch interpretation requires confirmation
        before scaling.
    evidence:
    - source_id: tnau-sri-nursery
      relation: supports
      locator: Preparation of soil Mixture
    quantity:
      property: nursery_medium_volume
      unit: m³
      value: 4
      basis: Stated batch for 100 m²; fertilizer alternatives are recorded, not a product-independent
        dose for a small tray.
  - id: transplant-2023
    kind: recommendation
    statement: The January 2023 page specifies one 14-day seedling per hill on a 25 cm square grid.
    applicability:
      conditions: Dedicated TNAU SRI transplanting page, explicitly updated January 2023. Alternative
        to the undated field-crops page, not independently compared for yield.
    evidence:
    - source_id: tnau-sri-transplant2023
      relation: supports
      locator: Transplanting, first bullet; Updated on Jan 2023
    quantity:
      property: alternative_hill_spacing
      unit: cm
      value: 25
      basis: Distinct dated source option; not averaged with 22.5 cm spacing.
  - id: replace-gaps
    kind: recommendation
    statement: Replace missing hills 7–10 days after transplanting.
    applicability:
      conditions: Dedicated TNAU SRI transplanting page, explicitly updated January 2023. Alternative
        to the undated field-crops page, not independently compared for yield.
    evidence:
    - source_id: tnau-sri-transplant2023
      relation: supports
      locator: Transplanting, second bullet
    quantity:
      property: gap_replacement_interval
      unit: day
      min: 7
      max: 10
      basis: Days after transplanting, not sowing.
  - id: root-handling
    kind: recommendation
    statement: Lift seedlings at the two-leaf stage carefully, minimizing root disturbance.
    applicability:
      conditions: Cornell SRI-Rice FAQ, recommended practices for irrigated conditions. Supplementary
        general SRI handling guidance; applying it to the TNAU mat route is an editorial synthesis, not
        a trial of the combination.
    evidence:
    - source_id: cornell-sri-faq
      relation: supports
      locator: Recommended SRI management practices for irrigated conditions — Transplanting young seedlings
  - id: root-depth
    kind: recommendation
    statement: Replant promptly at 1–2 cm depth, keeping roots from drying or being damaged.
    applicability:
      conditions: Cornell SRI-Rice FAQ, recommended practices for irrigated conditions. Supplementary
        general SRI handling guidance; applying it to the TNAU mat route is an editorial synthesis, not
        a trial of the combination.
    evidence:
    - source_id: cornell-sri-faq
      relation: supports
      locator: Recommended SRI management practices for irrigated conditions — Transplanting young seedlings
    quantity:
      property: supplementary_transplant_depth
      unit: cm
      min: 1
      max: 2
      basis: General irrigated SRI FAQ, not seed-cover or nursery-frame depth.
  relations:
  - predicate: applies_to
    target: ../systems/tamil-nadu-sri-rice.md
  - predicate: applies_to
    target: ../crops/lowland-rice.md
---

# Establish Tamil Nadu SRI rice

## Prerequisites and scope

Use this with the [regional system](../systems/tamil-nadu-sri-rice.md), identified planting seed and a prepared, level irrigated field. The mat-preparation section below now supplies geometry and a reported medium recipe. Resolve its measurement basis and obtain a local nutrient plan before sowing. Do not use the cover depth below as a mat-thickness measurement. Check local seed-lot suitability and nursery temperature requirements.

## Mat preparation: dedicated nursery page

<a id="mat-base"></a>
Line a shallow raised nursery bed with plastic to limit downward root growth.[^tnau-sri-nursery]

<a id="mat-frame"></a>
Use a 0.5 × 1 m frame, 4 cm deep, split into four equal sections; fill nearly to its top.[^tnau-sri-nursery]

<a id="medium"></a>
The nursery recipe uses 70% soil, 20% well-decomposed pressmud, biogas slurry or farmyard manure, and 10% rice hull.[^tnau-sri-nursery]

<a id="medium-batch"></a>
The page specifies 4 m³ of mix per 100 m² nursery, alongside 1.5 kg powdered DAP or 2 kg 17-17-17 fertilizer.[^tnau-sri-nursery]

Confirm the recipe’s measurement basis, organic-material suitability and actual fertilizer label with a local nursery adviser before mixing a small batch. The listed nutrient products are alternatives, not cumulative additions. This reference does not declare slurry or manure interchangeable with household compost or potting mix. Match the batch basis before calculating any reduced dose; no scaled dose is invented here. The frame dimensions do not specify drainage-hole spacing or liner thickness.

## Establishment sequence

<a id="prepare-seed"></a>
Soak 24 hours, drain, then incubate 24 hours; sow at 2–3 mm root emergence.[^tnau-rice-sri]

<a id="cover"></a>
Cover evenly spread sprouted seed with 5 mm dry soil.[^tnau-rice-sri]

<a id="density"></a>
Sow 90–100 g of pre-germinated seed per square metre.[^tnau-rice-sri]

<a id="moisture"></a>
Sprinkle immediately; maintain moist nursery soil, watering two or three times daily as needed.[^tnau-rice-sri]

<a id="nursery-water"></a>
Protect from heavy rain through day five; surround mats with a thin water film from day six.[^tnau-rice-sri]

<a id="drain"></a>
Drain nursery water two days before lifting mats.[^tnau-rice-sri]

<a id="transplant"></a>
Transplant 1–2 seedlings aged 15 days on a 22.5 cm square grid, within 30 minutes of lifting.[^tnau-rice-sri]

## Dated transplant alternative

<a id="transplant-2023"></a>
The January 2023 page specifies one 14-day seedling per hill on a 25 cm square grid.[^tnau-sri-transplant2023]

<a id="replace-gaps"></a>
Replace missing hills 7–10 days after transplanting.[^tnau-sri-transplant2023]

This is a different age/count/layout combination from the undated claim above. The publication date alone does not prove which performs better for a particular cultivar or season; choose one locally applicable set and record it. Do not average spacings or call one a correction to the other without an explicit supersession notice. Both TNAU pages leave insertion depth unspecified; the supplementary section below supplies separately scoped guidance. Follow-up should retain missing hills in the record even when replacement succeeds.

## Supplementary root-handling guidance

<a id="root-handling"></a>
Lift seedlings at the two-leaf stage carefully, minimizing root disturbance.[^cornell-sri-faq]

<a id="root-depth"></a>
Replant promptly at 1–2 cm depth, keeping roots from drying or being damaged.[^cornell-sri-faq]

This general SRI guidance supplies a placement depth absent from the TNAU excerpts. Using it with the regional mat recipe is an explicitly disclosed adaptation. Record actual leaf stage as well as age; do not assume the regional day count guarantees this leaf stage. Nursery moisture regimes and other numbers from the FAQ are not imported into the TNAU route. Confirm local suitability of the combination before treating it as a tested regional protocol.

## Follow-up

Record seed preparation, actual emergence, seedling stage, lifting time, transplant time, placement and failed hills. The age is the source’s regional setting, not proof that every seed lot is ready on that date. Supplementary root handling and depth are now documented above; their use with this particular mat/seed combination remains an editorial adaptation. Inspect tipping, wilting and failure to resume growth without diagnosing a specific disease from those signs alone.

Continue with [water and weed care](tend-tamil-nadu-sri-rice.md). Recipe measurement basis, nutrient availability and seed treatment are not supplied by borrowing the New York or Vermont recipes. [Source inspection](../sources/lowland-rice-research.md).


[^tnau-rice-sri]: [Tamil Nadu Agricultural University — System of Rice Intensification, Agritech portal; publication date unspecified](https://agritech.tnau.ac.in/agriculture/agri_cereals_rice_sri.html).

[Lowland rice crop](../crops/lowland-rice.md).

[^tnau-sri-nursery]: [Tamil Nadu Agricultural University — SRI Cultivation: Nursery Management, publication date unspecified](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_rice_sri_nursery_mgmt.html).

[^tnau-sri-transplant2023]: [Tamil Nadu Agricultural University — SRI Cultivation: Transplanting, updated January 2023](https://agritech.tnau.ac.in/agriculture/agri_cropproduction_rice_sri_transplanting.html).

[^cornell-sri-faq]: [Cornell SRI-Rice — System of Rice Intensification: Frequently Asked Questions, date unspecified](https://sri.cals.cornell.edu/aboutsri/FAQs.html).
