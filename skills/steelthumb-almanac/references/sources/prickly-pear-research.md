---
type: Source
title: 'Prickly Pear Research Notes: Non-Climacteric Fruit vs. Vegetable Timing, Chilling Floors, and Knowledge Gaps'
description: 'Source ledger for Opuntia ficus-indica fruit crops (tunas) synthesizing FAO/ICARDA 2017 Cactus Pear manual, UCANR, UA Campus Arboretum, UF/IFAS Gardening Solutions, NCSU, ICRAF, Tropical Forages, GRIN-Global, and PMC10096643.'
status: draft
sources:
- id: grin_ofi
  title: 'Opuntia ficus-indica (L.) Mill. - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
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
  claims:
  - id: pp-src-salinity-and-clay-split
    kind: descriptive
    statement: 'Tropical Forages lists Opuntia ficus-indica as non-salinity-tolerant in clay/lowland settings (<15-20% clay ceiling), whereas University of Arizona field trials demonstrate elevated survival (61% vs 45%) under saline field moisture when cladodes are elevated onto sharply drained sandy ridges.'
    applicability:
      conditions: 'Evaluating cactus pear performance in arid saline soils'
    evidence:
    - source_id: tropfor_ofi
      relation: supports
      locator: '<15-20% clay ceiling and salinity sensitivity note'
    - source_id: ua_arb_ofi
      relation: qualifies
      locator: 'Ridge/mound survival improvement from 45% to 61% under saline moisture'
  - id: pp-src-whole-vs-peeled-storage
    kind: descriptive
    statement: 'FAO postharvest guidelines warn that intact cactus pear fruit suffers peel chilling injury below 10-12 C (advising 8-12 C whole storage within a 3-4 week limit), whereas ready-to-eat peeled pulp cuts require colder refrigeration because the juice exhibits low pH buffering (0.05-0.18% acidity, pH 5.3-7.1).'
    applicability:
      conditions: 'Whole-fruit orchard cold chain vs. fresh-cut kitchen storage'
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: 'Chilling injury <10-12 C vs 8-12 C intact storage and peeled cold storage contrast'
    - source_id: pmc_ofi_rev
      relation: supports
      locator: '3-4 week shelf limit, pH 5.3-7.1, 0.05-0.18% citric acid eq.'
---
This source ledger compiles 9 verified HTTP 200 primary sources supporting fruit-crop [prickly pear](../crops/prickly-pear.md) (*Opuntia ficus-indica*) establishment, glochid safety, and postharvest quality.

## Inspected Primary Sources

1. **Taxonomic & Agronomy Core (`grin_ofi`, `fao_2017`, `icraf_ofi`, `tropfor_ofi`):** Document *O. ficus-indica* nomenclature, ploidy diversity, `< 15–20%` clay drainage limits, orchard row widths (`4–6 × 1.5–4 m` or `5–7 × 1–2 m`, `<= 1.8 m` height cap), Sicilian ***scozzolatura*** flower-flush stripping (`<= 25%` spring cladodes retained + `50–80 mm` FDP irrigations), **cottony cochineal (*Dactylopius opuntiae*)** vs. dye *D. coccus*, and noxious-weed regulation of naturalized spiny forms in Australia/South Africa.[^grin_ofi][^fao_2017][^icraf_ofi][^tropfor_ofi]
2. **North American Arid & Humid Extension (`ucanr_ofi`, `ua_arb_ofi`, `uf_gd_ofi`, `ncsu_ofi`):** Detail `10–14 d` (`1–2 wk`) upright cladode callusing, `1–2 in` ridge depth (`45% → 61%` mound survival gain), **east–west broad face orientation**, stone bracing, `~1 mo` dry root strike, **zero-N (`0-10-0` / `0-10-10`) fruit fertilization vs. manure inhibiting bloom**, non-climacteric twist harvest, tongs + flame singeing safety (`slippery heated skin`), and *Cactoblastis* / root-rot identification.[^ucanr_ofi][^ua_arb_ofi][^uf_gd_ofi][^ncsu_ofi]
3. **Fruit Composition & Postharvest (`pmc_ofi_rev`, `fao_2017`):** Establish **`110–120 d`** ripening window, `80–200 g` weight, `>= 14 °Brix`, **`0.05–0.18%` acidity (`pH 5.3–7.1`)**, `3–4 wk` storage cap, calm-morning PPE harvesting, brushing tunnels, and whole-fruit **`8–12 °C`** cold ceiling avoiding `< 10–12 °C` chilling scald and pitting.[^pmc_ofi_rev][^fao_2017]

## Preserved Divergences & Knowledge Gaps

- <a id="pp-src-salinity-and-clay-split"></a>**Salinity & ridge-drainage interaction:** Lowland/forage compendia flag *O. ficus-indica* as salinity-intolerant, whereas Arizona trials show mounded/ridged drainage (`45% → 61%` survival) sharply improves establishment in saline arid moisture; we prescribe elevated coarse-sand ridges wherever salinity or heavy subsoil exists.[^tropfor_ofi][^ua_arb_ofi]
- <a id="pp-src-whole-vs-peeled-storage"></a>**Whole-fruit vs. peeled refrigeration:** Intact whole tunas belong at **`8–12 °C`** to evade chilling pitting (`< 10–12 °C`), while minimally processed peeled flesh (`pH 5.3–7.1`) spoils fast at moderate temperatures and must be kept crisp-cold for short fresh service.[^fao_2017][^pmc_ofi_rev]
- **Unresolved gaps:** Precise cultivar-by-cultivar chilling injury threshold curves (`5 °C` vs. `10 °C`) across green (`'Bianca'`), yellow (`'Gialla'`), and purple (`'Rossa'`) clones, plus home-kitchen quantitative `°Brix`-by-hand-lens correlations remain open for field testing.

[^grin_ofi]: USDA-ARS GRIN-Global Taxonomy, *Opuntia ficus-indica* (L.) Mill. Taxon `#25840` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ua_arb_ofi]: University of Arizona Campus Arboretum, *Opuntia ficus-indica* (`https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891`).
[^uf_gd_ofi]: UF/IFAS Gardening Solutions, *Prickly Pear* (`https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/`).
[^ncsu_ofi]: North Carolina State Extension Plant Toolbox, *Opuntia* spp. (`https://plants.ces.ncsu.edu/plants/opuntia/`).
[^icraf_ofi]: World Agroforestry (ICRAF) Agroforestree Database 4.0, *Opuntia ficus-indica* (`https://apps.worldagroforestry.org/treedb/AFTPDFS/Opuntia_ficus-indica.PDF`).
[^pmc_ofi_rev]: M. Martins, M. H. Ribeiro, and C. M. M. Almeida, *Physicochemical, Nutritional, and Medicinal Properties of Opuntia ficus-indica (L.) Mill. and Its Main Agro-Industrial Use: A Review*, *Foods* / `PMC10096643` (2023) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC10096643/`).
[^tropfor_ofi]: Tropical Forages, *Opuntia ficus-indica* (`https://tropicalforages.info/text/entities_app/opuntia_ficusindica.htm`).
