---
type: Crop
title: "Banana (dessert)"
description: "Giant herbaceous tropical monocot (Musa acuminata Colla AA/AAA fresh dessert cultivars including Cavendish, Gros Michel, Dwarf Red, and Lady Finger), separated from starchy cooking AAB plantains and managed with windbreaks, 3-sucker mat thinning, high potassium and water inputs, BBTV/Fusarium TR4 quarantine stock, and mature-green off-plant ripening."
status: draft
sources:
  - id: grin-musa-acuminata
    title: "USDA-ARS GRIN-Global — Musa acuminata Colla taxonomy"
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24706
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
  - id: uf-gardening-bananas
    title: "UF/IFAS Gardening Solutions — Bananas"
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/bananas/
  - id: morton-banana
    title: "Julia F. Morton, Fruits of Warm Climates — Banana"
    resource: https://hort.purdue.edu/newcrop/morton/banana.html
  - id: agroforestry-musa
    title: "Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)"
    resource: https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf
  - id: fao-tr4-basics
    title: "FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics"
    resource: https://www.fao.org/tr4gn/tr4-basics/en/
  - id: ctahr-bbtv-details
    title: "University of Hawaii CTAHR — Banana Bunchy Top Virus (BBTV) Symptoms & Transmission"
    resource: https://www3.ctahr.hawaii.edu/bbtd/downloads/bbtv-details.pdf
steelthumb:
  ontology_version: "0.2"
  license: MIT
  taxon: "Musa acuminata Colla"
  common_names:
    - "dessert banana"
    - "sweet banana"
  crop_category: "fruit-and-nut"
  claims:
    - id: taxonomy-and-dessert-separation
      kind: descriptive
      statement: "Sweet fresh dessert bananas derive mainly from diploid and triploid Musa acuminata (AA/AAA, such as 'Cavendish', 'Dwarf Cavendish', 'Williams', 'Gros Michel', 'Dwarf Red', and 'Lady Finger'/'Sucrier'), distinguishing them from starchy AAB cooking plantains (Musa × paradisiaca) that carry Musa balbisiana genetics and from non-edible cold-hardy ornamental Musa basjoo."
      evidence:
        - source_id: grin-musa-acuminata
          relation: supports
          locator: "Taxon detail id=24706 (AA/AAA/AAAA cultivars)"
        - source_id: uf-mg040
          relation: supports
          locator: "Types of Bananas vs Plantains"
        - source_id: uf-gardening-bananas
          relation: supports
          locator: "Dessert cultivars and ornamental M. basjoo warning"
    - id: temperature-and-wind-limits
      kind: descriptive
      statement: "Dessert bananas grow fastest at 78–82 °F (shoot growth) and 84–86 °F (fruit filling), stall or choke inflorescences below 60 °F, suffer leaf frostbite at 32 °F, and experience leaf shredding or pseudostem toppling above 25 mph (tall cultivars) to 45 mph (dwarf cultivars)."
      quantity:
        property: optimal_shoot_temperature
        min: 78
        max: 82
        unit: degF
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Temperature and Wind Limits"
        - source_id: agroforestry-musa
          relation: supports
          locator: "Wind Speeds 40–72 km/h"
    - id: high-k-water-and-mat-structure
      kind: recommendation
      statement: "Because future bunch size is locked in during the first 3–4 months of sucker life, supply uninterrupted soil moisture (1–1.5 in/wk or 4–6 in/mo) plus heavy potassium fertilization (e.g., 6-2-12 scaling up to 5–6 lb at fruiting), and prune mats down to 3–4 stems (1 fruiting mother + 1 half-grown sword sucker + 1–2 younger peepers)."
      quantity:
        property: weekly_water_demand
        min: 1.0
        max: 1.5
        unit: in_per_week
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Irrigation, Fertilizer, and Mat Pruning"
        - source_id: morton-banana
          relation: supports
          locator: "Nutrient removal (55 lb K vs 22 lb N per 5 t)"
    - id: biosecurity-bbtv-tr4-quarantine
      kind: recommendation
      statement: "Establish dessert bananas strictly from certified virus-indexed tissue-culture plantlets or clean narrow-leaved sword suckers because Banana Bunchy Top Virus (BBTV) spreads explosively via aphids unless insects are killed before whole-mat eradication, and Fusarium oxysporum f. sp. cubense Tropical Race 4 (TR4) decimates Cavendish-type AAA clones while persisting for decades in soil and contaminated tools or boots."
      evidence:
        - source_id: fao-tr4-basics
          relation: supports
          locator: "TR4 host range, soil persistence, and containment"
        - source_id: ctahr-bbtv-details
          relation: supports
          locator: "Morse code streaks, green J-hooks, aphid transmission"
        - source_id: uf-mg040
          relation: supports
          locator: "Clean Stock and Disease Control"
---

# Banana (dessert) (*Musa acuminata* Colla)

Dessert banana (*Musa acuminata*, Musaceae) is a fast-cycling, giant herbaceous perennial grown from an underground corm and overlapping leaf-sheath pseudostem for fresh sweet fruit.[^grin-musa-acuminata][^uf-mg040] Unlike starchy cooking [plantain](../crops/plantain.md) cultivars (*Musa × paradisiaca* AAB), pure *M. acuminata* `AA`/`AAA` cultivars convert starches rapidly to soluble sugars when ripened off the plant (`Cavendish` subgroups, `'Gros Michel'`, `'Dwarf Red'`, `'Lady Finger'`), demand unbroken wind shelter and high potassium inputs during early sucker development, and sit directly in the crosshairs of **Banana Bunchy Top Virus (BBTV)** and ***Fusarium* Tropical Race 4 (TR4)**.[^uf-mg040][^uf-gardening-bananas][^fao-tr4-basics]

## Crop quick reference

| Aspect | Summary guidance & thresholds | Primary procedures / details |
| :--- | :--- | :--- |
| **Material** | *Musa acuminata* Colla (`AA`, `AAA`, `AAAA` fresh sweet types): compact wind-resilient **`'Dwarf Cavendish'`**, **`'Williams'`**, **`'Grand Nain'`**, aromatic **`'Gros Michel'`** (Race 1-susceptible), **`'Dwarf Red'`**, or **`'Lady Finger'`** (`'Sucrier'`). Use certified virus-free tissue culture or clean narrow-leaved **sword suckers** (`~50 cm` tall, `>=15 cm` corm diameter). Never confuse culinary fruit types with ornamental *M. basjoo* or starchy [plantain](../crops/plantain.md).[^grin-musa-acuminata][^uf-mg040][^uf-gardening-bananas] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#clean-stock-and-biosecurity) |
| **Site / Soil / pH** | Warm full sun (`78–86 °F`; choking/stalling `<60 °F`, leaves freeze `<=32 °F`). Leeward windbreak essential (`>25 mph` topples tall types; `>45 mph` snaps dwarf mats). Deep rich moist soil at **`pH 5.5–7.0`** (`5.5–7.5` tolerance); zero flooding tolerance—plant atop **`2–3 ft × 4–10 ft` raised mounds** on poorly drained yards.[^uf-mg040][^agroforestry-musa] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#site-windbreak-and-spacing) |
| **Planting / Spacing** | Space field/commercial dessert rows **`6×8` to `6×10 ft`** (`~700–880 plants/ac`); give backyard mats **`8–10+ ft`** clearance per clump (`1–2` clumps sufficient per household) with deep organic mulch clear of pseudostems.[^uf-mg040][^morton-banana] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#site-windbreak-and-spacing) |
| **Fertility / Moisture / Mat Care** | Bunch size is set in the **first `3–4 months`**—maintain **`1–1.5 in/wk`** (`4–6 in/mo`) steady moisture and feed high-potash blends such as **`6-2-12`** (`0.5–1 lb` every `2 mo` young, building to **`5–6 lb`** at fruiting). Thin mats to **`3–4` stems total**: `1` fruiting **mother** + `1` half-grown **sword-sucker daughter** + `1–2` younger **peepers**; cut out broad-leaved water suckers and rebar-gouge unwanted buds.[^uf-mg040][^morton-banana] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#mat-thinning-and-feeding) |
| **Diagnostics / Investigate** | **BBTV (`Morse code` broken dark green midrib streaks + `green J-hooks` + upright brittle rosette)**: kill `Pentalonia` aphids **FIRST** before uprooting/incinerating the entire mat. **Fusarium wilt (`TR4` vs `Race 1`)**: yellowing old leaves collapsing at petioles + reddish-brown vascular staining inside cut pseudostem (devastates `Cavendish`; strict boot/tool/soil quarantine). **Black Sigatoka**: keep `>=10` clean leaves by flowering (`>50%` necrotic de-trashing).[^ctahr-bbtv-details][^fao-tr4-basics][^uf-mg040] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#quarantine-and-disease-diagnostics) |
| **Harvest & Storage** | Snap off male flower bud below last female hand; harvest mature-green (`7–14 days` before on-plant yellowing) when finger angles round (`75%` full) leaving a **`6–9 in` stalk handle**. Cool overnight, wash latex in soap + `0.5–1%` bleach, ripen at **`58–64 °F` (`15–17 °C`)**, and hold strictly **above `55 °F` (`13 °C`)** to avoid gray chilling skin scald.[^uf-mg040][^morton-banana] | [Harvest, de-latex, ripen, and store dessert banana](../procedures/harvest-banana-dessert.md#harvest-angular-fullness) |
| **Safety / Quarantine** | Biosecurity is the prime orchard safety rule: moving dirty suckers, contaminated machetes, or unwashed soil spread both **BBTV** and **TR4** (`decades` soil persistence). Avoid unauthorized systemic insecticides on home fruit mats; suberize cut planting corms `2 days` against `Erwinia` soft rot.[^fao-tr4-basics][^agroforestry-musa] | [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md#clean-stock-and-biosecurity) |
| **Sources & Gaps** | Anchored in UF/IFAS (`MG040`, Gardening Solutions), UH CTAHR (`BBTV1`, `PD-12`, `pd-50`, ripening), FAO `TR4GN`, Agroforestry *Musa*, USDA GRIN (`id=24706`), Morton, and Puerto Rico USDA crop profile. Home ethylene-chamberless yellowing rates and small-yard TR4 molecular testing access vary locally. | [Banana (dessert) Research Notes](../sources/banana-dessert-research.md) |

## Botany, cultivar separation, and physiological drivers

<a id="taxonomy-and-dessert-separation"></a>
Cultivated sweet dessert bananas belong chiefly to *Musa acuminata* Colla genomic groups `AA` (e.g., thin-skinned sugary `'Lady Finger'` / `'Sucrier'`) and sterile triploid `AAA` (dominant export and yard selections `'Dwarf Cavendish'`, `'Grand Nain'`, `'Williams'`, tall heirloom `'Gros Michel'`, and `'Dwarf Red'`).[^grin-musa-acuminata][^uf-mg040][^uf-gardening-bananas] Because their triploid ovaries develop parthenocarpically into sweet, low-acid dessert pulp upon ripening off the stalk, they occupy a distinct horticultural niche from `M. × paradisiaca` (`AAB`) starchy cooking [plantains](../crops/plantain.md) and wholly ornamental `Musa basjoo` grown strictly for cold-hardy foliage.[^uf-mg040][^uf-gardening-bananas]

<a id="temperature-and-wind-limits"></a>
Every pseudostem is a concentric spiral of leaf sheaths wrapped around a central floral meristem that climbs upward and emerges months after sucker initiation; rapid expansion favors warm temperatures (**`78–82 °F`** for shoot emergence and **`84–86 °F`** for fruit sizing), whereas cool winters below **`60 °F`** halt extension and trap emerging flower stalks inside the pseudostem (`choking`).[^uf-mg040] Although surface leaves blacken at **`32 °F`**, the subterranean rhizome/corm commonly resprouts if deeply mulched and spared prolonged freezes.[^uf-mg040] Because shallow root anchorage supports `10–20 ft` trunks laden with heavy bunches, wind gusts above **`25 mph`** shred foliage on tall types and storms reaching **`45 mph`** snap even compact Cavendish stems.[^uf-mg040][^agroforestry-musa]

<a id="high-k-water-and-mat-structure"></a>
Potential bunch hand count and finger number are physiologically determined during the **first `3–4 months`** after planting or sucker release (`peeper` to early follower stage), making early drought stress or potassium starvation irreversible for that cycle.[^uf-mg040] A `5-ton` harvest removes roughly `55 lb` potassium (`K`) versus `22 lb` nitrogen (`N`), so heavy high-potash fertilization (`6-2-12`) paired with steady moisture (`1–1.5 in/wk`) and disciplined `3`-generation mat thinning (mother/daughter/granddaughter) sustains continuous cycles without mutual shading.[^uf-mg040][^morton-banana]

<a id="biosecurity-bbtv-tr4-quarantine"></a>
Vegetatively propagated banana mats face two catastrophic vascular threats: **Banana Bunchy Top Virus (BBTV)**—vectored persistently by banana aphids (*Pentalonia nigronervosa*) and spread between yards in infected suckers—and ***Fusarium* wilt Tropical Race 4 (TR4)**, a soilborne fungus producing chlamydospores that survive **decades** on wet soil, machetes, boots, and floodwater while killing >80% of edible cultivars including Race-1-resistant `'Cavendish'`.[^fao-tr4-basics][^ctahr-bbtv-details][^uf-mg040] Never transplant mystery roadside suckers, disinfect blades between mats, and monitor leaves closely before pruning or sharing offsets.[^fao-tr4-basics][^ctahr-bbtv-details]

## Related procedures and sources

- [Establish, thin mats, fertilize, and safeguard dessert banana](../procedures/establish-banana-dessert.md)
- [Harvest, de-latex, ripen, and store dessert banana](../procedures/harvest-banana-dessert.md)
- [Dessert banana source research and evidence synthesis](../sources/banana-dessert-research.md)

[^grin-musa-acuminata]: [USDA-ARS GRIN-Global — Musa acuminata Colla taxonomy (id=24706)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=24706).
[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
[^uf-gardening-bananas]: [UF/IFAS Gardening Solutions — Bananas](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/bananas/).
[^morton-banana]: [Julia F. Morton, Fruits of Warm Climates — Banana](https://hort.purdue.edu/newcrop/morton/banana.html).
[^agroforestry-musa]: [Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)](https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf).
[^fao-tr4-basics]: [FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics](https://www.fao.org/tr4gn/tr4-basics/en/).
[^ctahr-bbtv-details]: [University of Hawaii CTAHR — Banana Bunchy Top Virus (BBTV) Symptoms & Transmission](https://www3.ctahr.hawaii.edu/bbtd/downloads/bbtv-details.pdf).
