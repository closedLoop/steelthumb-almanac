---
type: Procedure
title: Sow and maintain foxtail millet for grain
description: Indian regional establishment options with unresolved depth and site-specific inputs.
status: draft
sources:
- id: tnau-foxtail
  title: 'Foxtail millet (Tenai): package of practices — TNAU'
  resource: https://agritech.tnau.ac.in/agriculture/minormillets_tenai.html
- id: iimr-gap
  title: Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah
    and C. Tara Satyavathi, ICAR-IIMR, December 2025
  resource: https://www.millets.res.in/pub/2026/GAP-English.pdf
- id: iimr-foxtail-leaflet
  title: Foxtail millet — ICAR-IIMR Millets Chalisa leaflet, undated
  resource: https://www.millets.res.in/farmer/2025/Millets_chalisa/English/7Millets_chalisa_foxtail_millet.pdf
- id: adaptive-hells
  title: Millet, Hells Canyon — Adaptive Seeds
  resource: https://www.adaptiveseeds.com/product/grains/millet-hell-s-canyon-organic/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: TNAU lists June–July rainfed sowing on Coimbatore/Erode hill slopes and September–October
      in Coimbatore/southern districts.
    applicability:
      conditions: TNAU Tamil Nadu grain guidance; CO 6 and CO (Te) 7.
    evidence:
    - source_id: tnau-foxtail
      relation: supports
      locator: Season and Varieties, Rainfed
  - id: spacing
    kind: recommendation
    statement: TNAU specifies 22 cm rows and 10 cm between plants.
    applicability:
      conditions: TNAU Tamil Nadu grain guidance; CO 6 and CO (Te) 7.
    evidence:
    - source_id: tnau-foxtail
      relation: supports
      locator: Seeds and sowing — Spacing
    quantity:
      property: row_spacing
      unit: cm
      value: 22
      basis: Line planting; plant spacing is 10 cm.
  - id: rate
    kind: recommendation
    statement: TNAU gives 10 kg/ha for line planting.
    applicability:
      conditions: TNAU Tamil Nadu grain guidance; CO 6 and CO (Te) 7.
    evidence:
    - source_id: tnau-foxtail
      relation: supports
      locator: Seeds and sowing — For line planting
    quantity:
      property: seed_rate
      unit: kg/ha
      value: 10
      basis: Line planting only; not the separately listed drill rate.
  - id: thin
    kind: recommendation
    statement: Thin before 20 days after sowing; weed at 15 and 40 days.
    applicability:
      conditions: TNAU Tamil Nadu grain guidance; CO 6 and CO (Te) 7.
    evidence:
    - source_id: tnau-foxtail
      relation: supports
      locator: Weeding and Thinning
    quantity:
      property: thinning_deadline
      unit: day
      value: 20
      basis: Before day 20 after sowing; weed timings have the same origin.
  - id: soil
    kind: recommendation
    statement: Use well-drained soil; foxtail millet does not tolerate waterlogging.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Soil, printed pp. 73–74
  - id: alternate-layout
    kind: recommendation
    statement: ICAR gives rows 25–30 cm apart and plants 8–10 cm apart.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Seed rate and spacing, printed p. 74
    quantity:
      property: row_spacing
      unit: cm
      min: 25
      max: 30
      basis: Separate ICAR field layout; 8–10 cm plant spacing.
  - id: dry-spell
    kind: recommendation
    statement: During prolonged dry spells, ICAR suggests irrigation at 25–30 and 40–45 days after sowing.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Water management, printed p. 76
    quantity:
      property: first_dry_spell_irrigation_window
      unit: day
      min: 25
      max: 30
      basis: Days after sowing under prolonged dry spells; second window 40–45 days, volume unspecified.
  - id: shoot-fly
    kind: descriptive
    statement: Shoot fly can dry central shoots into dead hearts; later tillers may also suffer.
    applicability:
      conditions: ICAR-IIMR 2025 Indian grain-production guidance.
    evidence:
    - source_id: iimr-gap
      relation: supports
      locator: Chapter 5, Shoot fly, printed p. 77
  - id: leaflet-depth
    kind: recommendation
    statement: The ICAR leaflet specifies sowing 2–3 cm deep.
    applicability:
      conditions: ICAR-IIMR Indian field guidance; leaflet publication date unspecified.
    evidence:
    - source_id: iimr-foxtail-leaflet
      relation: supports
      locator: PDF page 2, Spacing
    quantity:
      property: sowing_depth
      unit: cm
      min: 2
      max: 3
      basis: Indian field leaflet; not tested here for Hells Canyon or containers.
  - id: hells-season
    kind: recommendation
    statement: Direct-sow Hells Canyon after frost danger passes and soil reaches 65°F.
    applicability:
      conditions: Adaptive Seeds Hells Canyon selection; supplier directions, not a comparative trial.
    evidence:
    - source_id: adaptive-hells
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: soil_temperature
      unit: °F
      value: 65
      basis: Supplier sowing condition; measurement depth unspecified.
  - id: hells-spacing
    kind: recommendation
    statement: Space plants on 2–6 inch centers in weed-free, prepared soil.
    applicability:
      conditions: Adaptive Seeds Hells Canyon selection; supplier directions, not a comparative trial.
    evidence:
    - source_id: adaptive-hells
      relation: supports
      locator: Growing and Seed Saving
    quantity:
      property: plant_spacing
      unit: in
      min: 2
      max: 6
      basis: Hells Canyon supplier center spacing; no separate row spacing specified.
  relations:
  - predicate: applies_to
    target: /crops/foxtail-millet.md
---

# Sow and maintain foxtail millet for grain

## Prepare the route

Obtain labeled [foxtail millet](../crops/foxtail-millet.md) grain seed, a cultivated plot, row markers, a fine seed scale and hand-weeding tools. Confirm cultivar, district, rainfed versus irrigated season and seed-lot instructions. Before sowing, resolve burial depth and a local nutrient plan from the supplier or agricultural adviser; the depth supplement below supplies an Indian option, while the nutrient plan remains site-specific.

<a id="season"></a>
TNAU lists June–July rainfed sowing on Coimbatore/Erode hill slopes and September–October in Coimbatore/southern districts.[^tnau-foxtail]

<a id="spacing"></a>
TNAU specifies 22 cm rows and 10 cm between plants.[^tnau-foxtail]

<a id="rate"></a>
TNAU gives 10 kg/ha for line planting.[^tnau-foxtail]

<a id="thin"></a>
Thin before 20 days after sowing; weed at 15 and 40 days.[^tnau-foxtail]

Prepare a fine seedbed as directed by the seed supplier and mark the chosen rows. The listed seed rate is an area rate, not a count of plants. Record the sown area and seed mass; thin to the retained plant spacing. The TNAU page separately gives a higher rate for a Gorru/seed drill; do not silently substitute it for the line-planting setting.

## Indian sowing-depth supplement

<a id="leaflet-depth"></a>
The ICAR leaflet specifies sowing 2–3 cm deep.[^iimr-foxtail-leaflet]

This adds a depth option to the Indian field evidence. It is not an independently tested combination with TNAU's line rate: the leaflet uses a different rate. Obtain district/cultivar advice before selecting the combined settings. The leaflet's publication date is not established by its URL year.

## Alternative and water decisions

<a id="soil"></a>
Use well-drained soil; foxtail millet does not tolerate waterlogging.[^iimr-gap]

<a id="alternate-layout"></a>
ICAR gives rows 25–30 cm apart and plants 8–10 cm apart.[^iimr-gap]

<a id="dry-spell"></a>
During prolonged dry spells, ICAR suggests irrigation at 25–30 and 40–45 days after sowing.[^iimr-gap]

The ICAR layout is a separate option, not an average of the two sources. Its Tamil Nadu rainfed window is August–September, differing from TNAU's district-specific windows; ask the local adviser which current recommendation applies to the actual cultivar and site. The irrigation timings do not specify water depth, soil-moisture trigger or application method. Resolve those before using them; they do not prescribe watering pots on those dates. No blanket fertilizer rate from either field source is adopted for home beds.

## Hells Canyon supplier alternative

<a id="hells-season"></a>
Direct-sow Hells Canyon after frost danger passes and soil reaches 65°F.[^adaptive-hells]

<a id="hells-spacing"></a>
Space plants on 2–6 inch centers in weed-free, prepared soil.[^adaptive-hells]

This is a separate named-seed option. The supplier does not supply burial depth, soil-temperature measurement depth or numerical nutrient/water inputs. Confirm those with the seed provider. The Indian depth above is not automatically transferred. Record seed lot, chosen layout and measured conditions; no fixed emergence deadline is established.

## Investigate central-shoot death

<a id="shoot-fly"></a>
Shoot fly can dry central shoots into dead hearts; later tillers may also suffer.[^iimr-gap]

Distinguish a drying central shoot from uniform whole-plant wilting or leaf spots. Record crop age, affected positions and whether later tillers also fail; photograph the central shoot and surrounding plants for local crop diagnosis. These observations guide a referral, not identification of an insect from symptoms alone. Obtain a locally appropriate response after confirmation and record whether new central-shoot deaths continue. No pesticide treatment is prescribed from this manual.

Track stand establishment and weeds, then move to [harvest assessment](harvest-foxtail-millet.md). Selecting a locally appropriate depth, water/nutrient inputs and cultivar keeps the combined route partial. [Source comparison](../sources/foxtail-millet-research.md).


[^tnau-foxtail]: [Foxtail millet (Tenai): package of practices — TNAU](https://agritech.tnau.ac.in/agriculture/minormillets_tenai.html).
[^iimr-gap]: [Good Agricultural Practices Manual for Sustainable Millets Production in India — B. Gangaiah and C. Tara Satyavathi, ICAR-IIMR, December 2025](https://www.millets.res.in/pub/2026/GAP-English.pdf).

[^iimr-foxtail-leaflet]: [Foxtail millet — ICAR-IIMR Millets Chalisa leaflet, undated](https://www.millets.res.in/farmer/2025/Millets_chalisa/English/7Millets_chalisa_foxtail_millet.pdf).

[^adaptive-hells]: [Millet, Hells Canyon — Adaptive Seeds](https://www.adaptiveseeds.com/product/grains/millet-hell-s-canyon-organic/).
