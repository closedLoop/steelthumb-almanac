---
type: Crop
title: "Mango"
description: "Anacardiaceae tropical evergreen fruit tree (Mangifera indica L.) spanning monoembryonic Indian and polyembryonic Indochinese cultivars, managed with dry pre-bloom rest, wet-bloom anthracnose protection, open-canopy nodal pruning, and urushiol-class sap precautions."
status: draft
sources:
  - id: grin-mangifera-indica
    title: "USDA-ARS GRIN-Global — Mangifera indica L. taxonomy"
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=23351
  - id: uf-mg216
    title: "UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG216/pdf
  - id: morton-mango
    title: "Julia F. Morton, Fruits of Warm Climates — Mango"
    resource: https://hort.purdue.edu/newcrop/morton/mango_ars.html
  - id: ctahr-hc2
    title: "University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf
  - id: uf-stlucie-disease
    title: "UF/IFAS St. Lucie Extension — Managing Anthracnose and Powdery Mildew on Mango Tree"
    resource: https://blogs.ifas.ufl.edu/stlucieco/2024/03/13/managing-anthracnose-and-powdery-mildew-on-mango-tree/
  - id: qld-mango-harvest
    title: "Business Queensland — Harvesting and Packing Mangoes"
    resource: https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/crops/fruit-veg/mango/harvest
  - id: pmc-mango-dermatitis
    title: "Yoo & Carius (2019) — Mango Dermatitis (PMC6861053)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6861053/
steelthumb:
  ontology_version: "0.2"
  license: MIT
  taxon: "Mangifera indica L."
  common_names:
    - "mango"
  crop_category: "fruit-and-nut"
  claims:
    - id: taxonomy-and-embryony-races
      kind: descriptive
      statement: "Mangifera indica divides into monoembryonic Indian cultivars (producing variable zygotic seedlings and requiring grafting) and polyembryonic Indochinese/Southeast Asian cultivars (often true-to-type nucellar seedlings, including vigorous Florida 'Turpentine' rootstock), spanning compact home trees (~12–15 ft pruned) and massive unpruned trees (25–40+ ft)."
      evidence:
        - source_id: grin-mangifera-indica
          relation: supports
          locator: "Taxon detail id=23351"
        - source_id: uf-mg216
          relation: supports
          locator: "Propagation and Cultivars"
        - source_id: ctahr-hc2
          relation: supports
          locator: "Varieties and Propagation"
    - id: climate-and-prebloom-dryness
      kind: recommendation
      statement: "Mango performs best in frost-free tropical to warm subtropical zones (young trees damaged at 29–30 °F, mature wood below 25 °F, blossoms and small fruit injured below 40 °F) with a distinct cool or 2+ month dry season before and during flowering to halt vegetative flushing and favor reproductive panicles."
      quantity:
        property: freeze_damage_threshold_young_tree
        min: 29
        max: 30
        unit: degF
      evidence:
        - source_id: uf-mg216
          relation: supports
          locator: "Climate and Environmental Stress"
        - source_id: ctahr-hc2
          relation: supports
          locator: "Location and Climate"
    - id: soil-drainage-and-ph
      kind: recommendation
      statement: "Mango tolerates diverse sand, loam, limestone, and heavy soils across pH 5.5–7.5 if well-drained, but does not tolerate standing floodwater and requires raised beds or planting mounds (2–3 ft high by 4–10 ft wide) where water tables rise."
      quantity:
        property: soil_ph
        min: 5.5
        max: 7.5
        unit: pH
      evidence:
        - source_id: ctahr-hc2
          relation: supports
          locator: "Soil"
        - source_id: uf-mg216
          relation: supports
          locator: "Soils and Planting"
    - id: sap-urushiol-and-smoke-hazard
      kind: recommendation
      statement: "Mango sap, peel, leaves, stems, and wood contain alkylresorcinols/5-resorcinols ('mangol') structurally related to poison ivy urushiol; fresh pedicel sap causes chemical sapburn on fruit skin and delayed allergic contact dermatitis in sensitized people, and mango wood must never be burned in fireplaces or cooking fires because the smoke carries severely irritating compounds."
      evidence:
        - source_id: pmc-mango-dermatitis
          relation: supports
          locator: "Allergen chemistry and exposure management"
        - source_id: morton-mango
          relation: supports
          locator: "Toxicity and Sap Burn"
        - source_id: qld-mango-harvest
          relation: supports
          locator: "Harvesting and De-sapping"
---

# Mango (*Mangifera indica* L.)

Mango (*Mangifera indica*, Anacardiaceae) is a long-lived tropical evergreen fruit tree prized for aromatic drupes spanning fiberless dessert cultivars and fibrous culinary types.[^grin-mangifera-indica][^uf-mg216][^morton-mango] Reliable fruit production depends on arresting winter/late-dry-season vegetative growth so mature resting shoots differentiate into terminal panicles rather than leafy flushes, keeping humid-weather **anthracnose** and dry-spring **powdery mildew** off tender flowers, and controlling toxic pedicel latex during harvest.[^uf-mg216][^uf-stlucie-disease][^qld-mango-harvest]

## Crop quick reference

| Aspect | Summary guidance & thresholds | Primary procedures / details |
| :--- | :--- | :--- |
| **Material** | *Mangifera indica* L. (`Anacardiaceae`): grafted trees on tolerant rootstocks (e.g., polyembryonic `'Turpentine'` for calcareous/alkaline soils); monoembryonic Indian types (higher blush, must be grafted) vs polyembryonic Indochinese types (often true from nucellar seed; higher anthracnose tolerance in lines like `'Fairchild'` or `'Carrie'`).[^grin-mangifera-indica][^uf-mg216][^ctahr-hc2] | [Establish, prune, and fertilize mango](../procedures/establish-mango.md#cultivars-and-rootstocks) |
| **Site / Soil / pH** | Full sun (`>8 h` open exposure); frost-sensitive (young trees injured `29–30 °F`, mature wood `<25 °F`, bloom/fruitlets `<40 °F`). Wide soil tolerance (`pH 5.5–7.5`) across sand, loam, or limestone if flooded water drains freely; build `2–3 ft × 4–10 ft` mounds on low ground.[^uf-mg216][^ctahr-hc2] | [Establish, prune, and fertilize mango](../procedures/establish-mango.md#site-mound-and-spacing) |
| **Planting / Spacing** | Space standard grafted yard trees **`25–30+ ft`** apart (away from roofs/powerlines), or maintain managed open-center **compact canopies (`12–15 ft` high)** using narrower commercial/home spacings (`~10–15 ft` with strict annual post-harvest heading).[^uf-mg216] | [Establish, prune, and fertilize mango](../procedures/establish-mango.md#site-mound-and-spacing) |
| **Care / Nutrition / Pruning** | Withhold irrigation `2+ mo` from flush maturation until flowering to favor blooms; avoid excess N on bearing trees (`0` N or very low N with `K` e.g., `6-3-16` / `0-0-22` + chelated `FeEDDHA` on high-pH rock). Prune right after harvest behind growth nodes to cap height and open the center while avoiding deep cuts or high leaf N (`>1.4%`) that trigger vegetative flushes.[^uf-mg216][^ctahr-hc2] | [Establish, prune, and fertilize mango](../procedures/establish-mango.md#prebloom-stress-nutrition-pruning) |
| **Diagnostics / Investigate** | **Anthracnose** (*Colletotrichum gloeosporioides*): rain-driven dark blotches on new panicles, tear-stain fruit streaks, and postharvest black rot vs **Powdery mildew** (*Oidium mangiferae*): cool dry-spring white dusty powder coating flowers/small fruit (`<20%` fruit set). **Mango malformation** (*Fusarium mangiferae*): stunted, crowded "witches'-broom" panicles—prune & destroy cleanly. **Soft-nose / jelly-seed**: over-mature fruit + excess N on low-Ca acid sand.[^uf-mg216][^uf-stlucie-disease][^morton-mango] | [Establish, prune, and fertilize mango](../procedures/establish-mango.md#bloom-disease-and-diagnostics) |
| **Harvest & Storage** | `100–150 days` bloom-to-maturity: pick when shoulders fill/rise above the stem insertion, beak/nose fills, skin blush deepens, internal flesh around the seed turns light yellow, or commercial dry matter reaches `>=14%`. Leave `4 in` stem initially or de-sap upside-down / in detergent wash; ripen off-tree at **`68–75 °F`**; store unripe green fruit **above `50–55 °F`** to prevent chilling gray/scald injury.[^uf-mg216][^qld-mango-harvest][^morton-mango] | [Harvest, de-sap, ripen, and store mango](../procedures/harvest-mango.md#maturity-indicators) |
| **Safety / Toxins** | Anacardiaceae latex (`5-resorcinols` / mangol, cross-reactive with poison ivy **urushiol**) spurts from freshly snapped stems: burns mango peel ("sappy fingers"), triggers delayed weeping contact dermatitis in sensitized handlers, and makes burning mango wood or prunings hazardous.[^pmc-mango-dermatitis][^morton-mango][^qld-mango-harvest] | [Harvest, de-sap, ripen, and store mango](../procedures/harvest-mango.md#desapping-and-urushiol-safety) |
| **Sources & Gaps** | Grounded in UF/IFAS (`MG216`, St. Lucie), UH CTAHR (`HC-2`, `PD-48`, `F&N-43`), Qld DPI / Business Qld / AMIA (`Bally 2000`), Morton, USDA GRIN, and PMC dermatology reviews. Regional `KNO3`/paclobutrazol induction laws and small-plot hot-water bath precision need local adaptation checks. | [Mango Research Notes](../sources/mango-research.md) |

## Horticultural biology and canopy strategy

<a id="taxonomy-and-embryony-races"></a>
Domesticated *Mangifera indica* separates broadly into two horticultural races.[^grin-mangifera-indica][^uf-mg216][^ctahr-hc2] **Indian (monoembryonic) cultivars** bear a single zygotic embryo per seed, do not come true from seed, tend toward brilliant red skin blush and pronounced dry-season flowering requirements, and often show higher susceptibility to flower anthracnose in humid summers.[^uf-mg216][^morton-mango] **Indochinese / Southeast Asian (polyembryonic) cultivars** produce multiple clonal nucellar embryos alongside or instead of the sexual embryo, commonly grow true to type from seed (notably Florida `'Turpentine'` rootstock and `'Nam Doc Mai'`), often display green-to-yellow skin at maturity, and include selections with useful floral resistance to damp weather such as `'Fairchild'` and `'Carrie'`.[^uf-mg216][^ctahr-hc2]

<a id="climate-and-prebloom-dryness"></a>
Mangoes establish deep vertical roots plus dense lateral feeder roots concentrated in the upper `10–30 cm` out toward the dripline, making established trees moderately drought-resilient while highly sensitive to freezing temperatures: young trees suffer damage around `29–30 °F`, mature scaffolds are injured below `25 °F`, and open panicles or pea-sized fruitlets abort below `40 °F`.[^uf-mg216][^ctahr-hc2] Equally critical is seasonal growth rest: mango initiates flower buds when mature terminal stems pause vegetative flushing after exposure to cool night temperatures or `2+ months` of drier weather before flowering.[^uf-mg216][^ctahr-hc2]

<a id="soil-drainage-and-ph"></a>
Across sands, rich loams, heavy clays, and oolitic limestone (`pH 5.5–7.5`), trees tolerate surprisingly infertile soil once aerated, yet prolonged flooding kills roots and favors stress decline.[^uf-mg216][^ctahr-hc2] Planting onto wide `2–3 ft × 4–10 ft` raised mounds in high-water-table yards keeps active feeder roots oxygenated, while calcareous alkaline soils require rootstocks such as `'Turpentine'` paired with foliar micronutrients and soil `FeEDDHA` iron chelates.[^uf-mg216]

<a id="sap-urushiol-and-smoke-hazard"></a>
As a close relative of poison ivy and cashew within Anacardiaceae, mango concentrates phenolic `5-resorcinols` (often called **mangol**) inside stems, sap ducts, leaves, and fruit skins.[^pmc-mango-dermatitis][^morton-mango] Snapping a mango stem releases acidic latex under pressure that eats brown-black "tear" blemishes into the peel (`sapburn`) and triggers severe urushiol-type allergic contact dermatitis (`8–12 h` erythematous rash escalating to vesicles by `72 h`) on bare hands or lips; likewise, mango wood and cleared prunings must never be burned for firewood or grilling because airborne smoke carries volatile irritants.[^pmc-mango-dermatitis][^morton-mango][^qld-mango-harvest]

## Related procedures and sources

- [Establish, prune, withhold pre-bloom water, fertilize, and diagnose mango](../procedures/establish-mango.md)
- [Harvest at physiological maturity, de-sap, prevent sapburn, and ripen mango](../procedures/harvest-mango.md)
- [Mango source research and evidence synthesis](../sources/mango-research.md)

[^grin-mangifera-indica]: [USDA-ARS GRIN-Global — Mangifera indica L. taxonomy (id=23351)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=23351).
[^uf-mg216]: [UF/IFAS Extension (MG216 / HS2) — Mango Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG216/pdf).
[^morton-mango]: [Julia F. Morton, Fruits of Warm Climates — Mango](https://hort.purdue.edu/newcrop/morton/mango_ars.html).
[^ctahr-hc2]: [University of Hawaii CTAHR (HC-2) — Growing Mango in Hawaii](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/HC-2.pdf).
[^uf-stlucie-disease]: [UF/IFAS St. Lucie Extension — Managing Anthracnose and Powdery Mildew on Mango Tree](https://blogs.ifas.ufl.edu/stlucieco/2024/03/13/managing-anthracnose-and-powdery-mildew-on-mango-tree/).
[^qld-mango-harvest]: [Business Queensland — Harvesting and Packing Mangoes](https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/crops/fruit-veg/mango/harvest).
[^pmc-mango-dermatitis]: [Yoo & Carius (2019), Clinical Practice and Cases in Emergency Medicine — Mango Dermatitis (PMC6861053)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6861053/).
