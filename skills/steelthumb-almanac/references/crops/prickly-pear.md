---
type: Crop
title: Prickly Pear (Opuntia ficus-indica Fruit)
description: 'Arid-adapted CAM cactus crop grown specifically for sweet, low-acid tunas (cactus pears); separates fruiting orchard nutrition and twist-harvesting from vegetable nopalitos while enforcing cladode curing, chilling-injury limits, and glochid safety.'
status: draft
sources:
- id: grin_ofi
  title: 'Opuntia ficus-indica (L.) Mill. - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840'
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: ua_arb_ofi
  title: 'Opuntia ficus-indica Profile - University of Arizona Campus Arboretum'
  resource: 'https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891'
- id: uf_gd_ofi
  title: 'Prickly Pear - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/'
- id: ncsu_ofi
  title: 'Opuntia Genus Profile - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/opuntia/'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
- id: icraf_ofi
  title: 'Opuntia ficus-indica - World Agroforestry (ICRAF) Agroforestree Database 4.0'
  resource: 'https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF'
- id: pmc_ofi_rev
  title: 'Physicochemical, Nutritional, and Medicinal Properties of Opuntia ficus-indica and Fruit Applications (PMC10096643)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10096643/'
- id: tropfor_ofi
  title: 'Opuntia ficus-indica Datasheet - Tropical Forages'
  resource: 'https://tropicalforages.info/text/entities_app/opuntia_ficusindica.htm'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Opuntia ficus-indica
  crop_category: fruit-and-nut
  claims:
  - id: prickly-pear-cured-cladode-orient
    kind: recommendation
    statement: 'Establish Opuntia ficus-indica fruit plants from mature cladodes (>=6 months old) upright-cured 10-14 days in dry shade before setting 1-2 in deep into sharply drained sandy ridges (<15-20% clay), orienting broad pad faces east-west (thin edges north-south) and withholding irrigation for ~1 month until roots strike.'
    applicability:
      conditions: 'Field orchards, arid mounds, and rock-braced dryland plantings'
    quantity:
      property: pad_curing_duration
      unit: d
      min: 10
      max: 14
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '6 mo cladodes, 1-2 wk callus, 1 in deep east-west orientation, 1 mo dry rest'
    - source_id: ua_arb_ofi
      relation: supports
      locator: '10-14 d curing, 1-2 in depth, mound survival boost (61% vs 45%), rock brace'
    - source_id: tropfor_ofi
      relation: supports
      locator: '<15-20% clay drainage ceiling'
  - id: prickly-pear-fruit-brix-no-nitrogen
    kind: recommendation
    statement: 'Manage Opuntia ficus-indica fruit orchards with wide hedgerow spacing (4-6 m between rows, 1.5-4 m in row) and zero-nitrogen phosphorus/potassium feeds (e.g. 0-10-0 or 0-10-10 in late winter) rather than vegetative manure, harvesting non-climacteric tunas 110-120 days post-bloom only after peel colors fully (>=14 Brix, pH 5.3-7.1) and glochids begin shedding.'
    applicability:
      conditions: 'Fruit tuna crops (distinguished from nitrogen-fed tender nopal-pads)'
    quantity:
      property: minimum_fruit_brix
      unit: degBrix
      value: 14
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '0-10-0/0-10-10 no-nitrogen feeding and post-pick non-ripening Brix loss'
    - source_id: ua_arb_ofi
      relation: supports
      locator: '0-10-0 late winter fruit feed vs manure inhibiting fruiting'
    - source_id: pmc_ofi_rev
      relation: supports
      locator: '110-120 d development, >=14 Brix, low acidity (0.05-0.18%, pH 5.3-7.1), 80-200 g'
    - source_id: fao_2017
      relation: supports
      locator: 'Fruit orchard spacing (CA 1.5-4 x 4-6 m), <=1.8 m height, scozzolatura option'
  - id: prickly-pear-glochid-chill-split
    kind: recommendation
    statement: 'Harvest tunas in calm morning humidity wearing heavy gloves, tongs, and safety glasses by twisting cleanly off cladodes without tearing the stem, remove barbed glochids by brushing, flame-singeing, or peeling before rinsing, and store whole fruit at 8-12 C rather than colder refrigerator temps that induce peel chilling injury.'
    applicability:
      conditions: 'Harvest, kitchen de-glochid prep, and fresh whole-fruit storage'
    quantity:
      property: minimum_safe_storage_temp
      unit: degC
      min: 8
      max: 12
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: 'Calm humid morning harvest, PPE eye/glove shield, brush tunnels, <10-12 C chilling injury'
    - source_id: uf_gd_ofi
      relation: supports
      locator: 'Tongs, bag containment, flame singe slipperiness warning, rinse order'
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Twist-off harvest preventing base tear'
    - source_id: ncsu_ofi
      relation: supports
      locator: 'Glochid skin/eye/mucous irritation hazard'
---
# Prickly Pear (*Opuntia ficus-indica* Fruit)

**Crop-Mode Separation:** This profile covers *Opuntia ficus-indica* (L.) Mill. (`Cactaceae`) cultivated specifically for its sweet, colorful reproductive berries (**tunas** or cactus pears; `pH 5.3–7.1`, `>= 14 °Brix`).[^grin_ofi][^pmc_ofi_rev] For immature vegetative stem harvesting (`nopalitos`, which require opposite high-nitrogen feeding, dense bed spacing, and diurnal CAM malic-acid timing), see [Nopal Pads](../crops/nopal-pads.md).

## Seed-Packet Quick Reference

| Aspect | Summary Guidance | Reference |
| --- | --- | --- |
| **Material** | Arborescent CAM cactus (`3–5 m` wild, kept **`<= 1.8 m`** pruned; *inermis* spineless fruit cvs `'Gialla'`, `'Rossa'`, `'Bianca'`, `'Burbank Spineless'`, `'Sweet Purple'`/`'Crimson'`). **Always retains microscopic barbed glochids on fruit.** | [`#prickly-pear-cured-cladode-orient`](#prickly-pear-cured-cladode-orient), [Establish Prickly Pear](../procedures/establish-prickly-pear.md) |
| **Site, Soil & pH** | Unshaded full sun (`zero shade tolerance`); crisp drainage (`< 15–20%` clay, sandy/rocky ridges raise survival **`45% → 61%`**); wide soil **`pH ~4.5–8.5`**; rainfall `150–800 mm`. Typical cold limit **`~20 °F`** (some cvs `10–30 °F`, USDA Zones 9–12). | [`#prickly-pear-cured-cladode-orient`](#prickly-pear-cured-cladode-orient), [Establish Prickly Pear](../procedures/establish-prickly-pear.md) |
| **Planting & Spacing** | Air-cure `>= 6 mo` pads upright **`10–14 days`** (`1–2 wk`); set **`1–2 in` deep** (`broad faces east–west, thin edge north–south`), brace with stones, **no water ~1 mo**. Orchard spacing **`1.5–4 m` in rows `4–6 m` apart** (`1.8 m` equipment lane); fruits in `1–2 yr` vs. `3–4 yr` from seed. | [`#prickly-pear-cured-cladode-orient`](#prickly-pear-cured-cladode-orient), [Establish Prickly Pear](../procedures/establish-prickly-pear.md) |
| **Care, Nutrition & Training** | Apply **no-nitrogen `0-10-0` / `0-10-10`** late winter to push flower buds (**avoid rich manure**, which suppresses fruit set and invites rot). Prune interiors for light; optional Sicilian ***scozzolatura*** strips spring flowers + excess spring pads (`leave <= 25%`) for higher-quality autumn tunas. | [`#prickly-pear-fruit-brix-no-nitrogen`](#prickly-pear-fruit-brix-no-nitrogen), [Establish Prickly Pear](../procedures/establish-prickly-pear.md) |
| **Diagnostics & Investigate** | **White cottony fuzz on pads?** Cottony cochineal (*Dactylopius opuntiae*) vs. true dye *D. coccus*—not powdery mildew. **Hollowing tunnels + orange frass/ooze?** Cactus moth (*Cactoblastis cactorum*). **Soft wet brown pad melt?** Overwatering / bacterial & fungal rots from overhead wetting. | [Harvest Prickly Pear](../procedures/harvest-prickly-pear.md) |
| **Harvest & Storage** | **Non-climacteric fruit:** matures **`110–120 days`** after bloom (`80–200 g`, `60–70%` pulp, **`>= 14 °Brix`**, `0.05–0.18%` citric acid); **twist cleanly** in calm humid morning air once glochids loosen and peel colors fully. Store whole **`8–12 °C`** (~`3–4 wk` limit); **colder storage below `10–12 °C` triggers chilling scald/pitting.** | [`#prickly-pear-fruit-brix-no-nitrogen`](#prickly-pear-fruit-brix-no-nitrogen), [`#prickly-pear-glochid-chill-split`](#prickly-pear-glochid-chill-split), [Harvest Prickly Pear](../procedures/harvest-prickly-pear.md) |
| **Safety & Biosecurity** | **Invisible barbed glochids** embed in fingers, eyes, and throats—wear leather/neoprene gloves, tongs, and safety glasses; **de-glochid via brush, careful flame singeing (watch tongs on slippery hot fruit), or pre-rinse peeling before biting.** Naturalized spiny strains can turn invasive (`declared weed in South Africa & Australia`). | [`#prickly-pear-glochid-chill-split`](#prickly-pear-glochid-chill-split), [Harvest Prickly Pear](../procedures/harvest-prickly-pear.md) |
| **Sources & Gaps** | 9 verified institutional/peer-reviewed sources (`GRIN-Global`, `FAO 2017`, `UCANR`, `UA Arboretum`, `UF/IFAS`, `NCSU`, `ICRAF`, `PMC10096643`, `Tropical Forages`). Gap: cultivar-specific chilling tolerance thresholds between `5 °C` and `10 °C`. | [Prickly Pear Research](../sources/prickly-pear-research.md) |

## Core Botanical & Management Evidence

- <a id="prickly-pear-cured-cladode-orient"></a>**Callusing, ridge drainage & east–west pad alignment:** *Opuntia ficus-indica* shallow roots spread `8–15 ft` (`only ~7%` of plant mass) and rot swiftly where clay exceeds **`15–20%`** or winter rain ponds; setting mature `>= 6-month` pads cured **`10–14 days`** (`cell walls seal by 48 h`) onto sandy/rocky mounds lifts saline survival from **`45%` to `61%`**.[^ucanr_ofi][^ua_arb_ofi][^tropfor_ofi][^pmc_ofi_rev] Planting **only `1–2 in` deep**, orienting wide pad faces **east–west**, anchoring with stones, and withholding water for **~1 month** suppresses basal black rot while eliminating single-side noon solar scorch.[^ucanr_ofi][^ua_arb_ofi]
- <a id="prickly-pear-fruit-brix-no-nitrogen"></a>**Zero-nitrogen fruit nutrition & non-climacteric Brix:** Unlike vegetable [nopal pads](../crops/nopal-pads.md) that thrive on nitrogen/manure, tuna crops require **low/no-nitrogen phosphorus fertilization (`0-10-0` / `0-10-10` in late winter)** so energy channels into reproductive buds rather than soft vegetative pads.[^ucanr_ofi][^ua_arb_ofi] Tunas (`80–200 g`, `60–70%` juicy seedy pulp, `177–357` hard seeds) do **not gain sugar after harvest**: pick only once peel colors evenly, floral receptacle flattens, glochids loosen, and soluble solids exceed **`14 °Brix`** (`110–120 d` post-bloom).[^pmc_ofi_rev][^ucanr_ofi][^tropfor_ofi][^fao_2017]
- <a id="prickly-pear-glochid-chill-split"></a>**Morning glochid control & chilling-injury line:** Work only in **calm, humid early mornings** (never gusty afternoons when airborne glochids enter eyes and lungs) wearing **safety glasses, thick gloves, and tongs**.[^fao_2017][^uf_gd_ofi][^ncsu_ofi] Because cactus pear is a low-acid (`pH 5.3–7.1`), subtropical berry with short ambient life (`~3–4 wk`), whole fruit chilled below **`10–12 °C`** quickly develops bronzed peel scald and sunken dark pits (`chilling injury`) followed by decay on warming—keep intact tunas near **`8–12 °C`** (only peeled ready-to-eat flesh drops colder for short windows).[^fao_2017][^pmc_ofi_rev]

## Linked Procedures & Research

- [Establish Prickly Pear](../procedures/establish-prickly-pear.md) — `10–14 d` cladode curing, east–west rock-braced mounding, wide orchard spacing, zero-N fertilization, and optional Sicilian *scozzolatura* autumn cropping.
- [Harvest, De-Glochid & Store Prickly Pear](../procedures/harvest-prickly-pear.md) — calm-morning PPE picking, twist-off stem protection, cochineal vs. *Cactoblastis* vs. root-rot triage, brush/flame/knife de-glochid workflows, and `8–12 °C` chilling avoidance.
- [Prickly Pear Research Ledger](../sources/prickly-pear-research.md) — inspected FAO, UC, UA, UF/IFAS, ICRAF, and PMC literature, regional salinity/spacing conflicts, and unresolved cold-chain gaps.

[^grin_ofi]: USDA-ARS GRIN-Global Taxonomy, *Opuntia ficus-indica* (L.) Mill. Taxon `#25840` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840`).
[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ua_arb_ofi]: University of Arizona Campus Arboretum, *Opuntia ficus-indica* (`https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891`).
[^uf_gd_ofi]: UF/IFAS Gardening Solutions, *Prickly Pear* (`https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/`).
[^ncsu_ofi]: North Carolina State Extension Plant Toolbox, *Opuntia* spp. (`https://plants.ces.ncsu.edu/plants/opuntia/`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^icraf_ofi]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Opuntia ficus-indica* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF`).
[^pmc_ofi_rev]: M. Martins, M. H. Ribeiro, and C. M. M. Almeida, *Physicochemical, Nutritional, and Medicinal Properties of Opuntia ficus-indica (L.) Mill. and Its Main Agro-Industrial Use: A Review*, *Foods* / `PMC10096643` (2023) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10096643/`).
[^tropfor_ofi]: Tropical Forages, *Opuntia ficus-indica* (`https://tropicalforages.info/text/entities_app/opuntia_ficusindica.htm`).
