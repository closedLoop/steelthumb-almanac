---
type: Source
title: 'Nopal Pads Research Notes: Morning vs. Afternoon CAM Harvest, Malic Acid vs. Calcium Oxalates, and Knowledge Gaps'
description: 'Source ledger for vegetable Opuntia ficus-indica cladodes (nopalitos) synthesizing FAO/ICARDA 2017, FAO Paper 169 physiological/cultivation chapters, SciELO Milpa Alta rot studies, USDA-ARS oxalate bioavailability work, UCANR, UA Arboretum, UF/IFAS, NCSU, and GRIN-Global.'
status: draft
sources:
- id: grin_ofi
  title: 'Opuntia ficus-indica (L.) Mill. - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840'
- id: fao_2017
  title: 'Crop Ecology, Cultivation and Uses of Cactus Pear (FAO / ICARDA 2017)'
  resource: 'https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content'
- id: fao_2001_phys
  title: 'Cactus (Opuntia spp.) as Forage - Nutritional & CAM Acidity Physiology (FAO Paper 169)'
  resource: 'https://www.fao.org/4/y2808e/y2808e0e.htm'
- id: fao_2001_cult
  title: 'Cactus (Opuntia spp.) as Forage - Propagation & Milpa Alta Cultivation (FAO Paper 169)'
  resource: 'https://www.fao.org/4/y2808e/y2808e0g.htm'
- id: scielo_nopal
  title: 'Production, Harvest, and Postharvest Rot of Milpa Alta Nopalitos (SciELO 2017)'
  resource: 'https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en'
- id: ucanr_ofi
  title: 'Prickly Pear Cactus Production - UC Small Farms Network'
  resource: 'https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus'
- id: ua_arb_ofi
  title: 'Opuntia ficus-indica Profile - University of Arizona Campus Arboretum'
  resource: 'https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891'
- id: usda_oxalate
  title: 'Oxalate Reduces Calcium Availability in Prickly Pear Pads (USDA-ARS / J. Agric. Food Chem. 2004)'
  resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=161211'
- id: uf_gd_ofi
  title: 'Prickly Pear - UF/IFAS Gardening Solutions'
  resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/'
- id: ncsu_ofi
  title: 'Opuntia Genus Profile - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/opuntia/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: npad-src-harvest-hour-conflict
    kind: descriptive
    statement: 'UC Small Farms and FAO physiological data (Teles 06:00 9.85 mg/g pH 4.4 vs 18:00 0.95 mg/g pH 5.2; Cantwell 08:00 >0.5% vs 16:00 <0.1%) advise mid-morning to afternoon picking for minimum sourness, whereas Mexican commercial FAO guides prioritize picking ~2 hours after sunrise so damp calm air keeps barbed glochids from floating into workers eyes and airways.'
    applicability:
      conditions: 'Balancing sensory malic acidity against field glochid dispersion and hydration'
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Mid-morning to mid-afternoon lowest-acidity harvest window'
    - source_id: fao_2001_phys
      relation: supports
      locator: 'Teles diurnal malic/citric/pH curves and Cantwell acidity table'
    - source_id: fao_2017
      relation: contradicts
      locator: 'Recommends 2 h after sunrise harvest for high humidity and reduced glochid wind load'
  - id: npad-src-malic-vs-calcium-oxalate
    kind: descriptive
    statement: 'Diurnal nopalito acidity fluctuations reflect CAM nocturnal vacuolar fixation and daytime consumption of malic acid (plus minor citric acid), whereas oxalates remain largely sequestered as structural insoluble calcium oxalate crystals (60-120 g total oxalate/kg DM) that restrict calcium bioavailability and do not cycle away at noon.'
    applicability:
      conditions: 'Disambiguating culinary afternoon acidity drop from nutritional oxalate burden'
    evidence:
    - source_id: fao_2001_phys
      relation: supports
      locator: 'CAM malic (9.85 -> 0.95 mg/g), citric (1.78 -> 0.31 mg/g), pH (4.4 -> 5.2)'
    - source_id: usda_oxalate
      relation: supports
      locator: 'Calcium oxalate crystal sequestration blocking in-vitro Ca bioavailability'
    - source_id: fao_2017
      relation: supports
      locator: '60-120 g/kg DM total oxalates (spiny > spineless) and insoluble nature'
---
This source ledger compiles 10 verified HTTP 200 primary sources supporting vegetable [nopal pads](../crops/nopal-pads.md) (*Opuntia ficus-indica* nopalitos).

## Inspected Primary Sources

1. **Taxonomic, Physiological & Agronomic FAO Compendia (`grin_ofi`, `fao_2017`, `fao_2001_phys`, `fao_2001_cult`):** Document *O. ficus-indica* cultivar `'Milpa Alta'`, **`48 h`** callusing wound differentiation and **`2-week`** root primordia, **`80 × 40 cm`** (`~40,000` plants/ha) field vs. `20–30 × 30–40 cm` micro-tunnel spacing, `< 1.5 m` height management (`SAI ~4.0`), `30–60 d` / `15–20 cm` / `80–120 g` harvest size, `pH 4.5–8.5` soils, excess N burning/oxidation, nocturnal CAM malic acid (`9.85 → 0.95 mg/g`, `pH 4.4 → 5.2`), glochid morning humidity safety, and scalding/cold-shock/brine de-sliming.[^grin_ofi][^fao_2017][^fao_2001_phys][^fao_2001_cult]
2. **Postharvest Rot & Calcium-Oxalate Availability (`scielo_nopal`, `usda_oxalate`):** Quantify open-field (`30–80 t/ha`) vs. micro-tunnel (`179–263 t/ha`) Milpa Alta yields, **`20–25 cm` (`90–100 g`)** grade, **`53%` base-cut mechanical rot incidence**, **`10 °C`** transport target, and USDA-ARS evidence that abundant tissue calcium is largely bound inside **insoluble calcium oxalate crystals** (`60–120 g/kg DM` total oxalates).[^scielo_nopal][^usda_oxalate]
3. **US Extension & Glochid Safety (`ucanr_ofi`, `ua_arb_ofi`, `uf_gd_ofi`, `ncsu_ofi`):** Verify `1–2 wk` (`10–14 d`) upright callusing, `1–2 in` ridge planting (`east–west pad faces`, `~1 mo` unwatered root strike), nitrogen/composted manure feeding (`contrasting zero-N tuna orchards`), up to `6×/yr` vegetable cuts, knife cleaning before water contact, and *Dactylopius* cottony cochineal identification.[^ucanr_ofi][^ua_arb_ofi][^uf_gd_ofi][^ncsu_ofi]

## Preserved Divergences & Knowledge Gaps

- <a id="npad-src-harvest-hour-conflict"></a>**Dawn vs. mid-day harvest conflict:** California extension (`UCANR`) and physiological studies prioritize **mid-morning to afternoon picking** to drop malic sourness ~10-fold, whereas commercial Mexican crews harvest **`~2 hours after sunrise`** for crisp turgor and humid glochid suppression (relying on brief postharvest ambient `20 °C` rest or cooking to shed excess sourness). Both strategies are sound when matched to wind and end use.[^ucanr_ofi][^fao_2001_phys][^fao_2017]
- <a id="npad-src-malic-vs-calcium-oxalate"></a>**Malic acid cycling vs. structural calcium oxalates:** Daytime acidity reduction reflects **CAM malic-acid turnover**, NOT disappearance of **insoluble calcium oxalate crystals**; diners avoiding dietary oxalates still rely on young spineless varieties (`lower oxalates than spiny forms`) and boiling/water-discard prep.[^fao_2001_phys][^usda_oxalate][^fao_2017]
- **Unresolved gaps:** Exact percent leaching curves separating soluble oxalate loss across `5-, 10-, and 15-minute` home boiling protocols in tender `15–25 cm` fresh cladodes remain unquantified in accessible open-access culinary trials.

[^grin_ofi]: USDA-ARS GRIN-Global Taxonomy, *Opuntia ficus-indica* (L.) Mill. Taxon `#25840` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25840`).
[^fao_2017]: P. Inglese et al. (eds.), *Crop Ecology, Cultivation and Uses of Cactus Pear*, FAO/ICARDA (2017) (`https://openknowledge.fao.org/server/api/core/bitstreams/c7920e28-b849-40ae-b091-4d40d295a8e9/content`).
[^fao_2001_phys]: FAO Plant Production and Protection Paper 169, *Cactus (Opuntia spp.) as Forage — Ch. Physiological & Nutritional Properties* (`https://www.fao.org/4/y2808e/y2808e0e.htm`).
[^fao_2001_cult]: FAO Plant Production and Protection Paper 169, *Cactus (Opuntia spp.) as Forage — Ch. Cultivation & Milpa Alta System* (`https://www.fao.org/4/y2808e/y2808e0g.htm`).
[^scielo_nopal]: *Characterization of Nopalito Production and Postharvest Losses in Milpa Alta*, SciELO Mexico (2017) (`https://www.scielo.org.mx/scielo.php?script=sci_arttext&pid=S2007-09342017000501087&lng=es&nrm=iso&tlng=en`).
[^ucanr_ofi]: UC Small Farms Network, *Prickly Pear Cactus Production* (`https://ucanr.edu/program/uc-small-farms-network/prickly-pear-cactus`).
[^ua_arb_ofi]: University of Arizona Campus Arboretum, *Opuntia ficus-indica* (`https://apps.cals.arizona.edu/arboretum/taxon.aspx?id=891`).
[^usda_oxalate]: M. M. McConn and P. A. Nakata, *Oxalate Reduces Calcium Availability in the Pads of the Prickly Pear Cactus Through Formation of Calcium Oxalate Crystals*, USDA-ARS / *J. Agric. Food Chem.* 52(5):1371–1374 (2004) (`https://www.ars.usda.gov/research/publications/publication/?seqNo115=161211`).
[^uf_gd_ofi]: UF/IFAS Gardening Solutions, *Prickly Pear* (`https://gardeningsolutions.ifas.ufl.edu/plants/ornamentals/prickly-pear/`).
[^ncsu_ofi]: North Carolina State Extension Plant Toolbox, *Opuntia* spp. (`https://plants.ces.ncsu.edu/plants/opuntia/`).
