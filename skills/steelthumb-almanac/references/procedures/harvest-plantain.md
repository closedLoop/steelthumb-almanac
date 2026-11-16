---
type: Procedure
title: "Harvest, handle, ripen off-plant, and prepare plantain across green to yellow-blackened stages"
description: "Judging physiological harvest (~100 d post-anthesis mature-green), male bud differences between French and Horn groups, de-latexing, 55 °F chilling floor protection, and distinct cooking routes for green starchy vs yellow-blackened sweet plantain stages on Musa × paradisiaca."
status: draft
sources:
  - id: fao-plantain-compendium
    title: "FAO INPhO — Plantain: Post-Harvest Operations Compendium"
    resource: https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Plantain.pdf
  - id: fao-plantain-processing
    title: "FAO (x5045E) — Traditional Plantain Processing and Culinary Products"
    resource: https://www.fao.org/4/x5045e/x5045E08.HTM
  - id: pmc-plantain-starch
    title: "PMC10432965 — Dominico Harton (Musa AAB) maturity & resistant starch across ripening stages"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10432965/
  - id: ctahr-ripening
    title: "University of Hawaii CTAHR — Banana Ripening and Bunch Management"
    resource: https://www3.ctahr.hawaii.edu/nelsons/banana/ripeningbunchmanagement.pdf
  - id: morton-banana
    title: "Julia F. Morton, Fruits of Warm Climates — Banana"
    resource: https://hort.purdue.edu/newcrop/morton/banana.html
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: bunch-finishing-and-cutting
      kind: recommendation
      statement: "Snap off any persistent male bud on French plantain types leaving 6–9 in below the last hand (Horn/False Horn plantains drop their male axis naturally), harvest full mature-green bunches (~100 days post-anthesis in 'Dominico Harton' as cross-section angles plump) using a two-person cushioned cut with a 6–9 in handle, cool hanging overnight, and wash cut crowns in soapy water + 0.5–1% bleach."
      quantity:
        property: male_bud_rachis_clearance
        min: 6
        max: 9
        unit: in
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "French vs Horn male bud removal"
        - source_id: pmc-plantain-starch
          relation: supports
          locator: "Mature-green ~100 d post-anthesis harvest"
        - source_id: morton-banana
          relation: supports
          locator: "Two-person cushioned bunch cut with 6–9 in stub"
        - source_id: ctahr-ripening
          relation: supports
          locator: "Overnight cooling and soap + 0.5–1% bleach wash"
    - id: green-vs-blackened-stages
      kind: recommendation
      statement: "Process unripe mature-green plantains (~1–2 d post-cut while starch and firmness peak) by boiling (20–50 min), pounding into elastic fufu/ntuba, drying into flour, or slicing 2 mm thin and frying crisp at 160–170 °C for 2–3 minutes without citric anti-browning soak; hold remaining hands above 55 °F (optimally 58–64 °F) until half-ripe for 15-minute charcoal roasting or yellow-blackened soft sweetness for caramelized fried alloco/dodo at 160–180 °C for 4–5 minutes."
      quantity:
        property: green_boiling_duration
        min: 20
        max: 50
        unit: min
      evidence:
        - source_id: fao-plantain-compendium
          relation: supports
          locator: "Green boiled 20–50 min, fufu/ntuba, 2 mm chips 160–170 °C, roasted 15 min, alloco/dodo 160–180 °C"
        - source_id: fao-plantain-processing
          relation: supports
          locator: "Stage-separated flour (mutere), mashed, fried, and fermented products"
        - source_id: pmc-plantain-starch
          relation: supports
          locator: "Resistant starch drop and sugar rise across Stages 1–5"
        - source_id: ctahr-ripening
          relation: supports
          locator: "58–64 °F ripening and 55 °F chilling injury floor"
  relations:
    - predicate: applies_to
      target: /crops/plantain.md
---

# Harvest, handle, ripen off-plant, and prepare plantain across green to yellow-blackened stages

Manage bunch cutting, latex sanitation, storage temperatures, and stage-matched cooking across green-starchy and ripe-sweet stages for [plantain](../crops/plantain.md).

## Bunch finishing, mature-green harvest, and latex washing

<a id="bunch-finishing-and-cutting"></a>
1. **Tailor debudding to subgroup:** On **French plantains** (`e.g., 'Dominico'`), snap off the persistent purple male bud leaving **`6–9 in`** of rachis beneath the last female hand once fruiting hands finish emerging; on **True Horn and False Horn** cultivars, the male axis degenerates cleanly on its own.[^uf-mg040][^fao-plantain-compendium]
2. **Cut mature-green (`~100 days` post-anthesis) before on-plant yellowing:** Even when growing for sweet black-skinned cooking dishes, harvest bunches **mature-green** (around `100 days` post-anthesis in `'Dominico Harton'`, when sharp angular finger ribs plump and round noticeably) so fruit avoids field splitting, fruit-bat/bird predation, and handling shatter.[^pmc-plantain-starch][^uf-mg040] Use a **two-person notch-and-catch cut** leaving a **`6–9 in` stalk handle**, cool bunches hanging in clean shade overnight, de-hand cleanly with a sharp knife, and rinse fresh latex in **soapy water + `0.5–1%` bleach**.[^morton-banana][^ctahr-ripening]

## Culinary stage guide: matching ripening chemistry to cooking method

<a id="green-vs-blackened-stages"></a>
Plantains transition dramatically across five postharvest peel and starch stages (`Stage 1` dark-green high resistant starch to `Stage 5` yellow-blackened sugar-rich softness) while resting off-plant at **`58–64 °F` (`15–17 °C`)**—never store unripe green hands below **`55 °F` (`13 °C`)**, which causes smoky peel bronzing and poor softening:[^pmc-plantain-starch][^ctahr-ripening][^fao-plantain-compendium]

1. **Mature-green (`Stage 1` — dense resistant starch, firm crisp texture, starchy savory profile):**
   - **Boiling & pounding:** Peel under running water (or lightly oil hands/knives to prevent sticky stain from thick green skin latex), cut into chunks, and boil **`20–50 minutes`** until tender; eat boiled or pound warm with pestle/mortar into traditional smooth elastic **`fufu` / `ntuba`** mash.[^fao-plantain-compendium][^fao-plantain-processing]
   - **Thin green plantain chips:** Slice green peeled fingers **`2 mm` thick** and deep-fry cleanly at **`160–170 °C` for `2–3 minutes`** (omit citric-acid anti-browning washes, which darken fried chip clarity and alter crispness).[^fao-plantain-compendium]
   - **Green plantain flour (`mutere`):** Sun- or cabinet-dry thinly sliced green pulp cleanly and mill into shelf-stable starchy flour.[^fao-plantain-processing]
2. **Half-ripe / Turning (`yellow with green ends` — balanced starch + emerging sugars):**
   - Ideal for slow whole-finger **charcoal or hearth roasting (`~15 minutes`)**, retaining structural bite while developing roasted sweet caramelized margins, or for savory-sweet flattened skillet cakes (`tostones`/`patacones`).[^fao-plantain-compendium]
3. **Full yellow to yellow-blackened (`Stage 4–5` — soft, golden, rich soluble sugars):**
   - When skins turn heavily mottled brown-to-black and yield softly to gentle squeezing, starches have hydrolyzed into free sugars that caramelize rapidly: fry sliced cubes or oblique strips (`alloco` / `dodo` / `maduros`) at **`160–180 °C` for `4–5 minutes`** until golden brown outside and custard-tender inside, or bake/steam for sweet preparations.[^fao-plantain-compendium][^fao-plantain-processing][^pmc-plantain-starch]

[^fao-plantain-compendium]: [FAO INPhO — Plantain: Post-Harvest Operations Compendium](https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Plantain.pdf).
[^fao-plantain-processing]: [FAO (x5045E) — Traditional Plantain Processing and Culinary Products](https://www.fao.org/4/x5045e/x5045E08.HTM).
[^pmc-plantain-starch]: [PMC10432965 — Dominico Harton (Musa AAB) maturity & resistant starch across ripening stages](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432965/).
[^ctahr-ripening]: [University of Hawaii CTAHR — Banana Ripening and Bunch Management](https://www3.ctahr.hawaii.edu/nelsons/banana/ripeningbunchmanagement.pdf).
[^morton-banana]: [Julia F. Morton, Fruits of Warm Climates — Banana](https://hort.purdue.edu/newcrop/morton/banana.html).
[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
