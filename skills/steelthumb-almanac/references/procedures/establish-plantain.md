---
type: Procedure
title: "Establish, desucker, trap weevils, and prune Sigatoka on plantain"
description: "Clean tissue-culture or corm paring and hot-water treatment (52–55 °C for 15–27 min), intensive plantain spacing (1,000–1,200/ac), sucker desuckering, heavy potassium balance without nitrogen lodging, 18-inch pseudostem weevil trapping, and 10–14 day Black Sigatoka deleafing for Musa × paradisiaca."
status: draft
sources:
  - id: pr-plantain-banana
    title: "USDA Crop Profile — Plantain and Banana in Puerto Rico"
    resource: https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf
  - id: musalit-weevil-ipm
    title: "Gold et al. / IITA (IN010181) — Biology and IPM of the banana weevil (Cosmopolites sordidus)"
    resource: https://www.musalit.org/viewPdf.php?file=IN010181_eng.pdf&id=14070
  - id: pmc-banana-weevil
    title: "PMC8667469 — Banana Weevil (Cosmopolites sordidus) Integrated Management"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8667469/
  - id: agroforestry-musa
    title: "Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)"
    resource: https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
  - id: morton-banana
    title: "Julia F. Morton, Fruits of Warm Climates — Banana"
    resource: https://hort.purdue.edu/newcrop/morton/banana.html
  - id: ctahr-pd50
    title: "University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf
  - id: pmc-black-sigatoka
    title: "PMC8453767 — Black Sigatoka (Pseudocercospora fijiensis) Resistance & Management"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8453767/
  - id: fao-tr4-basics
    title: "FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics"
    resource: https://www.fao.org/tr4gn/tr4-basics/en/
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: clean-corm-stock-and-paring
      kind: recommendation
      statement: "Start plantain blocks with virus-indexed tissue-culture plantlets whenever available, or pare clean narrow-leaved sword suckers (~50 cm tall, >=15 cm corm) down to spotless white corm tissue, hot-water dip at 52–55 °C for 15–27 minutes (or use approved 20% neem / 10% bleach wash), and air-cure 2 days against Erwinia soft rot before planting."
      quantity:
        property: corm_hot_water_treatment_temp
        min: 52
        max: 55
        unit: degC
      evidence:
        - source_id: pr-plantain-banana
          relation: supports
          locator: "Corm paring and 52–55 °C for 15–27 min HWT"
        - source_id: musalit-weevil-ipm
          relation: supports
          locator: "Paring + hot-water treatment and neem dip"
        - source_id: agroforestry-musa
          relation: supports
          locator: "54 °C / 10% bleach and 2-day Erwinia suberization"
        - source_id: fao-tr4-basics
          relation: supports
          locator: "Tissue culture and soil exclusion hygiene"
    - id: density-mounds-and-desuckering
      kind: recommendation
      statement: "Plant field plantains tightly at 6×6, 6×7, or 10×4 ft (1,000–1,200 plants/ac) in 65–70 in rain/irrigated zones—using 2–3 × 4–10 ft mounds on shallow wet ground and shelter against 25–45 mph winds—and desucker consistently to retain 1 fruiting mother + 1 vigorous sword daughter + 1 peeper while gouging out unwanted water suckers."
      quantity:
        property: field_planting_density
        min: 1000
        max: 1200
        unit: plants_per_acre
      evidence:
        - source_id: pr-plantain-banana
          relation: supports
          locator: "Plantain spacing 6×6 to 10×4 ft (1,000–1,200/ac) and rainfall"
        - source_id: uf-mg040
          relation: supports
          locator: "Mounds, wind protection, and rebar bud-gouging"
    - id: fertility-weevil-traps-and-sigatoka
      kind: recommendation
      statement: "Supply heavy potassium (up to 500–650 lb/ac K on mountain plantains or 6-2-12 splits) while avoiding excess nitrogen that causes bending and halves yield; inspect and collect banana weevils from 18 in split pseudostem traps while removing crop residues, and deleaf >50% necrotic Black Sigatoka foliage every 10–14 days so plants enter flowering with >=10 clean leaves."
      quantity:
        property: sigatoka_deleafing_interval
        min: 10
        max: 14
        unit: days
      evidence:
        - source_id: morton-banana
          relation: supports
          locator: "Mountain plantains 500–650 lb/ac K; excess N halves yield"
        - source_id: pr-plantain-banana
          relation: supports
          locator: "18 in split pseudostem traps and 10–14 d deleafing"
        - source_id: pmc-banana-weevil
          relation: supports
          locator: "Pseudostem trapping and post-harvest residue sanitation"
        - source_id: ctahr-pd50
          relation: supports
          locator: "Black Sigatoka >=10 healthy leaves by flowering"
        - source_id: pmc-black-sigatoka
          relation: supports
          locator: "Integrated sanitation and disease management"
  relations:
    - predicate: applies_to
      target: /crops/plantain.md
---

# Establish, desucker, trap weevils, and prune Sigatoka on plantain

Apply clean-corm sanitation, tighter planting layouts, potassium-rich feeding, weevil trapping, and aggressive leaf-streak sanitation when establishing [plantain](../crops/plantain.md).

## Clean planting stock, corm paring, and hot-water treatment

<a id="clean-corm-stock-and-paring"></a>
Because AAB plantains suffer disproportionately rapid collapse in ratoon cycles when seeded with infested offsets, planting stock hygiene decides field longevity:[^musalit-weevil-ipm]

1. **Choose tissue-culture plantlets first:** Whenever certified clean virus/nematode/weevil-free **tissue-culture plantlets** are available, plant them directly into rested ground and enforce boot/tool sanitation against **TR4**.[^pr-plantain-banana][^fao-tr4-basics]
2. **Pare, heat-treat, and cure sucker/corm seed (`non-tissue-culture` blocks):** Select narrow-leaved **sword suckers** (`~50 cm` tall, `>=15 cm` corm diameter). Peel back soil, dead roots, and dark-brown weevil tunnels with a sharp blade down to clean creamy-white corm cortex—**discarding any corm riddled deeply with tunnels**.[^pr-plantain-banana][^musalit-weevil-ipm] Next, submerge pared corms in a temperature-controlled **hot-water bath at `52–55 °C` (`126–131 °F`) for `15–27 minutes`** (`Agroforestry` notes `54 °C` for `10–20 min`) or dip in `20%` neem / `10%` household bleach solution (`2–day` cool shade air-cure afterwards so cut skin suberizes against `Erwinia` bacterial soft rot).[^pr-plantain-banana][^musalit-weevil-ipm][^agroforestry-musa]

## High-density planting, mound drainage, and desuckering

<a id="density-mounds-and-desuckering"></a>
1. **Plant tighter than dessert bananas on drained, sheltered ground:** Commercial plantain groves routinely tighten spacing to **`6×6`, `6×7`, or `10×4 ft` (`~1,000–1,200 plants/ac`)** compared with `700–880/ac` for dessert bananas (`8–10 ft` clear circles still work well for yard clumps).[^pr-plantain-banana] Pick sunny wind-sheltered sites (`25–45 mph` gusts twist tall heavy bunches) with `pH 5.5–7.0` and `65–70 in/yr` moisture, raising **`2–3 ft × 4–10 ft` soil mounds** wherever water pools.[^uf-mg040][^pr-plantain-banana][^agroforestry-musa]
2. **Desucker systematically for 2–3 generations:** Keep `1` bunch-bearing **mother** + `1` stout **sword-sucker daughter** + `1` emerging **peeper** (`14–19 mo` cycle in many plantain lines).[^morton-banana][^uf-mg040] Cut off crowded offsets and broad-leaved water suckers cleanly below soil level and **gouge out the central bud with rebar** so stripped mats channel water and carbohydrates into giant cooking fingers rather than endless leafy regrowth.[^uf-mg040]

## Potassium feeding, weevil trapping, and Black Sigatoka sanitation

<a id="fertility-weevil-traps-and-sigatoka"></a>
1. **Feed heavy potassium, restraint with nitrogen:** Uphold uninterrupted soil moisture during the initial `3–4 months` of sucker sizing and fertilize heavily with potassium (`500–650 lb/ac K` noted on mountain plantains; repeat high-K `6-2-12` mixes in sandy/home soils), while guarding strictly against excessive nitrogen that weakens stem tissues, induces bending, and **halves bunch yields**.[^morton-banana][^uf-mg040]
2. **Trap nocturnal banana weevils (`Cosmopolites sordidus`) & clear post-harvest trash:** After cutting a plantain bunch, slice the spent pseudostem cleanly rather than leaving decaying intact trunks leaning around mats; split fresh pseudostem sections into **`18 in` (`~45 cm`) longitudinal slab traps**, set them cut-side down at the base of living mats, and collect/destroy sheltering adult beetles every few days (or dust/treat traps per local extension rules).[^pr-plantain-banana][^musalit-weevil-ipm][^pmc-banana-weevil] Keep a clean trash-free circle around emerging corms so weevils cannot breed unhindered.
3. **Run a `10–14 day` Black Sigatoka (`Pseudocercospora fijiensis`) deleafing walk:** Walk rows every **`10–14 days`** to slice off old lower leaves once **`>50%` necrotic** (or fold down badly spotted outer sections) and burn/remove dead trash away from young leaves so flowering stems carry **`>=10` clean functional leaves** (`>1–1.2` clean new leaves per `10 days`) needed to fill heavy Horn/French fingers cleanly without premature ripening.[^pr-plantain-banana][^ctahr-pd50][^pmc-black-sigatoka] Concurrently check for floral tip rot (`cigar-end` — remove dead pistils early), **BBTV**, and **TR4** hygiene.[^uf-mg040][^fao-tr4-basics]

[^pr-plantain-banana]: [USDA Crop Profile — Plantain and Banana in Puerto Rico](https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf).
[^musalit-weevil-ipm]: [Gold et al. / IITA (IN010181) — Biology and IPM of the banana weevil (Cosmopolites sordidus)](https://www.musalit.org/viewPdf.php?file=IN010181_eng.pdf&id=14070).
[^pmc-banana-weevil]: [PMC8667469 — Banana Weevil (Cosmopolites sordidus) Integrated Management](https://pmc.ncbi.nlm.nih.gov/articles/PMC8667469/).
[^agroforestry-musa]: [Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)](https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf).
[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
[^morton-banana]: [Julia F. Morton, Fruits of Warm Climates — Banana](https://hort.purdue.edu/newcrop/morton/banana.html).
[^ctahr-pd50]: [University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf).
[^pmc-black-sigatoka]: [PMC8453767 — Black Sigatoka (Pseudocercospora fijiensis) Resistance & Management](https://pmc.ncbi.nlm.nih.gov/articles/PMC8453767/).
[^fao-tr4-basics]: [FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics](https://www.fao.org/tr4gn/tr4-basics/en/).
