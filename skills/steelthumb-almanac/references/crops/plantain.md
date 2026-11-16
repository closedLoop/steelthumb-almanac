---
type: Crop
title: "Plantain"
description: "Starchy cooking Musaceae hybrid (Musa × paradisiaca L., AAB French and Horn/False Horn groups), distinguished from sweet dessert bananas by resistant cooking starch across green-to-blackened culinary stages, higher density plantings, severe banana weevil and Black Sigatoka vulnerability, clean corm paring or hot-water treatment, and heavy potassium feeding."
status: draft
sources:
  - id: grin-musa-paradisiaca
    title: "USDA-ARS GRIN-Global — Musa × paradisiaca L. taxonomy"
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70453
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
  - id: pr-plantain-banana
    title: "USDA Crop Profile — Plantain and Banana in Puerto Rico"
    resource: https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf
  - id: fao-plantain-compendium
    title: "FAO INPhO — Plantain: Post-Harvest Operations Compendium"
    resource: https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Plantain.pdf
  - id: pmc-plantain-starch
    title: "PMC10432965 — Dominico Harton (Musa AAB) maturity & resistant starch across ripening stages"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10432965/
  - id: musalit-weevil-ipm
    title: "Gold et al. / IITA (IN010181) — Biology and IPM of the banana weevil (Cosmopolites sordidus)"
    resource: https://www.musalit.org/viewPdf.php?file=IN010181_eng.pdf&id=14070
  - id: ctahr-pd50
    title: "University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf
  - id: fao-tr4-basics
    title: "FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics"
    resource: https://www.fao.org/tr4gn/tr4-basics/en/
steelthumb:
  ontology_version: "0.2"
  license: MIT
  taxon: "Musa × paradisiaca L."
  common_names:
    - "plantain"
    - "cooking plantain"
  crop_category: "fruit-and-nut"
  claims:
    - id: french-horn-aab-distinction
      kind: descriptive
      statement: "True cooking plantains are triploid Musa × paradisiaca (AAB) hybrids carrying Musa balbisiana starch-retaining genetics—divided into French plantains (persistent male flower axis with many smaller fruits) and Horn or False Horn plantains (reduced/absent male bud with fewer, large horn-curved fingers)—and differ culinary-wise from fresh sweet dessert bananas (Musa acuminata AA/AAA) by requiring cooking at every maturity stage."
      evidence:
        - source_id: grin-musa-paradisiaca
          relation: supports
          locator: "Taxon detail id=70453 (Musa AAB cooking plantains)"
        - source_id: uf-mg040
          relation: supports
          locator: "French vs Horn plantain subgroups"
        - source_id: fao-plantain-compendium
          relation: supports
          locator: "French, False Horn, and Horn classification"
    - id: starchy-cooking-stages
      kind: descriptive
      statement: "Plantains harvested mature-green (~100 days post-anthesis in 'Dominico Harton') hold dense resistant starch suited to boiling, pounding into fufu/ntuba, flour, and crisp thin chips, whereas post-harvest turning and yellow-blackened stages hydrolyze starch into soluble sugars suited to roasting and caramelized fried dodo/alloco."
      quantity:
        property: anthesis_to_green_harvest
        value: 100
        unit: days
      evidence:
        - source_id: pmc-plantain-starch
          relation: supports
          locator: "Stage 1–5 ripening, ~100 d anthesis harvest, resistant starch decline"
        - source_id: fao-plantain-compendium
          relation: supports
          locator: "Boiling, fufu, roasting, chips, and dodo/alloco preparation"
    - id: weevil-sigatoka-sensitivity
      kind: recommendation
      statement: "Unlike comparatively tolerant commercial Cavendish bananas, AAB plantains suffer acute yield losses (up to 40–50% escalating across ratoon cycles) and storm toppling from banana weevil (Cosmopolites sordidus) corm tunneling alongside severe defoliation from Black Sigatoka (Pseudocercospora fijiensis), requiring clean tissue-culture or pared/hot-water-treated suckers, pseudostem weevil traps, residue chopping, and regular 10–14 day leaf sanitation."
      evidence:
        - source_id: musalit-weevil-ipm
          relation: supports
          locator: "Plantain susceptibility (40–50% ratoon loss), paring, HWT, traps"
        - source_id: pr-plantain-banana
          relation: supports
          locator: "10–14 d Sigatoka deleafing, corm paring, 18 in pseudostem traps"
        - source_id: ctahr-pd50
          relation: supports
          locator: "Black Sigatoka >=10 clean leaves by flowering"
        - source_id: fao-tr4-basics
          relation: supports
          locator: "Biosecurity quarantine overlap across Musa blocks"
---

# Plantain (*Musa × paradisiaca* L.)

Plantain (*Musa × paradisiaca*, Musaceae `AAB` genomic group) is a major starchy tropical cooking staple grown from the same underground corm and herbaceous pseudostem architecture as sweet [dessert banana](../crops/banana-dessert.md) (*Musa acuminata*), yet distinct in chemistry, field density, pest vulnerability, and kitchen use.[^grin-musa-paradisiaca][^uf-mg040][^fao-plantain-compendium] Incorporating *M. balbisiana* heritage preserves dense resistant starch into physiological maturity so bunches can be eaten boiled, pounded, milled, or fried crisp **green**, or held to turn **yellow-blackened** for sweet roasted and fried dishes (`alloco`, `dodo`, `maduros`), while demanding much stricter attention to **banana weevil** corm sanitation and **Black Sigatoka** deleafing than commercial Cavendish clumps.[^fao-plantain-compendium][^pmc-plantain-starch][^musalit-weevil-ipm]

## Crop quick reference

| Aspect | Summary guidance & thresholds | Primary procedures / details |
| :--- | :--- | :--- |
| **Material** | *Musa × paradisiaca* L. (`AAB` starchy cooking group): **French plantains** (persistent male axis/bell, more slender fingers; e.g., `'Dominico'`) vs **Horn / False Horn plantains** (absent/degenerating male bud, fewer massive horn-shaped fingers; e.g., `'Maricongo'`, `'Harton'`, `'Macho'`). Plant certified **tissue culture** or clean pared/hot-water-treated **sword suckers** (`~50 cm` tall, `>=15 cm` corm). Distinct from fresh sweet [dessert banana](../crops/banana-dessert.md).[^grin-musa-paradisiaca][^uf-mg040][^fao-plantain-compendium] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#clean-corm-stock-and-paring) |
| **Site / Soil / pH** | Warm full sun (`78–86 °F`, stalling `<60 °F`, leaves freeze `<=32 °F`, sheltered against `25–45 mph` gusts) on rich moisture-retentive soil (`pH 5.5–7.0`, `65–70 in/yr` rain or irrigation). Zero tolerance for stagnant flooding—build `2–3 ft × 4–10 ft` raised drainage mounds on heavy/wet soils.[^uf-mg040][^pr-plantain-banana] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#density-mounds-and-desuckering) |
| **Planting / Spacing** | Field commercial plantains often plant denser than dessert bananas: **`6×6`, `6×7`, or `10×4 ft` (`~1,000–1,200 plants/ac`)** vs `8–10+ ft` clumps in windy yards. Desucker frequently to leave `1` mother + `1` narrow sword follower + `1` peeper (`rebar bud-gouging` unwanted water suckers).[^pr-plantain-banana][^uf-mg040] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#density-mounds-and-desuckering) |
| **Fertility / Moisture / Sanitation** | Heavy potassium demand on intensive plantains (`500–650 lb/ac K` on weathered upland soils or repeated `6-2-12` high-K blends); excess N bends stems and cuts bunch weight. Remove old/diseased foliage every **`10–14 days`** (`>50%` necrotic leaves) to hold **`>=10` functional leaves by flowering**.[^pr-plantain-banana][^ctahr-pd50] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#fertility-weevil-traps-and-sigatoka) |
| **Diagnostics / Investigate** | **Banana weevil (*Cosmopolites sordidus*)**: ragged corm galleries causing weak bunches, toppled pseudostems, and up to `40–50%` ratoon loss (`check fallen corms & use 18 in split pseudostem traps`). **Black Sigatoka**: pinpoint red-brown streaks coalescing into scorched leaf blights (`10–14 d` deleafing). Also check for **Cigar-End Rot**, **BBTV**, and **TR4** boot/tool hygiene.[^musalit-weevil-ipm][^pr-plantain-banana][^ctahr-pd50][^fao-tr4-basics] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#fertility-weevil-traps-and-sigatoka) |
| **Harvest & Cooking Stages** | Cut green bunches (`~100 days` post-anthesis for `'Dominico Harton'`, `~14–19 mo` cycle) leaving a `6–9 in` handle. **Mature-green:** high resistant starch for boiling (`20–50 min`), pounding (`fufu`/`ntuba`), and thin crisp chips (`2 mm` at `160–170 °C`, `2–3 min`). **Yellow-blackened (`58–64 °F` off-plant ripening; never chill `<55 °F`):** high sugar for charcoal roasting (`15 min`) and fried `dodo`/`alloco` (`160–180 °C`, `4–5 min`).[^pmc-plantain-starch][^fao-plantain-compendium] | [Harvest plantain across green and yellow-blackened cooking stages](../procedures/harvest-plantain.md#green-vs-blackened-stages) |
| **Safety / Quarantine** | Never plant unpared field suckers harboring subterranean weevils or burrowing nematodes: pare corm to clean white cortex, hot-water dip **`52–55 °C` (`15–27 min`)** (or `20%` neem / `10%` bleach), and cure `2 days` against `Erwinia` rot. Uphold strict tool/boot sanitation against soilborne **TR4** and **BBTV**.[^pr-plantain-banana][^musalit-weevil-ipm][^fao-tr4-basics] | [Establish, desucker, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md#clean-corm-stock-and-paring) |
| **Sources & Gaps** | Built on USDA GRIN (`id=70453`), USDA Puerto Rico Profile, FAO Plantain Post-Harvest Compendium & `x5045E`, IITA (`IN010181`), UF/IFAS (`MG040`), CTAHR (`pd-50`, ripening), Agroforestry *Musa*, Morton, FAO TR4, and PMC starch/weevil/Sigatoka papers. Cultivar-specific resistant cooking hybrids (e.g., FHIA) depend locally on quarantine release. | [Plantain Research Notes](../sources/plantain-research.md) |

## Botanical subgroups, starch behavior, and pest realities

<a id="french-horn-aab-distinction"></a>
*Musa × paradisiaca* cooking plantains carry the interspecific `AAB` genome (combining *M. acuminata* and *M. balbisiana*), producing taller angular fruits that generally remain starchy rather than meltingly sweet when raw and fall into two clear architectural forms.[^grin-musa-paradisiaca][^uf-mg040][^fao-plantain-compendium] **French plantains** retain an elongating sterile male rachis and terminal bud (`bell`), yielding numerous hands of thinner fingers, whereas **Horn and False Horn plantains** abort or lose the male axis early to concentrate energy into fewer, giant thick-skinned curved cooking fruits.[^uf-mg040][^fao-plantain-compendium]

<a id="starchy-cooking-stages"></a>
Unlike sweet [dessert banana](../crops/banana-dessert.md), whose starch turns quickly into free sugars before skins spot darkly, **plantain harvest and culinary quality hinge on intentional stage selection**: mature-green bunches (cut around `~100 days` post-anthesis as fruit ridges fill) carry predominantly insoluble resistant starch suited to savory boiling, pounding, flour milling, and crisp sliced chips, whereas post-harvest ambient holding unlocks enzymatic starch breakdown into golden caramelizing sugars prized at turning and **yellow-blackened (`alloco`/`dodo`)** frying and roasting stages.[^pmc-plantain-starch][^fao-plantain-compendium]

<a id="weevil-sigatoka-sensitivity"></a>
Agronomically, AAB plantains suffer markedly worse ratoon collapse than commercial AAA Cavendish blocks under **banana weevil (*Cosmopolites sordidus*)** pressure—where larvae tunnel deeply through corms, toppling heavy bunches and causing **`40–50%`** yield loss by second and third ratoons—and require vigilant **`10–14 day`** leaf stripping against **Black Sigatoka (*Pseudocercospora fijiensis*)** plus clean corm paring/hot-water sanitation when certified tissue culture is unavailable.[^musalit-weevil-ipm][^pr-plantain-banana][^ctahr-pd50][^fao-tr4-basics]

## Related procedures and sources

- [Establish, desucker, pare corms, trap weevils, and prune Sigatoka on plantain](../procedures/establish-plantain.md)
- [Harvest, de-latex, ripen off-plant, and cook plantain across green to yellow-blackened stages](../procedures/harvest-plantain.md)
- [Plantain source research and evidence synthesis](../sources/plantain-research.md)

[^grin-musa-paradisiaca]: [USDA-ARS GRIN-Global — Musa × paradisiaca L. taxonomy (id=70453)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70453).
[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
[^pr-plantain-banana]: [USDA Crop Profile — Plantain and Banana in Puerto Rico](https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf).
[^fao-plantain-compendium]: [FAO INPhO — Plantain: Post-Harvest Operations Compendium](https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Plantain.pdf).
[^pmc-plantain-starch]: [PMC10432965 — Dominico Harton (Musa AAB) maturity & resistant starch across ripening stages](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432965/).
[^musalit-weevil-ipm]: [Gold et al. / IITA (IN010181) — Biology and IPM of the banana weevil (Cosmopolites sordidus)](https://www.musalit.org/viewPdf.php?file=IN010181_eng.pdf&id=14070).
[^ctahr-pd50]: [University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf).
[^fao-tr4-basics]: [FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics](https://www.fao.org/tr4gn/tr4-basics/en/).
