---
type: Procedure
title: "Establish, thin mats, fertilize, and safeguard dessert banana"
description: "Clean tissue-culture and sword-sucker establishment, windbreaks and flood mounds, 3-sucker mother/daughter/granddaughter mat thinning with rebar bud-gouging, high-potassium watering, Black Sigatoka deleafing, BBTV aphid-first roguing, and Fusarium TR4 quarantine for Musa acuminata."
status: draft
sources:
  - id: uf-mg040
    title: "UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape"
    resource: https://ask.ifas.ufl.edu/publication/MG040/pdf
  - id: agroforestry-musa
    title: "Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)"
    resource: https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf
  - id: pr-plantain-banana
    title: "USDA Crop Profile — Plantain and Banana in Puerto Rico"
    resource: https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf
  - id: morton-banana
    title: "Julia F. Morton, Fruits of Warm Climates — Banana"
    resource: https://hort.purdue.edu/newcrop/morton/banana.html
  - id: ctahr-bbtv-details
    title: "University of Hawaii CTAHR — Banana Bunchy Top Virus (BBTV) Symptoms & Transmission"
    resource: https://www3.ctahr.hawaii.edu/bbtd/downloads/bbtv-details.pdf
  - id: ctahr-bbtv-confuse
    title: "University of Hawaii CTAHR — Conditions Easily Confused with BBTV"
    resource: https://www3.ctahr.hawaii.edu/bbtd/confuse.asp
  - id: ctahr-bbtv1
    title: "University of Hawaii CTAHR (BBTV1) — Controlling Banana Bunchy Top Disease"
    resource: https://www3.ctahr.hawaii.edu/bbtd/downloads/BBTV1.pdf
  - id: ctahr-pd12
    title: "University of Hawaii CTAHR (PD-12) — Banana Bunchy Top Eradication Protocol"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-12.pdf
  - id: ctahr-pd50
    title: "University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf
  - id: fao-tr4-basics
    title: "FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics"
    resource: https://www.fao.org/tr4gn/tr4-basics/en/
  - id: pmc-fusarium-tr4
    title: "PMC8066237 — Fusarium Wilt of Banana (Race 1 vs TR4)"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8066237/
steelthumb:
  ontology_version: "0.2"
  license: MIT
  claims:
    - id: clean-stock-and-biosecurity
      kind: recommendation
      statement: "Plant certified virus-indexed tissue-culture plantlets or clean narrow-leaved sword suckers (~50 cm tall, >=15 cm corm diameter) rather than broad-leaved water suckers or uninspected clumps; pare and sanitize any traditional corm stock, allow a 2-day suberization cure to stop Erwinia soft rot, and scrub tools/footwear between sites against Fusarium TR4 soil chlamydospores."
      quantity:
        property: sword_sucker_minimum_corm_diameter
        value: 15
        unit: cm
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Propagation: tissue culture vs sword suckers vs water suckers"
        - source_id: agroforestry-musa
          relation: supports
          locator: "50 cm / 15 cm sword sucker, 10% bleach, 2-day cure"
        - source_id: fao-tr4-basics
          relation: supports
          locator: "Decades soil survival and tool/boot exclusion"
    - id: site-windbreak-and-spacing
      kind: recommendation
      statement: "Place mats in wind-sheltered full sun on deep pH 5.5–7.0 soils (raised 2–3 ft by 4–10 ft mounds where drainage lags), spacing dessert fields 6×8 to 6×10 ft (700–880/ac) or backyard clumps 8–10+ ft apart and propping heavy fruiting pseudostems against 25–45 mph wind snapping."
      quantity:
        property: preferred_soil_ph
        min: 5.5
        max: 7.0
        unit: pH
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Site Selection, Wind Protection, Mounds"
        - source_id: pr-plantain-banana
          relation: supports
          locator: "Banana spacing 6×8 to 6×10 ft (700–880/ac)"
        - source_id: morton-banana
          relation: supports
          locator: "Planting holes and windbreaks"
    - id: mat-thinning-and-feeding
      kind: recommendation
      statement: "Maintain only 3–4 pseudostems per mat (1 fruiting mother + 1 half-grown narrow sword-sucker daughter + 1–2 young peepers), slice unwanted suckers flush at soil and gouge central buds with rebar, irrigate 1–1.5 in/wk (4–6 in/mo) without lapse, and apply balanced high-potassium fertilizer such as 6-2-12 scaling from 0.5–1 lb every 2 months up to 5–6 lb by fruiting."
      quantity:
        property: bearing_mat_stems_max
        min: 3
        max: 4
        unit: stems
      evidence:
        - source_id: uf-mg040
          relation: supports
          locator: "Mat Thinning, Rebar Bud Gouging, Water & 6-2-12 Fertilizer"
        - source_id: morton-banana
          relation: supports
          locator: "High-K demand vs excess nitrogen"
    - id: quarantine-and-disease-diagnostics
      kind: recommendation
      statement: "Scout clumps twice monthly for BBTV Morse-code streaking and green J-hooks (separating them from CMV or Ca/B curl), kill aphids with approved contact control BEFORE destroying an entire infected mat, preserve >=10 clean leaves by flowering via >50%-necrotic leaf de-trashing for Black Sigatoka control, and quarantine any Cavendish yellowing/petiole-buckling mat with dark internal vascular streaks for Fusarium TR4 exclusion."
      evidence:
        - source_id: ctahr-bbtv1
          relation: supports
          locator: "Twice-monthly scouting and aphid-first eradication"
        - source_id: ctahr-bbtv-details
          relation: supports
          locator: "Morse code streaks and green J-hooks"
        - source_id: ctahr-bbtv-confuse
          relation: supports
          locator: "Differentiating CMV and Ca/B deficiency from BBTV"
        - source_id: ctahr-pd12
          relation: supports
          locator: "Whole-mat eradication and insecticide prohibition"
        - source_id: ctahr-pd50
          relation: supports
          locator: "Black Leaf Streak 10-leaf target and >50% deleafing"
        - source_id: pmc-fusarium-tr4
          relation: supports
          locator: "Race 1 Gros Michel vs TR4 Cavendish susceptibility"
  relations:
    - predicate: applies_to
      target: /crops/banana-dessert.md
---

# Establish, thin mats, fertilize, and safeguard dessert banana

Follow these quarantine, wind-shelter, sucker-thinning, and feeding rules when planting and managing [dessert banana](../crops/banana-dessert.md).

## Clean planting material and biosecurity

<a id="clean-stock-and-biosecurity"></a>
1. **Start exclusively with certified clean tissue culture or inspected sword suckers:** Certified tissue-culture plantlets arrive free of nematodes, banana weevils, **BBTV**, and **Fusarium TR4**.[^uf-mg040][^fao-tr4-basics] If sourcing vegetatively from a proven healthy mother mat, choose **narrow-leaved sword suckers** (`~50 cm` tall with a stout **`>=15 cm` corm diameter** and deep organic junction), never spindly broad-leaved **water suckers** that fruit poorly (`maidenheads` or `peepers` with firm clean corms are secondary options).[^uf-mg040][^agroforestry-musa]
2. **Sanitize, suberize, and quarantine tools:** Trim dead roots and dark necrotic corm pockets cleanly, dip in `10%` household bleach solution (`Agroforestry` option when certified tissue culture is unavailable), and **air-cure `2 days`** in shaded airflow so cut corm surfaces suberize against `Erwinia` bacterial soft rot before setting into moist soil.[^agroforestry-musa] Clean mud off boots, shovels, and machetes with bleach or quaternary sanitizer between blocks because TR4 chlamydospores travel passively in sticky soil.[^fao-tr4-basics]

## Site selection, wind shelter, mounding, and spacing

<a id="site-windbreak-and-spacing"></a>
1. **Shelter foliage and drain floodplains:** Site mats in warm full sun sheltered on windward sides by living windbreaks or buildings; even compact **`'Dwarf Cavendish'`** tears leaves above `25 mph` and faces pseudostem snapping near `45 mph`, whereas tall cultivars (`'Gros Michel'`, `'Lady Finger'`) require guyed/bamboo Y-props once heavy bunches form.[^uf-mg040][^agroforestry-musa] Soil should read **`pH 5.5–7.0`** (`5.5–7.5` wide tolerance); wherever rainwater lingers or water tables lie shallow, build **`2–3 ft × 4–10 ft` raised mounds** before planting.[^uf-mg040][^agroforestry-musa]
2. **Space according to production scale:** Plant dessert groves at **`6×8` to `6×10 ft`** (`~700–880 mats/ac`), or give backyard mats **`8–10+ ft`** spacing in deep wide holes (`18×15 in` to `3×2 ft` on compacted ground) topdressed with `4–6 in` coarse organic mulch pulled slightly away from emerging pseudostems.[^uf-mg040][^pr-plantain-banana][^morton-banana]

## 3-sucker mat thinning, hydration, and high-potassium feeding

<a id="mat-thinning-and-feeding"></a>
1. **Enforce a strict 3-generation mat (`3–4` stems maximum):** Left unpruned, crowded mats exhaust soil moisture and produce tiny crooked bunches (`12–16 mo` first cycle).[^uf-mg040][^morton-banana] Retain only:
   - **`1` fruiting mother** pseudostem,
   - **`1` strong half-grown daughter** (`sword sucker` spaced cleanly on the best sunlit side), and
   - **`1–2` small replacement peepers** (`granddaughters`).[^uf-mg040]
   Slice off all surplus suckers and broad-leaved water suckers flush at the ground, then **plunge a narrow rebar/chisel into each cut center** to destroy the central meristematic growing point (`bud gouging`) so removed shoots stop sprouting back.[^uf-mg040]
2. **Supply uninterrupted water and heavy potassium from month 1:** Because hand and finger count lock in during the **first `3–4 months`** of pseudostem growth, deliver **`1–1.5 in/wk` (`4–6 in/mo`)** split evenly through dry periods (never allowing leaf folding/collapse).[^uf-mg040] Feed high-potassium formulations such as **`6-2-12`** (plus minor elements; potassium export runs more than double nitrogen per ton harvested), increasing evenly from **`0.5–1 lb` every `2 months`** on young plantings up to **`5–6 lb`** as mature mats enter flowering.[^uf-mg040][^morton-banana] After harvesting the mother bunch, allow its cut stump to dehydrate gradually if healthy rather than clear-cutting it prematurely, returning water/nutrients to the daughter follower (remove chopped residue cleanly wherever weevils threaten).[^morton-banana]

## Field diagnostics & quarantine response

<a id="quarantine-and-disease-diagnostics"></a>
Scout young emerging cigar leaves and lower foliage every **`2 weeks`**:[^ctahr-bbtv1]

- **Banana Bunchy Top Virus (`BBTV` — aphicide-first whole-mat destruction):** Check young leaves and undersides of lower petioles for **broken dark-green dot-dash `"Morse code"` streaks** and **`green J-hooks`** curving downward along the midrib edge, escalating to narrow pale-margined leaves bunched upright at the crown (`bunched top`).[^ctahr-bbtv-details][^ctahr-bbtv1] Compare carefully against **Cucumber Mosaic Virus** (broad chlorotic blotches without J-hooks), **Ca/B deficiency**, or herbicide distortion (`CTAHR` confusion guide).[^ctahr-bbtv-confuse] **If BBTV is confirmed:** NEVER chop or pull the clump first—**treat `Pentalonia nigronervosa` banana aphids (and attending ants) on the infected mat first** with an approved fast-knockdown oil/soap/registered contact insecticide (avoid unauthorized systemic insecticides on fruit clumps), wait per label until vectors are dead, then dig up, chop-dry, bury deep, or incinerate **100% of mother, suckers, and corm pieces**.[^ctahr-bbtv1][^ctahr-pd12]
- **Fusarium wilt (`TR4` vs `Race 1`):** Older leaves turn bright yellow from margins inward, buckle downward like a skirt around the pseudostem, and reveal **reddish-brown to black vascular streaks** inside a split pseudostem and corm.[^fao-tr4-basics][^pmc-fusarium-tr4] Race 1 collapses `'Gros Michel'`, while **TR4 (`VCG 01213/01216`)** kills **Cavendish (`AAA`)** as well as most cultivars; immediately quarantine the mat/zone, disinfect shoes/tools, stop soil/water outflow, and contact agricultural authorities—nothing cures infested soil for decades.[^fao-tr4-basics][^pmc-fusarium-tr4]
- **Black Leaf Streak / Black Sigatoka (`Mycosphaerella fijiensis`):** Reddish-brown specks elongate into dark necrotic bands coalescing across leaves (`juvenile sucker blotches` can mimic mild spots without hurting adult stalks).[^ctahr-pd50] Maintain **`>=10` clean functional leaves by flowering** by systematically pruning off older leaves once **`>50%` necrotic** and improving single/double-row air movement so upper leaves stay dry and bunches do not prematurely ripen on the stalk.[^ctahr-pd50]

[^uf-mg040]: [UF/IFAS Extension (MG040 / HS10) — Banana Growing in the Florida Home Landscape](https://ask.ifas.ufl.edu/publication/MG040/pdf).
[^agroforestry-musa]: [Elevitch et al., Agroforestry Guides — Musa species (banana and plantain)](https://agroforestry.org/images/pdfs/Musa-banana-plantain.pdf).
[^pr-plantain-banana]: [USDA Crop Profile — Plantain and Banana in Puerto Rico](https://ipmdata.ipmcenters.org/documents/cropprofiles/PRplantainbanana.pdf).
[^morton-banana]: [Julia F. Morton, Fruits of Warm Climates — Banana](https://hort.purdue.edu/newcrop/morton/banana.html).
[^ctahr-bbtv-details]: [University of Hawaii CTAHR — Banana Bunchy Top Virus (BBTV) Symptoms & Transmission](https://www3.ctahr.hawaii.edu/bbtd/downloads/bbtv-details.pdf).
[^ctahr-bbtv-confuse]: [University of Hawaii CTAHR — Conditions Easily Confused with BBTV](https://www3.ctahr.hawaii.edu/bbtd/confuse.asp).
[^ctahr-bbtv1]: [University of Hawaii CTAHR (BBTV1) — Controlling Banana Bunchy Top Disease](https://www3.ctahr.hawaii.edu/bbtd/downloads/BBTV1.pdf).
[^ctahr-pd12]: [University of Hawaii CTAHR (PD-12) — Banana Bunchy Top Eradication Protocol](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-12.pdf).
[^ctahr-pd50]: [University of Hawaii CTAHR (PD-50) — Black Leaf Streak (Black Sigatoka) of Banana](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/pd-50.pdf).
[^fao-tr4-basics]: [FAO Global Network on TR4 — Fusarium Wilt Tropical Race 4 Basics](https://www.fao.org/tr4gn/tr4-basics/en/).
[^pmc-fusarium-tr4]: [PMC8066237 — Fusarium Wilt of Banana (Race 1 vs TR4)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8066237/).
