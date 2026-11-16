---
type: Crop
title: Nopal Pads (Opuntia ficus-indica Nopalitos)
description: 'High-density tender vegetable crop of young Opuntia ficus-indica cladodes (nopalitos); separates diurnal CAM malic-acid harvest timing, nitrogen-driven foliage spacing, and calcium-oxalate/glochid kitchen cleaning from mature tuna fruit production.'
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
  taxon: Opuntia ficus-indica
  crop_category: aquatic-and-specialty
  claims:
  - id: nopal-pads-cam-acid-vs-morning-pick
    kind: descriptive
    statement: 'Due to Crassulacean Acid Metabolism (CAM), tender nopalitos peak in sourness at dawn (malic acid ~9.85 mg/g, >0.5% titratable acidity, pH 4.4 at 06:00-08:00) and drop nearly tenfold by mid-afternoon (malic acid ~0.95 mg/g, <0.1%, pH 5.2 by 16:00-18:00), creating an operational choice between low-acid mid-day fresh picks and traditional early-morning picks with damp air suppressing airborne glochids.'
    applicability:
      conditions: 'Harvest scheduling for culinary mildness vs. field worker glochid safety'
    quantity:
      property: morning_pad_malic_acid
      unit: mg/g
      value: 9.85
    evidence:
    - source_id: fao_2001_phys
      relation: supports
      locator: 'Teles 06:00 (9.85 mg/g, pH 4.4) vs 18:00 (0.95 mg/g, pH 5.2); Cantwell >0.5% vs <0.1%'
    - source_id: ucanr_ofi
      relation: supports
      locator: 'Mid-morning to mid-afternoon lowest acidity cut'
    - source_id: fao_2017
      relation: qualifies
      locator: 'Mexican commercial 2 h after sunrise cut for high humidity and reduced glochid flight'
  - id: nopal-pads-oxalate-and-glochid-prep
    kind: recommendation
    statement: 'Wear neoprene or leather gloves while knife-trimming every areole eye, ephemeral spine, and barbed glochid off tender 15-25 cm (80-120 g) nopalitos before rinsing, and note that cactus pads sequester calcium largely as insoluble calcium oxalate crystals (60-120 g total oxalate/kg dry matter), making boiling or blanching with water discard advisable for lowering soluble oxalates and mucilage.'
    applicability:
      conditions: 'Kitchen de-spining, mucilage reduction, and low-oxalate/bioavailable-mineral preparation'
    quantity:
      property: tender_pad_length
      unit: cm
      min: 15
      max: 25
    evidence:
    - source_id: fao_2017
      relation: supports
      locator: '15-20 cm / 80-120 g target, neoprene gloves + knife, scalding/brining, 60-120 g/kg DM oxalates'
    - source_id: scielo_nopal
      relation: supports
      locator: '20-25 cm (90-100 g) Milpa Alta export size'
    - source_id: usda_oxalate
      relation: supports
      locator: 'Calcium oxalate crystals bind Ca, restricting dietary Ca availability'
    - source_id: uf_gd_ofi
      relation: supports
      locator: 'Remove all glochids/spines before rinsing'
    - source_id: ncsu_ofi
      relation: supports
      locator: 'Glochid skin/eye/mucous irritation hazard'
  - id: nopal-pads-dense-bed-and-callus
    kind: recommendation
    statement: 'Callus mature mother cladodes 1-2 weeks before planting 1-2 in deep (east-west faces, no water for ~1 month) in sandy well-drained beds (pH 4.5-8.5), then train compact 1-1.5 m bushes at dense vegetable spacing (30-40 x 80-100 cm; 15,000-40,000 plants/ha) with balanced nitrogen or manure rather than zero-N fruit feeding.'
    applicability:
      conditions: 'Vegetable nopalito beds vs. wide reproductive prickly-pear orchards'
    quantity:
      property: vegetable_bush_height_limit
      unit: m
      min: 1.0
      max: 1.5
    evidence:
    - source_id: ucanr_ofi
      relation: supports
      locator: '1-2 wk callus, 1 in deep east-west, 1 mo dry rest, N fertilizer for pads'
    - source_id: ua_arb_ofi
      relation: supports
      locator: 'Composted manure for nopal pads vs 0-10-0 for fruit'
    - source_id: scielo_nopal
      relation: supports
      locator: '30-40 x 80-100 cm spacing, 1-1.5 m bush height, 30-80 t/ha field yield'
    - source_id: fao_2001_cult
      relation: supports
      locator: '48 h cell differentiation, 2 wk root primordia, 80 x 40 cm Milpa Alta, <1.5 m height'
    - source_id: fao_2017
      relation: supports
      locator: 'pH 4.5-8.5 and manure-excess oxidation caution'
---
# Nopal Pads (*Opuntia ficus-indica* Nopalitos)

**Crop-Mode Separation:** This profile covers *Opuntia ficus-indica* (L.) Mill. (`Cactaceae`) cultivated specifically as an immature **vegetable stem crop (*nopalitos*)** harvested `30–60 days` after budburst (`15–25 cm`, `80–120 g`), where high-density pruning, nitrogen feeding, and diurnal CAM malic-acid harvest timing govern tenderness and flavor.[^grin_ofi][^fao_2017][^scielo_nopal] For mature wide-spaced sweet fruit (`tunas`, fertilized without nitrogen and ripened `110–120 days`), see [Prickly Pear](../crops/prickly-pear.md).

## Seed-Packet Quick Reference

| Aspect | Summary Guidance | Reference |
| --- | --- | --- |
| **Material** | Vegetatively propagated spineless vegetable selections (`'Milpa Alta'`, `'Burbank Spineless'`, *inermis* lines). Tender shoots still carry deciduous tiny spines and **barbed glochid tufts**. | [`#nopal-pads-oxalate-and-glochid-prep`](#nopal-pads-oxalate-and-glochid-prep), [Establish Nopal Pads](../procedures/establish-nopal-pads.md) |
| **Site, Soil & pH** | Full unshaded sun; sharply drained sand/loam **pH `4.5–8.5`** (`avoid wet clay`); raised ridges boost saline survival (`45% → 61%`). Frost risk escalates below freezing (`macro-climate ~20 °F limit`, micro-tunnels extend winter picks). | [`#nopal-pads-dense-bed-and-callus`](#nopal-pads-dense-bed-and-callus), [Establish Nopal Pads](../procedures/establish-nopal-pads.md) |
| **Planting & Spacing** | Cure mature basal mother pads upright **`1–2 wk` (`10–14 d`; `cell seal 48 h`)**; plant **`1–2 in` deep** (`east–west pad faces`, rock brace, **no water ~1 mo**). Dense vegetable rows **`80–100 cm` apart × `30–40 cm` in row** (`cap canopy < 1–1.5 m`). | [`#nopal-pads-dense-bed-and-callus`](#nopal-pads-dense-bed-and-callus), [Establish Nopal Pads](../procedures/establish-nopal-pads.md) |
| **Care & Nitrogen Split** | Unlike no-nitrogen fruit crops, **feed moderate N / composted manure** at flush onset (**excess raw N burns pads and speeds postharvest oxidation**). Maintain mother photosynthetic area (`SAI ~4.0`). | [`#nopal-pads-dense-bed-and-callus`](#nopal-pads-dense-bed-and-callus), [Establish Nopal Pads](../procedures/establish-nopal-pads.md) |
| **Diagnostics & Investigate** | **Base-cut black rot in packed crates?** Mechanical tearing or rough base bruising instead of clean sharp joint slicing spikes rot up to **`53%`**. **White fuzzy masses smearing red?** Cottony cochineal (*Dactylopius opuntiae*) vs. dry shrivel (`lack of irrigation`) or wet stem collapse. | [Harvest Nopal Pads](../procedures/harvest-nopal-pads.md) |
| **Harvest Window & CAM Cycle** | **Morning (`06:00–08:00`)** = peak malic acid (`~9.85 mg/g`, `> 0.5%`, **`pH 4.4`**, tart lemony tang) & damp windless air keeping glochids grounded; **Mid-morning to late afternoon (`10:00–16:00/18:00`)** = **low acid (`~0.95 mg/g`, `< 0.1%`, `pH 5.2`, milder green-bean taste)**. Cut **`15–25 cm` (`80–120 g`)** pads cleanly at basal joint (`to 6 harvests/yr`, `20–40 pads/plant`); chill **`~10 °C`**. | [`#nopal-pads-cam-acid-vs-morning-pick`](#nopal-pads-cam-acid-vs-morning-pick), [Harvest Nopal Pads](../procedures/harvest-nopal-pads.md) |
| **Safety, Glochids & Oxalates** | **Glochids:** Shave every eye/areole + trim margins with **gloves + sharp knife BEFORE rinsing**. **Oxalates:** Unlike cycling malic acid, cladodes retain **`60–120 g/kg DM` total oxalates**, mostly **insoluble calcium oxalate crystals** blocking Ca absorption (`boil/blanch + drain water or brine to reduce soluble fraction & mucilage`). | [`#nopal-pads-oxalate-and-glochid-prep`](#nopal-pads-oxalate-and-glochid-prep), [Harvest Nopal Pads](../procedures/harvest-nopal-pads.md) |
| **Sources & Gaps** | 10 verified sources (`FAO 2017`, `FAO Paper 169`, `SciELO`, `UCANR`, `UA Arboretum`, `USDA-ARS`, `UF/IFAS`, `NCSU`, `GRIN-Global`). Gap: soluble-vs-insoluble oxalate leaching fraction across boiling durations. | [Nopal Pads Research](../sources/nopal-pads-research.md) |

## Core Physiology, Safety & Crop-Mode Evidence

- <a id="nopal-pads-cam-acid-vs-morning-pick"></a>**Diurnal CAM acidity cycle (`malic acid`, NOT oxalic acid):** Because cacti open stomata overnight to bank CO2 as vacuolar malic acid, early-morning cuts (`06:00–08:00`) average **`9.85 mg/g` malic acid (`> 0.5%`, `pH 4.4`)** while sunny **mid-morning to afternoon cuts (`10:00–16:00/18:00`) fall nearly 10× to `0.95 mg/g` (`< 0.1%`, `pH 5.2`)**.[^fao_2001_phys][^ucanr_ofi] Growers weigh flavor against safety: afternoon picks yield milder sweet-bean flavor, whereas Mexican commercial harvesters cut **~2 hours after sunrise** when higher humidity prevents airborne glochids and ambient **`20 °C`** postharvest warmth naturally bleeds residual acid down over storage.[^fao_2017][^ucanr_ofi]
- <a id="nopal-pads-oxalate-and-glochid-prep"></a>**De-spining glochids & calcium oxalate realities:** Even spineless vegetable clones pack persistent **barbed glochid bristles** inside pad areoles that lodge in hands, eyes, and mouths.[^fao_2017][^ncsu_ofi] Trim every eye flush with a paring knife (`plus thin perimeter rim`) wearing **neoprene/leather gloves BEFORE washing**, then slice or grill/boil (`cold-shocking` blanched water away cuts thick mucilage cleanly).[^fao_2017][^uf_gd_ofi] Separately, USDA-ARS microanalysis confirms that abundant cactus calcium is tied up in **insoluble calcium oxalate crystals (`total oxalates 60–120 g/kg DM`)** rather than freely absorbable calcium—and high total oxalate justifies moderation plus boiling/brining water discard for calcium-oxalate kidney-stone formers.[^usda_oxalate][^fao_2017]
- <a id="nopal-pads-dense-bed-and-callus"></a>**Rooting mechanics, dense spacing & nitrogen drive:** Mother pads form wound barrier tissue in **`48 h`** and root primordia within **`2 weeks`**, enabling `1–2 week` upright curing and `1-month` dry settlement at **`1–2 in` depth** (`east–west faces`).[^fao_2001_cult][^ucanr_ofi][^ua_arb_ofi] Maintained as compact **`1–1.5 m`** bushes on **`30–40 × 80–100 cm`** beds (`15,000–40,000` plants/ha; `30–80 t/ha`), vegetable stands receive nitrogen/composted manure—avoiding over-application that scorches young tender flesh and hastens browning.[^scielo_nopal][^fao_2001_cult][^fao_2017][^ua_arb_ofi]

## Linked Procedures & Research

- [Establish Nopal Pads](../procedures/establish-nopal-pads.md) — callusing `6–12 mo` viable mother cladodes, east–west dense bed layout (`30–40 × 80–100 cm`), `< 1.5 m` frame pruning, and nitrogen/manure fertilization balance.
- [Harvest, De-Spine & Cook Nopal Pads](../procedures/harvest-nopal-pads.md) — timing the CAM malic-acid drop vs. morning glochid humidity, clean-joint slicing to avoid `53%` base-cut rot, knife-peeling glochids, blanching away mucilage & soluble oxalates, and `10 °C` transport.
- [Nopal Pads Research Ledger](../sources/nopal-pads-research.md) — source index, morning vs. afternoon harvest tradeoff, malic-acid vs. calcium-oxalate distinction, and cooking-loss research gaps.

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
