---
type: Guide
title: 'Corn shoots: substrate-tray evidence'
description: Blanching, substrate and cutting guidance with unresolved soak and food-handling decisions.
status: draft
sources:
- id: johnnys-shoots-2026
  title: Johnny’s Selected Seeds — Shoots Production (REV 01/08/2026 BC, RK, ld)
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3dad48ce/assets/information/8222-shoots-growing-instructions.pdf
- id: johnnys-shoots-html
  title: Johnny’s Selected Seeds — Shoots, Key Growing Information (undated HTML)
  resource: https://prod-na02.johnnyseeds.com/growers-library/vegetables/shoots/shoots-key-growing-information.html
- id: johnnys-popcorn-shoot-product
  title: Johnny’s Selected Seeds — Popcorn Shoot Seed, product 3164S.30 (undated)
  resource: https://www.johnnyseeds.com/vegetables/shoots/popcorn-shoot-seed-3164S.30.html
- id: psu-microgreen-safety
  title: Jeffrey Stoltzfus and Leah Fronk, Penn State Extension — Ensuring Food Safety in Microgreens
    Production (updated 29 July 2025)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: sproutpeople-popcorn
  title: Sproutpeople — Popcorn Shoots (undated)
  resource: https://sproutpeople.org/products/popcorn-shoots
- id: lsu-home-microgreens
  title: 'LSU AgCenter — Microgreens: A Guide to Growing Microgreens for the Home Gardener (2 July 2021)'
  resource: https://www.lsuagcenter.com/articles/page1625257098667
- id: deliseeds-corn
  title: Deliseeds — Mais (Corn) microgreens seeds (undated)
  resource: https://deliseeds.com/products/corn-mais-microgreens-seeds
- id: flavourfields-corn
  title: Flavour Fields — Popcorn Shoots (undated)
  resource: https://flavourfields.com/popcorn-shoots/
- id: cropking-corn
  title: CropKing — Growing Popcorn Shoots (undated)
  resource: https://cropking.com/blogs/knowledge-center/growing-popcorn-shoots
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: corn-blanching
    kind: descriptive
    statement: Johnny’s identifies corn shoots as a commonly blanched shoot crop and grows blanched shoots
      without light.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-2026
      relation: supports
      locator: PDF page 2, step 8
  - id: pdf-soak
    kind: descriptive
    statement: The January 2026 PDF soaks shoot seed for 8–24 hours before sowing.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-2026
      relation: supports
      locator: PDF page 1, step 1
    quantity:
      property: presowing_soak_duration
      unit: hour
      min: 8
      max: 24
      basis: Mixed-crop PDF directions; no corn-specific optimum established.
  - id: html-soak
    kind: descriptive
    statement: The HTML guide specifies an eight-hour soak and says not to reuse the water.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-html
      relation: supports
      locator: CULTURE, first paragraph
    quantity:
      property: presowing_soak_duration
      unit: hour
      value: 8
      basis: Separate HTML instruction; not averaged with PDF.
  - id: tray-medium
    kind: descriptive
    statement: The PDF uses 1–1½ inches of potting soil with approximately ¼ inch of space around each
      seed.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-2026
      relation: supports
      locator: PDF page 1, step 2
    quantity:
      property: substrate_depth
      unit: in
      min: 1
      max: 1.5
      basis: Depth of medium in the flat, not seed burial depth.
  - id: drain
    kind: descriptive
    statement: When bottom watering, the PDF drains excess water from trays regularly.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-2026
      relation: supports
      locator: PDF page 1, step 5
  - id: cut
    kind: descriptive
    statement: The PDF cuts shoots just above the substrate with a sharp knife or scissors.
    applicability:
      conditions: Johnny’s mixed-crop shoots guidance includes popcorn; substrate-tray production, not
        mature-grain growing or validated food-safety processing.
    evidence:
    - source_id: johnnys-shoots-2026
      relation: supports
      locator: PDF page 2, step 10
  - id: shoot-product
    kind: descriptive
    statement: Johnny’s sells product 3164S.30 as Popcorn Shoot Seed and identifies it as Zea mays.
    applicability:
      conditions: Johnny’s Popcorn Shoot Seed product 3164S.30; supplier directions, not treatment-status
        certification or a validated food process.
    evidence:
    - source_id: johnnys-popcorn-shoot-product
      relation: supports
      locator: Product title/ID and Quick Facts, Latin Name
  - id: product-size
    kind: descriptive
    statement: The product description gives 3–4 inches as a corn-shoot harvest size, with market preference
      allowed to vary it.
    applicability:
      conditions: Johnny’s Popcorn Shoot Seed product 3164S.30; supplier directions, not treatment-status
        certification or a validated food process.
    evidence:
    - source_id: johnnys-popcorn-shoot-product
      relation: supports
      locator: Product description, Sweet-flavored shoots
    quantity:
      property: example_shoot_harvest_height
      unit: in
      min: 3
      max: 4
      basis: Product description example; not a food-safety threshold.
  - id: cover-removal
    kind: descriptive
    statement: The product directions remove the inverted cover tray after 2–3 days or when germinating
      seeds lift it about an inch.
    applicability:
      conditions: Johnny’s Popcorn Shoot Seed product 3164S.30; supplier directions, not treatment-status
        certification or a validated food process.
    evidence:
    - source_id: johnnys-popcorn-shoot-product
      relation: supports
      locator: Growing Information, CULTURE, first paragraph
    quantity:
      property: initial_cover_duration
      unit: day
      min: 2
      max: 3
      basis: Alternative emergence/lift cue retained; not a fixed duration regardless of growth.
  - id: refrigerate
    kind: descriptive
    statement: The product directs refrigeration after cut shoots are placed in bags or sealed containers.
    applicability:
      conditions: Johnny’s Popcorn Shoot Seed product 3164S.30; supplier directions, not treatment-status
        certification or a validated food process.
    evidence:
    - source_id: johnnys-popcorn-shoot-product
      relation: supports
      locator: Growing Information, HARVEST
  - id: clean-before-sanitize
    kind: descriptive
    statement: Penn State removes dirt and organic residues with soap or detergent before sanitizing tools
      and food-contact surfaces.
    applicability:
      conditions: Penn State general microgreen-production hygiene guidance; applying these controls to
        blanched corn shoots is an editorial transfer, not crop-specific validation.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Cleaning and Sanitizing
  - id: sanitizer-label
    kind: recommendation
    statement: Follow the cleanser or sanitizer label when treating trays and flats.
    applicability:
      conditions: Penn State general microgreen-production hygiene guidance; applying these controls to
        blanched corn shoots is an editorial transfer, not crop-specific validation.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Water Quality, tray washing paragraph
  - id: media-selection
    kind: descriptive
    statement: Penn State avoids potting mixes containing animal-origin biological amendments such as
      raw manure and seeks reputable, appropriately treated substrates.
    applicability:
      conditions: Penn State general microgreen-production hygiene guidance; applying these controls to
        blanched corn shoots is an editorial transfer, not crop-specific validation.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Soil Media Concerns
  - id: harvest-contact
    kind: recommendation
    statement: Keep growing medium from contacting edible portions during harvest and use clean handling
      containers.
    applicability:
      conditions: Penn State general microgreen-production hygiene guidance; applying these controls to
        blanched corn shoots is an editorial transfer, not crop-specific validation.
    evidence:
    - source_id: psu-microgreen-safety
      relation: supports
      locator: Soil Media Concerns; Packaging and Handling
  - id: presprout
    kind: descriptive
    statement: Sproutpeople plants pre-sprouted seed when tiny roots appear.
    applicability:
      conditions: Sproutpeople popcorn-shoot tray method; green-leaf endpoint, not validation of the Johnny’s
        blanched route.
    evidence:
    - source_id: sproutpeople-popcorn
      relation: supports
      locator: Pre-Sprout
  - id: water-stage
    kind: descriptive
    statement: Sproutpeople waters lightly once or twice daily, keeping sprouts moist before rooting and
      medium moist afterward.
    applicability:
      conditions: Sproutpeople popcorn-shoot tray method; green-leaf endpoint, not validation of the Johnny’s
        blanched route.
    evidence:
    - source_id: sproutpeople-popcorn
      relation: supports
      locator: Planting and Growing
    quantity:
      property: example_watering_frequency
      unit: times/day
      min: 1
      max: 2
      basis: Supplier starting frequency; moisture remains the controlling observation.
  - id: green-harvest
    kind: descriptive
    statement: Sproutpeople lights uncovered shoots, then harvests 2–4-inch plants with green leaves by
      cutting just above the medium.
    applicability:
      conditions: Sproutpeople popcorn-shoot tray method; green-leaf endpoint, not validation of the Johnny’s
        blanched route.
    evidence:
    - source_id: sproutpeople-popcorn
      relation: supports
      locator: Greening your Greens; Harvest
    quantity:
      property: shoot_height_at_harvest
      unit: in
      min: 2
      max: 4
      basis: Height of plants in the green-leaf branch; cutting is just above medium, not at this height.
  - id: lsu-nutrition
    kind: descriptive
    statement: LSU’s young-microgreen route in soilless media requires neither preplant nor additional
      fertilizer.
    applicability:
      conditions: General home microgreen guidance including sweet corn; transfer to the Johnny’s popcorn-shoot
        sequence, not a nutrient optimization trial.
    evidence:
    - source_id: lsu-home-microgreens
      relation: supports
      locator: Planting, final paragraph
  - id: lsu-moisture
    kind: descriptive
    statement: LSU keeps trays moist, not saturated, and adds water when a lifted tray feels light.
    applicability:
      conditions: Home microgreens in draining trays of soilless medium; qualitative moisture check, not
        a fixed irrigation volume.
    evidence:
    - source_id: lsu-home-microgreens
      relation: supports
      locator: Troubleshooting Microgreens, Water
  - id: deliseeds-temperature
    kind: descriptive
    statement: Deliseeds lists 18–22 °C for its dark-grown corn-shoot method.
    applicability:
      conditions: Supplier corn-shoot instructions; sensor location and experimental basis unspecified.
    evidence:
    - source_id: deliseeds-corn
      relation: supports
      locator: Cultivation Data, Watering, pH & Temp (September inspection); Growing, Temperature (December refresh)
    quantity:
      property: supplier_growing_temperature
      unit: degC
      min: 18
      max: 22
      basis: Temperature entry; not a measured optimization result or calibrated controller program.
  - id: deliseeds-medium
    kind: descriptive
    statement: Deliseeds uses 3–4 cm of moist soil or coir beneath the seeds.
    applicability:
      conditions: Separate Deliseeds method; not a replacement silently applied to Johnny’s medium depth.
    evidence:
    - source_id: deliseeds-corn
      relation: supports
      locator: Growing Instructions, step 2
    quantity:
      property: substrate_depth
      unit: cm
      min: 3
      max: 4
      basis: Base medium, excluding seed-cover layer.
  - id: deliseeds-cover
    kind: descriptive
    statement: The Deliseeds version inspected in September 2026 added about 1 cm of medium over seeds and used a tray or board as weight.
    applicability:
      conditions: Historical September 2026 inspection; superseded on the live page by December 2026. Weight mass unspecified.
    evidence:
    - source_id: deliseeds-corn
      relation: supports
      locator: Growing Instructions, step 3 as inspected 2026-09-28; live instructions differ on 2026-12-31
    quantity:
      property: seed_cover_depth
      unit: cm
      value: 1
      basis: Historical approximate medium layer above seeds; not the current live-page instruction.
  - id: deliseeds-freshness
    kind: descriptive
    statement: The Deliseeds version inspected in September 2026 suggested using harvested shoots within 3–5 days for sweetness.
    applicability:
      conditions: Historical September 2026 inspection; superseded on the live page by December 2026. Not a microbiological safe-use limit.
    evidence:
    - source_id: deliseeds-corn
      relation: supports
      locator: Growing Instructions, steps 6–7 as inspected 2026-09-28; live instructions differ on 2026-12-31
    quantity:
      property: supplier_quality_use_window
      unit: day
      min: 3
      max: 5
      basis: Historical post-harvest quality window; preceding step refrigerated in a sealed container away from light.
  - id: flavourfields-cold
    kind: descriptive
    statement: Flavour Fields recommends refrigerating its popcorn shoots at 36–40 °F.
    applicability:
      conditions: Supplier finished-product storage; transfer to home-harvested shoots is editorial.
    evidence:
    - source_id: flavourfields-corn
      relation: supports
      locator: Storage and Usage Tips
    quantity:
      property: supplier_storage_temperature
      unit: degF
      min: 36
      max: 40
      basis: Refrigeration advice; no tested duration or pathogen-control result supplied.
  - id: cropking-dry-cut
    kind: descriptive
    statement: CropKing cuts shoots when dry to the touch, just above the medium.
    applicability:
      conditions: Supplier substrate-grown popcorn-shoot harvest; not assurance of food safety.
    evidence:
    - source_id: cropking-corn
      relation: supports
      locator: Growing the Shoots, step 3
---

# Corn shoots: substrate-tray evidence

Corn shoots are a separate growing purpose from [mature popcorn](../crops/popcorn.md). This guide owns the inspected claims used by the [draft growing procedure](../procedures/grow-corn-shoots.md); neither document is a complete food-production process. Use seed explicitly supplied for edible shoots and confirm its treatment status with the supplier before proceeding. A grain packet's planting instructions do not establish suitability for this use.

<a id="corn-blanching"></a>
Johnny’s identifies corn shoots as a commonly blanched shoot crop and grows blanched shoots without light.[^johnnys-shoots-2026]

<a id="pdf-soak"></a>
The January 2026 PDF soaks shoot seed for 8–24 hours before sowing.[^johnnys-shoots-2026]

<a id="html-soak"></a>
The HTML guide specifies an eight-hour soak and says not to reuse the water.[^johnnys-shoots-html]

<a id="tray-medium"></a>
The PDF uses 1–1½ inches of potting soil with approximately ¼ inch of space around each seed.[^johnnys-shoots-2026]

<a id="drain"></a>
When bottom watering, the PDF drains excess water from trays regularly.[^johnnys-shoots-2026]

<a id="cut"></a>
The PDF cuts shoots just above the substrate with a sharp knife or scissors.[^johnnys-shoots-2026]

## Choose one documented package

The soak instructions differ. Eight hours falls within the PDF range, but that does not establish a corn-specific optimum or demonstrate that every value in the range is equivalent. Obtain directions for the actual shoot seed lot rather than combining isolated settings. The HTML uses an inverted cover tray; the PDF offers substrate cover or a nested tray. Neither should be silently described as a weighted-tray protocol.

The [indoor microgreen tray system](../systems/indoor-microgreen-trays.md) offers general draining-tray context; its radish light, nutrition and harvest-stage settings are not inherited by blanched corn. Darkness here is a crop treatment, not a substitute for managing temperature, ventilation or moisture.

## Decisions still needed

The follow-ups below now supply seed-purpose selection, growing temperature, feeding, moisture, hygiene, suspect-growth disposition and refrigeration settings. The procedure discloses each transfer between sources. Actual lot/water evidence remains a grower input. Combined-route performance and microbiologically validated shelf life remain unestablished; no pathogen-free claim is inferred.

Record emergence separately from post-emergence collapse, substrate saturation and drainage. Retain seed-lot and room-condition records for supplier diagnosis. Changing watering is a proposed growing adjustment, not a demonstrated remediation of contaminated food. Numerical crop-size tables and performance trials were not adopted here.

[Source inspection](../sources/corn-shoots-research.md).


[^johnnys-shoots-2026]: [Johnny’s Selected Seeds — Shoots Production (REV 01/08/2026 BC, RK, ld)](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw3dad48ce/assets/information/8222-shoots-growing-instructions.pdf).
[^johnnys-shoots-html]: [Johnny’s Selected Seeds — Shoots, Key Growing Information (undated HTML)](https://prod-na02.johnnyseeds.com/growers-library/vegetables/shoots/shoots-key-growing-information.html).

## Product-specific follow-up

<a id="shoot-product"></a>
Johnny’s sells product 3164S.30 as Popcorn Shoot Seed and identifies it as Zea mays.[^johnnys-popcorn-shoot-product]

<a id="product-size"></a>
The product description gives 3–4 inches as a corn-shoot harvest size, with market preference allowed to vary it.[^johnnys-popcorn-shoot-product]

<a id="cover-removal"></a>
The product directions remove the inverted cover tray after 2–3 days or when germinating seeds lift it about an inch.[^johnnys-popcorn-shoot-product]

<a id="refrigerate"></a>
The product directs refrigeration after cut shoots are placed in bags or sealed containers.[^johnnys-popcorn-shoot-product]

The product page repeats the HTML eight-hour soak, so that is the documented product-page branch; the PDF's broader range remains separately attributed above. Selling seed for shoots establishes intended use, not a pathogen-free guarantee or treatment status for a particular lot. Retain the current label and lot information.

The page's generic HARVEST text permits 3–6-inch shoots, while its product description gives the narrower example above. Record the chosen endpoint and actual size; neither range establishes safe shelf life. Refrigeration has no temperature or duration specified in this passage. A “Hydroponic Performer” badge does not provide nutrient concentration, irrigation cycle or NFT/DWC design, so no hydroponic procedure is inferred.

The page includes a broad outdoor warmth statement but does not define a controlled indoor measurement location or complete climate program. The LSU follow-up below now supplies a no-added-fertilizer branch; the procedure uses explicit PDF spacing. Local water/seed evidence and complete storage handling remain required inputs.

[^johnnys-popcorn-shoot-product]: [Johnny’s Selected Seeds — Popcorn Shoot Seed, product 3164S.30 (undated)](https://www.johnnyseeds.com/vegetables/shoots/popcorn-shoot-seed-3164S.30.html).

## Production hygiene evidence

<a id="clean-before-sanitize"></a>
Penn State removes dirt and organic residues with soap or detergent before sanitizing tools and food-contact surfaces.[^psu-microgreen-safety]

<a id="sanitizer-label"></a>
Follow the cleanser or sanitizer label when treating trays and flats.[^psu-microgreen-safety]

<a id="media-selection"></a>
Penn State avoids potting mixes containing animal-origin biological amendments such as raw manure and seeks reputable, appropriately treated substrates.[^psu-microgreen-safety]

<a id="harvest-contact"></a>
Keep growing medium from contacting edible portions during harvest and use clean handling containers.[^psu-microgreen-safety]

These controls address contamination pathways; they do not certify a particular seed lot or harvested tray. Record the actual medium, cleaning product and label-directed process. No improvised seed disinfectant, sanitizer concentration or chemical treatment of growing shoots is specified here.

Penn State discourages routine post-harvest washing in production because it can spread contamination. This does not settle washing immediately before home consumption, and is not combined with other pages into a universal “always wash” or “never wash” rule. The [water and handling guide](microgreen-water-and-handling.md) now adds stage-specific consumer guidance; select the actual harvest, packaging and consumption workflow. Its general comparison of light-exposed microgreens and sprouts is not evidence that dark-grown corn shoots receive the same exposure or risk reduction.

Apply the [water-source controls](microgreen-water-and-handling.md#water-quality); retain actual seed-lot documentation and use the linked mold-disposition guidance. Supplier refrigeration settings appear below; validated safe storage duration remains unestablished. No regulatory compliance claim is made; this guide adopts selected hygiene guidance rather than importing the article's legal summaries.

[^psu-microgreen-safety]: [Jeffrey Stoltzfus and Leah Fronk, Penn State Extension — Ensuring Food Safety in Microgreens Production (updated 29 July 2025)](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production).

## Green-leaf supplier branch

This branch is separate from the blanched procedure; do not mix its harvest endpoint into that route.

<a id="presprout"></a>
Sproutpeople plants pre-sprouted seed when tiny roots appear.[^sproutpeople-popcorn]

<a id="water-stage"></a>
Sproutpeople waters lightly once or twice daily, keeping sprouts moist before rooting and medium moist afterward.[^sproutpeople-popcorn]

<a id="green-harvest"></a>
Sproutpeople lights uncovered shoots, then harvests 2–4-inch plants with green leaves by cutting just above the medium.[^sproutpeople-popcorn]

[^sproutpeople-popcorn]: [Sproutpeople — Popcorn Shoots](https://sproutpeople.org/products/popcorn-shoots).


## Soilless-medium care

These general controls are an explicit transfer to the supplier sequence. They do not establish a corn-specific room-temperature optimum.

<a id="lsu-nutrition"></a>
LSU’s young-microgreen route in soilless media requires neither preplant nor additional fertilizer.[^lsu-home-microgreens]

<a id="lsu-moisture"></a>
LSU keeps trays moist, not saturated, and adds water when a lifted tray feels light.[^lsu-home-microgreens]

[^lsu-home-microgreens]: [LSU AgCenter — Home microgreens guide](https://www.lsuagcenter.com/articles/page1625257098667).


## Environmental and post-harvest supplier settings

<a id="deliseeds-temperature"></a>
Deliseeds lists 18–22 °C for its dark-grown corn-shoot method.[^deliseeds-corn]

<a id="deliseeds-medium"></a>
Deliseeds uses 3–4 cm of moist soil or coir beneath the seeds.[^deliseeds-corn]

<a id="deliseeds-cover"></a>
The Deliseeds version inspected in September 2026 added about 1 cm of medium over seeds and used a tray or board as weight.[^deliseeds-corn]

<a id="deliseeds-freshness"></a>
The Deliseeds version inspected in September 2026 suggested using harvested shoots within 3–5 days for sweetness.[^deliseeds-corn]

<a id="flavourfields-cold"></a>
Flavour Fields recommends refrigerating its popcorn shoots at 36–40 °F.[^flavourfields-corn]

<a id="cropking-dry-cut"></a>
CropKing cuts shoots when dry to the touch, just above the medium.[^cropking-corn]

On 2026-12-31 the live Deliseeds page instead describes a weighted cover tray, removes the weight when shoots lift the cover, and retains that cover in darkness. Its kitchen section says to use refrigerated shoots within a few days. The two older claims above are retained as historical source-version records, not current instructions. The temperature remains 18–22 °C; no weight mass or validated shelf life is supplied.[^deliseeds-corn]

The temperature and storage entries are supplier guidance, not independent trials. The draft procedure explicitly borrows these settings. Keep the Deliseeds cover/medium branch separate from the inverted-cover method already selected. No universal shelf life follows from a flavor recommendation.

[^deliseeds-corn]: [Deliseeds — Mais (Corn) microgreens seeds (undated)](https://deliseeds.com/products/corn-mais-microgreens-seeds).

[^flavourfields-corn]: [Flavour Fields — Popcorn Shoots (undated)](https://flavourfields.com/popcorn-shoots/).

[^cropking-corn]: [CropKing — Growing Popcorn Shoots (undated)](https://cropking.com/blogs/knowledge-center/growing-popcorn-shoots).
