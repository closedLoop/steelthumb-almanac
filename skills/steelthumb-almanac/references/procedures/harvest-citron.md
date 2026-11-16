---
type: Procedure
title: Harvest, Brine-Cure, and Handle Citron
description: Matching Citrus medica harvest stage to candied peel, Etrog ritual, zesting, and Buddha’s Hand handling, including 40-day brine fermentation, blanching, and peel-oil safety.
status: draft
sources:
- id: morton-citron
  title: Citron (Citrus medica L.) — J. Morton (1987), Fruits of Warm Climates, Purdue NewCROP
  resource: https://hort.purdue.edu/newcrop/morton/citron.html
- id: ucr-etrog
  title: Etrog citron, CRC 3891 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3891
- id: ucr-buddhas-hand
  title: Buddha’s Hand citron (C. medica var. sarcodactylis), CRC 3768 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3768
- id: mu-buddha
  title: Buddha’s Hand Citron — A Truly Extraordinary Fruit — University of Missouri IPM (Warmund, 2013/2015)
  resource: https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/
- id: nakahigashi-2025
  title: Citrus Peels in Health Foods — A Case Study of Pulp-Free Japanese-Grown Bushukan (Citrus medica var. sarcodactylis)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13118188/
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/citron.md
  claims:
  - id: candied-peel-green-harvest
    kind: recommendation
    statement: 'Harvest citrons intended for commercial brining and candied peel while still green-mature at ~5–6 inches long × 3–4 inches wide (rather than over-yellowed) so firm thick albedo resists softening during curing.'
    quantity:
      property: candying_fruit_length
      unit: in
      min: 5
      max: 6
      basis: firm green-mature target fruit length for commercial peel candying
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Harvesting and Food Uses
  - id: brine-curing-or-fresh-blanching
    kind: recommendation
    statement: 'Prepare depulped peel halves for candying either via ~40-day sea-water/brine fermentation (changed every 2 weeks) followed by rinsing and progressive sugar syruping, or by blanching fresh cubes 30 seconds at 170 °F (76.7 °C) before syrup cooking.'
    quantity:
      property: fresh_cube_blanch_temp
      unit: degF
      value: 170
      basis: 30-second hot-water blanch temperature for fresh unbrined peel cubes
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Food Uses (brining and fresh peel candying)
  - id: etrog-and-buddhas-hand-picking
    kind: recommendation
    statement: 'Pick unblemished ritual Etrogs (~5 oz) from late July to September/October and wrap immediately in hemp fiber; pick Buddha’s Hand mainly yellow Nov–Jan, hand-buffing finger crevices rather than using mechanical packing lines because crevices mold rapidly.'
    quantity:
      property: etrog_harvest_weight
      unit: oz
      value: 5
      basis: typical Corsican/ritual Etrog fruit pick weight before hemp-fiber wrapping
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Harvesting (hemp wrapping, over-hanging limb breakage)
    - source_id: ucr-etrog
      relation: supports
      locator: Season of harvest for Jewish ritual use
    - source_id: ucr-buddhas-hand
      relation: supports
      locator: Main season of ripeness and Cultivation postharvest notes
  - id: peel-washing-and-oil-safety
    kind: recommendation
    statement: 'Wash waxed rinds cleanly before grating/cubing (including non-bitter solid Buddha’s Hand albedo), keep hands/eyes clear of large spines during picking, avoid UV-exposed skin contact with cold-pressed C. medica peel oil (0.2% oxypeucedanin), and do not assume Bushukan peel flavonoid equivalence with satsuma.'
    evidence:
    - source_id: mu-buddha
      relation: supports
      locator: Culinary use of non-bitter albedo and rind
    - source_id: citrus-eo-safety
      relation: supports
      locator: Introduction (peel pesticide retention) and Table 2 (0.2% oxypeucedanin)
    - source_id: nakahigashi-2025
      relation: supports
      locator: Abstract (75 mg/100g hesperidin, undetectable nobiletin in Bushukan)
---

# Harvest, Brine-Cure, and Handle Citron

Procedure for timing and processing [citron](../crops/citron.md) (*Citrus medica*) harvests for candied peel/albedo, fresh culinary zest, ritual *Etrog*, or fragrant **Buddha’s Hand**.

## Purpose

Hit the firm green-mature size required for crisp brined/candied peel instead of waiting for soft overripe fruit, prevent branch breakage and postharvest mold in fingered varieties, and handle high-terpene/coumarin rinds safely.

## Prerequisites

- Heavy gloves for reaching past long stiff spines plus clean blunt-nosed snips (`citron` fruit can be massive; pick cleanly rather than tearing the calyx button).[^morton-citron]
- For candied peel: food-grade salt/sea-water fermentation barrels/crocks (traditional brined route) OR calibrated thermometer/thermometer-controlled kettle (`170 °F / 76.7 °C`), sieve, and sucrose/glucose syrup vessel for fresh-cube blanching.[^morton-citron]
- For ritual *Etrog*: protective hemp fiber/soft padding at picking time; for **Buddha’s Hand**: soft hand brushes/cloths for manual crevice cleaning rather than roller packing lines.[^morton-citron][^ucr-buddhas-hand]

## Steps

1. <a id="candied-peel-green-harvest"></a>**Match harvest timing to destination crop:**
   - **Commercial/home candied peel (`Diamante`, `Corsican`):** Harvest roughly ~3 months after bloom/set while rinds remain **still green and firm** at **`5–6 in` (`12.5–15 cm`) long × `3–4 in` (`7.5–10 cm`) wide**; over-yellowed rinds lose firmness during curing.[^morton-citron]
   - **Ritual *Etrog* (`Sukkot`):** Harvest earlier between **late July and September/October** at approximately **`5 oz` (`~142 g`)**, selecting spotless unscarred fruit and **wrapping individually in hemp fiber immediately after picking** to stop peel abrasion.[^ucr-etrog][^morton-citron]
   - **Fresh yellow zest & **Buddha’s Hand** (*var. sarcodactylis*):** Pick bright yellow fragrant fruit primarily from **November through January** (minor year-round harvests occur in frost-free sites), clipping off any multi-season leftover fruit on culinary trees before excess enlarging weight breaks branches.[^ucr-buddhas-hand][^morton-citron]
2. <a id="etrog-and-buddhas-hand-picking"></a>**Clean and pack delicately—never run Buddha’s Hand on packing lines:** Clean finger crevices on harvested **Buddha’s Hand** by hand and buff dry gently; mechanical packing rollers bruise interlocking fingers, and moist crevices develop surface mold quickly.[^ucr-buddhas-hand] Store/display in cool, dry, well-ventilated trays.
3. <a id="brine-curing-or-fresh-blanching"></a>**Process thick albedo for candied peel:**
   - **Traditional brined route:** Halve clean green-mature citrons, scoop out juicy/seed-bearing core pulp, and ferment halves submerged in salt brine or sea water for **`~40 days`**, replacing the brine every **`2 weeks`** until translucent/cured; rinse excess salt thoroughly before cooking through progressively denser sugar/glucose syrups and drying.[^morton-citron]
   - **Rapid fresh-peel candying route:** Dice depulped thick rind (or **solid seedless Buddha’s Hand finger tissue**, whose albedo lacks bitter naringin/limonin punch), **blanch cubes for `30 seconds` in `170 °F` (`76.7 °C`) hot water**, drain, and boil gradually in mixed sucrose/corn-syrup solution until translucent before draining and sugaring.[^morton-citron][^mu-buddha]
4. <a id="peel-washing-and-oil-safety"></a>**Apply culinary peel hygiene and essential-oil cautions:** Scrub fresh field-harvested rinds under running water prior to zesting, slicing, or infusion because waxy flavedo holds lipophilic field residues.[^citrus-eo-safety] Avoid applying undiluted cold-pressed *C. medica* peel essential oil to sun-exposed skin (GC-MS reported **`0.2%` oxypeucedanin and `2.5%` citropten**).[^citrus-eo-safety] Do not market dried Japanese *Bushukan* powder as a high-flavonoid substitute for satsuma mandarin peel: HPLC tests showed only **`75 mg/100 g` hesperidin** (~1/100 of early satsuma) and `<1 mg/100 g` nobiletin.[^nakahigashi-2025]

## Follow-up

- Inspect brined barrels biweekly for film yeast/off-odors during each 2-week brine exchange.[^morton-citron]
- Inspect remaining *C. medica* tree branches post-harvest and clip missed aging fruit before wind storms break loaded limbs.[^morton-citron]

## Limits

- Exact brine salinity (`%` salt by weight) and final syrup Brix/water-activity preservation endpoints were not numerically specified in Morton (1987); follow validated home-canning/confectionery water-activity targets for shelf-stable ambient storage vs refrigerated syruped peel.
- Quantitative comparison of oxypeucedanin concentrations across `'Diamante'`, `'Corsican'`, and `'Buddha’s Hand'` morphotypes remains an evidence gap.

[^morton-citron]: [Morton (1987) — Citron (Citrus medica L.), Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/citron.html)
[^ucr-etrog]: [UCR Givaudan Citrus Variety Collection — Etrog citron CRC 3891](https://citrusvariety.ucr.edu/crc3891)
[^ucr-buddhas-hand]: [UCR Givaudan Citrus Variety Collection — Buddha’s Hand citron CRC 3768](https://citrusvariety.ucr.edu/crc3768)
[^mu-buddha]: [University of Missouri IPM — Buddha’s Hand Citron (Warmund, 2013/2015)](https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/)
[^nakahigashi-2025]: [Nakahigashi (2025/2026) — Bushukan Citrus Peels in Health Foods (PMC13118188)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13118188/)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
