---
type: Procedure
title: "Harvest, test maturity, ripen, and diagnose avocado"
description: "Confirm avocado physiological maturity with dry-matter testing, seed-coat browning, and cultivar oil/weight cues before clipping with short stems, store unripe fruit within race-safe temperature floors, ripen off-tree, diagnose Phytophthora vs laurel wilt and nutrient disorders, and prevent animal persin exposure."
status: draft
sources:
  - id: uf-mg213
    title: "UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG213/pdf
  - id: uf-crec-avocado
    title: "UF/IFAS Citrus Research and Education Center — Avocado Specialty Crop Overview"
    resource: https://crec.ifas.ufl.edu/extension/specialty-crops/Avocado/
  - id: ucr-dry-matter
    title: "UC Riverside Avocado Variety Collection — Avocado Dry Matter Maturity Testing"
    resource: https://avocado.ucr.edu/dry-matter
  - id: uc-ipm-avocado
    title: "UC IPM — Avocado Pest Management Guidelines"
    resource: https://ipm.ucanr.edu/agriculture/avocado/
  - id: uc-ipm-root-rot
    title: "UC IPM — Phytophthora Root Rot of Avocado"
    resource: https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/
  - id: uc-ipm-culture
    title: "UC IPM — Cultural Tips for Growing Avocado"
    resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/
  - id: ucanr-303453
    title: "UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management"
    resource: https://ucanr.edu/sites/default/files/2019-05/303453.pdf
  - id: morton-avocado
    title: "Purdue NewCROP / Morton (1987) — Avocado (Persea americana)"
    resource: https://hort.purdue.edu/newcrop/morton/avocado_ars.html
  - id: merck-persin
    title: "Merck Veterinary Manual — Avocado (Persea spp.) Toxicosis in Animals"
    resource: https://www.merckvetmanual.com/toxicology/food-hazards/avocado-persea-spp-toxicosis-in-animals
  - id: aspca-avocado
    title: "ASPCA — The Scoop on Avocado and Your Pets"
    resource: https://www.aspca.org/news/scoop-avocado-and-your-pets
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: maturity-dry-matter-test
      kind: recommendation
      statement: "Verify physiological maturity before bulk harvesting rather than judging fruit size or green peel alone: for oil-rich California/subtropical cultivars, sample fruit dry weight (microwave dry-matter percentage >=21 percent recommended for peak Fuerte/Hass eating quality vs. 8 percent minimum oil law floor) and check that the seed coat has turned thin, brown, and papery rather than thick white and fleshy; for low-oil Florida West Indian cultivars (3–15 percent oil), harvest largest fruits first across cultivar calendar/weight windows and countertop-ripen a test fruit for 3–8 days."
      quantity:
        property: microwave_dry_weight_benchmark
        value: 21
        unit: percent
      applicability:
        conditions: "Prolonged flowering sets multiple cohorts on the same tree; immature fruit never soften to rich buttery texture and instead shrivel or stay rubbery."
      evidence:
        - source_id: ucr-dry-matter
          relation: supports
          locator: "Dry Matter Measurement / Seed Coat"
        - source_id: morton-avocado
          relation: supports
          locator: "Maturity and Harvesting"
        - source_id: uf-mg213
          relation: supports
          locator: "Harvest / Fruit Maturity"
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Harvesting"
    - id: clip-and-temperature-ripening
      kind: recommendation
      statement: "Clip mature avocados with shears or a pole picker leaving a short stem stub intact (preventing stem-scar fungal entry), hold unpicked excess fruit on the tree rather than picking everything at once, ripen hard mature fruit at 60–75 °F for 3–8 days, and observe race-dependent cold floors if refrigerating unripe fruit—no colder than 55 °F for West Indian cultivars versus 40–45 °F for Guatemalan/Mexican cold-hardy cultivars."
      quantity:
        property: west_indian_minimum_storage_temp
        value: 55
        unit: degF
      applicability:
        conditions: "Temperatures below the race threshold cause internal grayish-brown mesocarp chilling injury and erratic failure to soften."
      evidence:
        - source_id: uc-ipm-culture
          relation: supports
          locator: "Harvesting"
        - source_id: uf-mg213
          relation: supports
          locator: "Harvest / Storage"
        - source_id: morton-avocado
          relation: supports
          locator: "Maturity and Harvesting / Storage"
    - id: investigate
      kind: recommendation
      statement: "Diagnose avocado decline by inspecting below-ground feeder roots, sapwood streaks, and foliage patterns before applying fertilizers or fungicides: Phytophthora cinnamomi root rot shows blackened, brittle, decayed feeder roots under pale drooping leaves in wet soil (manage with gypsum, coarse mulch, clonal stocks, and foliar/injected FRAC 33 phosphonates at 3/4 flush hardening); laurel wilt (Raffaelea lauricola) shows rapid sectoral wilting, black beetles/frass toothpicks, and dark streaky outer sapwood; ASBVd shows sunken yellow/reddish fruit streaks; and marginal brown tipburn signals chloride/salt accumulation requiring deep leaching."
      applicability:
        conditions: "Distinguish salt tipburn (necrotic older leaf margins with dry tips) from calcareous Fe chlorosis (green veins on pale yellow young leaves) and cercospora/scab fruit lesions (dry angular spots later breached by Colletotrichum anthracnose during ripening)."
      evidence:
        - source_id: uc-ipm-root-rot
          relation: supports
          locator: "Symptoms / Chemical Control / Flush Timing"
        - source_id: ucanr-303453
          relation: supports
          locator: "Root Rot vs Drought Symptoms"
        - source_id: uf-crec-avocado
          relation: supports
          locator: "Laurel Wilt Disease"
        - source_id: uc-ipm-avocado
          relation: supports
          locator: "Sunblotch Viroid / Diseases / Abiotic"
        - source_id: uf-mg213
          relation: supports
          locator: "Diseases / Nutrient Deficiencies"
    - id: persin-and-handling-safety
      kind: recommendation
      statement: "Keep fallen fruit, prunings, fresh leaves, and discarded pits strictly fenced or bagged away from caged birds, livestock (goats, cattle, horses, sheep), rodents, and dogs due to persin toxicosis and pit gastrointestinal obstruction."
      applicability:
        conditions: "Wear gloves when harvesting high-limb fruit to prevent fingernail skin scratches that turn black during off-tree ripening, and wipe pruning shears with bleach/disinfectant between trees to halt ASBVd transmission."
      evidence:
        - source_id: merck-persin
          relation: supports
          locator: "Clinical Findings / Key Points"
        - source_id: aspca-avocado
          relation: supports
          locator: "Animal Exposure Guidance"
        - source_id: morton-avocado
          relation: supports
          locator: "Toxicity / Harvesting"
        - source_id: uc-ipm-avocado
          relation: supports
          locator: "Sanitation"
  relations:
    - predicate: applies_to
      target: /crops/avocado.md
---

# Harvest, test maturity, ripen, and diagnose avocado

Judge internal maturity rather than waiting for fruit to drop, clip with stems intact, ripen off the tree, separate root/vascular diseases from salt stress, and manage animal toxins on [avocado](../crops/avocado.md).

## Testing physiological maturity and avoiding premature harvests

<a id="maturity-dry-matter-test"></a>
Avocados hold mature on the branch for weeks to months because a stem inhibitor blocks ripening until picked, yet extended bloom produces mixed-age fruit across one canopy.[^morton-avocado][^ucr-dry-matter] Pick the largest full-grown fruits first and confirm maturity before harvesting the tree:

- **Dry-matter & seed-coat check (Guatemalan, Mexican, and Hass-type):** Shave thin flesh strips and dry in a microwave/dehydrator per UC Riverside instructions to measure percent dry matter (`~21%` dry weight recommended for peak `'Fuerte'`/`'Hass'` eating quality above California's `8%` legal oil floor), and slice open one sample fruit—mature seeds wear a **thin, brown, papery seed coat** loose from the cavity rather than a thick fleshy white coat.[^ucr-dry-matter][^morton-avocado]
- **Size/weight & countertop test (West Indian and Florida hybrids):** Because West Indian cultivars contain only `3–10%` oil (`3–15%` across Florida classes), follow cultivar calendar/size benchmarks and test-pick 1–2 largest fruits to verify they soften smoothly on the counter within `3–8 days` instead of turning rubbery and shriveled.[^uf-mg213][^morton-avocado]

## Clipping, on-tree holding, off-tree ripening, and storage floors

<a id="clip-and-temperature-ripening"></a>
1. **Clip with a short stem stub:** Use bypass pruners or a cloth-bagged picking pole to clip fruit leaving a short stem button (`~1/4 in`), wearing cotton gloves so fingernails do not gouge thin skin; never pull stems out prematurely or let dropped fruit bruise.[^uc-ipm-culture][^morton-avocado]
2. **Hold excess crop on the tree and ripen warm:** Pick only what you plan to eat over the next week or two; ripen hard mature fruit at **`60–75 °F`** (`3–8 days`, faster near bananas/apples emitting ethylene) and then chill ripe fruit for several days.[^uf-mg213][^morton-avocado]
3. **Respect race-specific cold-storage limits:** Never refrigerate unripe **West Indian** fruit below **`55 °F`**, and keep hardier Guatemalan/Mexican types at **`40–45 °F`** maximum (`2 weeks`) to prevent gray-brown internal mesocarp chilling injury.[^uf-mg213][^morton-avocado]

## Field diagnostics: root rot, laurel wilt, viroids, and salt burn

<a id="investigate"></a>
Check roots, vascular wood, and leaf margins before treating decline:

- **Black brittle roots in wet soil (*Phytophthora cinnamomi*):** If foliage turns pale yellow-green, droops despite wet soil, and sheds leaving exposed branches and tiny fruit, dig beneath the mulch line: healthy feeder roots are creamy white and firm, whereas *Phytophthora*-infected feeder roots are black, brittle, and slough off.[^ucanr-303453][^uc-ipm-root-rot] Correct drainage/mulch/gypsum first, and where approved apply FRAC 33 phosphonate treatments timed when spring/summer flushes reach `3/4` leaf hardening (typically May and August in California).[^uc-ipm-root-rot]
- **Rapid sectoral wilt + dark sapwood streaking (**laurel wilt**, SE US):** Wilted green leaves hanging dry on dying limbs accompanied by sawdust/frass toothpick tubes from tiny ambrosia beetles and dark streaky outer xylem require immediate quarantine/Extension verification and rapid tree destruction/chipping rather than moving firewood.[^uf-crec-avocado]
- **Sunblotch viroid (ASBVd) & stem/leaf spots:** Depressed yellow, white, or reddish streaks along twigs and sunken discolored fruit grooves signal ASBVd—remove infected trees and bleach-sanitize blades between trees.[^uc-ipm-avocado][^morton-avocado] Angular brown cercospora leaf/fruit spots (`Pseudocercospora purpurea`) or raised corky scab lesions allow *Colletotrichum gloeosporioides* **anthracnose** to flare into dark, pink-spored flesh rot as fruit softens.[^uf-mg213][^morton-avocado]
- **Salt tipburn vs Fe chlorosis:** Crispy brown leaf tips/margins indicate root-zone chloride/salt accumulation needing deep periodic leaching irrigation, whereas bright yellow young leaves with green veins on alkaline ground indicate iron deficiency needing `FeEDDHA 138` chelates.[^uf-mg213][^uc-ipm-avocado]

## Persin toxicosis and orchard cleanup safety

<a id="persin-and-handling-safety"></a>
<a id="persin-and-handling-safety-note"></a>Do not feed avocado leaves, prunings, bark, peels, or pits to animals or graze goats, sheep, horses, or cattle beneath orchard trees: persin triggers fatal myocardial injury in caged birds (budgerigars killed by `8.7 g` fruit within `48 h`) and severe sterile mastitis (`75%` milk drop within `24 h`) or fatal cardiac necrosis in lactating goats (`20–30 g leaves/kg`), cattle, horses, and rabbits.[^merck-persin][^aspca-avocado][^morton-avocado] Keep dropped fruit and intact pits out of dogs' reach to prevent GI vomiting/diarrhea and esophageal or intestinal pit obstruction.[^merck-persin][^aspca-avocado]

[^uf-mg213]: [UF/IFAS Extension (MG213 / CIR1034) — Avocado Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG213/pdf).
[^uf-crec-avocado]: [UF/IFAS Citrus Research and Education Center — Avocado Specialty Crop Overview](https://crec.ifas.ufl.edu/extension/specialty-crops/Avocado/).
[^ucr-dry-matter]: [UC Riverside Avocado Variety Collection — Avocado Dry Matter Maturity Testing](https://avocado.ucr.edu/dry-matter).
[^uc-ipm-avocado]: [UC IPM — Avocado Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/avocado/).
[^uc-ipm-root-rot]: [UC IPM — Phytophthora Root Rot of Avocado](https://ipm.ucanr.edu/agriculture/avocado/phytophthora-root-rot/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Avocado](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-avocado/).
[^ucanr-303453]: [UCCE San Diego / Bender — Phytophthora Root Rot of Avocado Management](https://ucanr.edu/sites/default/files/2019-05/303453.pdf).
[^morton-avocado]: [Purdue NewCROP / Morton (1987) — Avocado (Persea americana)](https://hort.purdue.edu/newcrop/morton/avocado_ars.html).
[^merck-persin]: [Merck Veterinary Manual — Avocado (Persea spp.) Toxicosis in Animals](https://www.merckvetmanual.com/toxicology/food-hazards/avocado-persea-spp-toxicosis-in-animals).
[^aspca-avocado]: [ASPCA — The Scoop on Avocado and Your Pets](https://www.aspca.org/news/scoop-avocado-and-your-pets).
