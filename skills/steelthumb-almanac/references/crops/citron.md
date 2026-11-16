---
type: Crop
title: Citron
description: Ancient frost-tender ancestral Citrus medica prized for thick fragrant rind and non-bitter albedo (Diamante, Corsican, Etrog, Buddha’s Hand), distinct from cold-hardy ichandarin yuzu and sudachi.
status: draft
sources:
- id: morton-citron
  title: Citron (Citrus medica L.) — J. Morton (1987), Fruits of Warm Climates, Purdue NewCROP
  resource: https://hort.purdue.edu/newcrop/morton/citron.html
- id: grin-citron
  title: Taxon Citrus medica L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10745
- id: ucr-diamante
  title: Diamante citron, CRC 3523 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3523
- id: ucr-corsican
  title: Corsican citron, CRC 1795 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc1795
- id: ucr-buddhas-hand
  title: Buddha’s Hand citron (C. medica var. sarcodactylis), CRC 3768 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3768
- id: ucr-etrog
  title: Etrog citron, CRC 3891 — Givaudan Citrus Variety Collection at UCR
  resource: https://citrusvariety.ucr.edu/crc3891
- id: uga-b804
  title: Citrus Fruit for Southern and Coastal Georgia (Bulletin 804) — UGA Cooperative Extension
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: mu-buddha
  title: Buddha’s Hand Citron — A Truly Extraordinary Fruit — University of Missouri IPM (Warmund, 2013/2015)
  resource: https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/
- id: ucipm-bud-mite
  title: Citrus Bud Mite — UC IPM Pest Management Guidelines
  resource: https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/
- id: uf-hlb
  title: Citrus Greening FAQ — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
- id: citrus-eo-safety
  title: Citrus Essential Oils — A Review of Chemical Composition, Bioactivity, Safe Use, and Potential Applications
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ancestral-species-distinctness
    kind: descriptive
    statement: 'Citron (Citrus medica L.) is one of the three primary ancestral Citrus species, grown outdoors mainly in frost-free USDA Zones 10–11 as a slow-growing, thorny 8–15 ft shrub/small tree rather than a cold-hardy ichandarin hybrid.'
    evidence:
    - source_id: grin-citron
      relation: supports
      locator: Taxon Citrus medica L.
    - source_id: morton-citron
      relation: supports
      locator: Description and Climate
    - source_id: mu-buddha
      relation: supports
      locator: USDA Hardiness Zones 10–11 paragraph
  - id: extreme-frost-vulnerability
    kind: descriptive
    statement: 'Citron is among the most frost-tender Citrus species: trees enter winter dormancy late, sustain severe wood injury or death in the mid-to-high 20s °F (~-2 to -4 °C), and drop foliage at light freezing temperatures.'
    quantity:
      property: severe_freeze_injury_temp
      unit: degF
      min: 24
      max: 29
      basis: mid-to-high 20s °F damage/kill range cited by UGA Extension for citrons/lemons/limes
    evidence:
    - source_id: uga-b804
      relation: supports
      locator: Varieties (citron freeze sensitivity)
    - source_id: morton-citron
      relation: supports
      locator: Climate (late dormancy and frost/heat sensitivity)
  - id: thick-rind-and-cultivar-groups
    kind: descriptive
    statement: 'Citron fruit has thick aromatic peel and firm solid albedo with scant pulp, separating into acid purple-flushed types (Diamante, Etrog, pulp-free fingered Buddha’s Hand) and non-acid white-blossom types (Corsican).'
    evidence:
    - source_id: ucr-diamante
      relation: supports
      locator: Notes and The Citrus Industry description
    - source_id: ucr-corsican
      relation: supports
      locator: Notes (sweet/acidless Corsican)
    - source_id: ucr-buddhas-hand
      relation: supports
      locator: Description (C. medica var. sarcodactylis, solid albedo)
  - id: ritual-ungrafted-vs-culinary-stock
    kind: recommendation
    statement: 'Specify propagation lineage at purchase: ritual Sukkot Etrog trees require own-root seed/cuttings from un-grafted stock, whereas culinary or container trees use cuttings or vigorous grafted rootstocks (avoiding rough lemon gummosis risk).'
    evidence:
    - source_id: ucr-etrog
      relation: supports
      locator: Description and Growing etrogs in California
    - source_id: morton-citron
      relation: supports
      locator: Propagation (own-root cuttings vs budding)
  - id: dual-harvest-for-candying-or-ritual
    kind: recommendation
    statement: 'Pick green-mature citron (~5–6 in long × 3–4 in wide) for firm brined/candied peel processing, yellow winter fruit (Nov–Jan) for zest or aromatic display, and late-July–October (~5 oz) unblemished own-root fruit for Etrog ritual use.'
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Harvesting and Food Uses
    - source_id: ucr-etrog
      relation: supports
      locator: Season of harvest for Jewish ritual use
    - source_id: ucr-buddhas-hand
      relation: supports
      locator: Main season of ripeness and postharvest notes
  - id: bud-mite-and-thorn-management
    kind: recommendation
    statement: 'Protect hands/eyes around large stout spines, trim inward thorns and stake heavy branches to prevent fruit scarring, and monitor green angular twig buds (20× lens) plus fruit buttons for citrus bud mite distortion and HLB asymmetrical mottle.'
    evidence:
    - source_id: morton-citron
      relation: supports
      locator: Culture and Pests and Diseases
    - source_id: ucipm-bud-mite
      relation: supports
      locator: Damage and Management bud-dissection monitoring
    - source_id: uf-hlb
      relation: supports
      locator: What are the symptoms of HLB infection?
  - id: citron-peel-oil-coumarins
    kind: descriptive
    statement: 'Cold-pressed Citrus medica peel oil contains measurable coumarins and linear furocoumarins (reported at 0.2% oxypeucedanin and 2.5% citropten), warranting peel washing before zesting and phototoxicity precautions against skin-UV exposure to concentrated oils.'
    quantity:
      property: cold_pressed_oxypeucedanin_fraction
      unit: percent
      value: 0.2
      basis: GC-MS fraction in cold-pressed C. medica peel oil (Table 2)
    evidence:
    - source_id: citrus-eo-safety
      relation: supports
      locator: Section 3.2 Nonvolatile Compounds, Table 2, and Safe Use
---

# Citron (*Citrus medica*)

<a id="ancestral-species-distinctness"></a>
Citron (*Citrus medica* L.) is one of the **three ancient primary ancestral species** of cultivated *Citrus*, utterly separate from cold-hardy *Citrus ichangensis* hybrids (`yuzu` and `sudachi`).[^grin-citron][^morton-citron] An open, irregular, stiff-branched shrub or small tree growing **`8–15 ft` (`2.4–4.5 m`)** tall with large rumpled oblong leaves (`2.5–7 in`) on nearly wingless petioles, citron is suited permanently outdoors only in frost-free tropical/subtropical pockets (`USDA Zones 10–11`) and thrives elsewhere as a movable container specimen.[^morton-citron][^mu-buddha]

<a id="extreme-frost-vulnerability"></a>
Unlike yuzu (`~-8` to `-10 °C`), **citron breaks dormancy early, enters dormancy late, and suffers severe wood injury or death in the mid-to-high 20s °F (`~-2` to `-4 °C`)** as well as acute sensitivity to intense dry heat and drought.[^uga-b804][^morton-citron]

<a id="thick-rind-and-cultivar-groups"></a>
Fruits (`3.5–12 in` / `9–30 cm`) are cultivated almost entirely for thick, fragrant peel and firm solid white albedo rather than juice (scant pulp, or zero pulp/seeds in fingered **Buddha’s Hand**, *C. medica* var. *sarcodactylis*, whose violet/osmanthus scent derives largely from `beta`-ionone).[^morton-citron][^ucr-buddhas-hand] Cultivated types divide physiologically into **acid purple-flushed** cultivars (`'Diamante'`, `'Etrog'`, `'Buddha’s Hand'`) and **non-acid white-blossom** cultivars (`'Corsican'`).[^morton-citron][^ucr-diamante][^ucr-corsican]

<a id="ritual-ungrafted-vs-culinary-stock"></a>
Choosing propagation material depends sharply on end use: culinary growers propagate from deep-planted 2–4-year cuttings or grafted trees (`Yuma Ponderosa lemon`, `C. macrophylla`, `citremon` — avoiding gummosis-prone rough lemon and noting citron tends to overgrow rootstocks), whereas **Jewish Sukkot *etrog* ritual production requires un-grafted trees from strictly non-grafted own-root/seed lineage**.[^ucr-etrog][^morton-citron]

<a id="dual-harvest-for-candying-or-ritual"></a>
Pick firm **green-mature** citrons (`5–6 × 3–4 in`) for brine fermentation and candied albedo cubes, **full-yellow (`Nov–Jan`)** fruit for aromatic zest/table display, and **`~5 oz` late-July–October** unblemished fruits for *etrog* harvest—never leaving fruit hanging across years where increasing weight snaps branches.[^morton-citron][^ucr-etrog][^ucr-buddhas-hand]

<a id="bud-mite-and-thorn-management"></a>
Because heavy fruits swing beside **large stout spines**, prune low, stake burdened limbs, trim interfering thorns, and monitor young angular twigs (20× lens) and green fruit buttons for **citrus bud mite**, **rust mite**, **snow scale**, **branch knot**, and **HLB**.[^morton-citron][^ucipm-bud-mite][^uf-hlb]

<a id="citron-peel-oil-coumarins"></a>
Finally, concentrated cold-pressed *C. medica* peel essential oil contains measurable **`0.2%` oxypeucedanin (linear furocoumarin) and `2.5%` citropten**; wash waxy skins thoroughly before culinary zesting/candying and keep undiluted cold-pressed essential oils off UV-exposed skin.[^citrus-eo-safety]

## Quick reference

Seed-packet-style summary linking directly to establishment, overwintering, and peel/etrog harvest workflows inside this bundle.

| Field | Guidance |
| --- | --- |
| **Material** | Certified HLB/canker-free tree matching use: **Culinary (`Diamante`, `Corsican`, `Buddha's Hand`)** via semi-hardwood cuttings or grafted onto compatible `C. macrophylla`/`Yuma Ponderosa` rootstock (avoid rough lemon gummosis risk; note rootstock overgrowth); **Ritual Sukkot `Etrog`** strictly from verified un-grafted seed/cuttings. Monoembryonic seeds of culinary hybrids do not reliably come true ([propagation & rootstocks](../procedures/establish-citron.md#stock-and-lineage-choice)). |
| **Site, Soil & pH** | **Frost-free USDA 10–11 outdoors** (warm, wind-sheltered, full sun, deep well-drained soil `pH 6.0–7.0`, zero waterlogging) OR **large movable terracotta containers** overwintered indoors (`~10–18 °C` / `50–65 °F` with good light) using `1:1:1` acid-buffered mix or gritty peat-free citrus compost ([frost shelter & containers](../procedures/establish-citron.md#frost-and-container-shelter)). |
| **Planting & Spacing** | Spring planting; set crown **flush with soil grade**, keep mulch **`12 in` clear of trunk**, and plant own-root 2–4-yr stem cuttings deeply if rooting directly outdoors in warm zones. Acclimate container plants via **`1 week` partial shade** before every spring/autumn indoor move ([planting & seasonal moves](../procedures/establish-citron.md#planting-and-staking)). |
| **Care, Staking & Thorny Wood** | Open `8–15 ft` (`6–10 ft` Buddha's Hand) canopy bears heavy fruit on stiff limbs with **large stout spines**: prune low after spring flush, **prop heavy fruiting branches**, and **trim interfering spines** to stop wind scarring; wear gauntlet gloves and eye gear; halt outdoor fertilizer late summer & restrict container feed to **Apr–Aug/Sept** ([staking, thorns & pruning](../procedures/establish-citron.md#stake-and-trim-spines)). |
| **Diagnostics / Investigate** | **Rosetted shoot tips + bizarre distorted buds/flowers/fruits** -> dissect angular green-twig buds or lift green fruit buttons (`20×` lens) for **citrus bud mite** (`Eriophyes sheldoni`). **Asymmetrical blotchy mottle / aborted seeds** -> **HLB** (contact Extension; vs *symmetrical* zinc chlorosis). **Stem swellings / bark splits near ground** -> branch knot (`Sphaeropsis`) or *Phytophthora* gummosis ([mite & HLB diagnostics](../procedures/establish-citron.md#bud-mite-and-hlb-checks)). |
| **Harvest & Postharvest** | **Candied peel:** Pick firm **green-mature `5–6 × 3–4 in`** fruits (`~3 mo` after set), halve, **brine-ferment `~40 days`** (brine changed biweekly) OR **blanch fresh cubes `30 s` at `170 °F`** before graded sugar syruping. **Etrog ritual:** Pick **`~5 oz` July–Oct**, wrap in hemp fiber. **Buddha's Hand:** Harvest yellow **`Nov–Jan`**, hand-clean/buff crevices and process fast (molds rapidly, cannot run packing lines) ([candying, etrog & Buddha's Hand](../procedures/harvest-citron.md#candied-peel-green-harvest)). |
| **Safety & Quarantine** | **Large stout thorns** pose serious eye/hand puncture risks; **cold-pressed *C. medica* peel oil** carries `0.2%` oxypeucedanin / `2.5%` citropten (phototoxicity/skin risk—wash peels thoroughly before culinary zest/brining and keep concentrated oil off UV-exposed skin); never move backyard scions/fruit across citrus quarantines ([peel safety & Buddha's Hand care](../procedures/harvest-citron.md#peel-washing-and-oil-safety)). |
| **Sources & Research Gaps** | Verified via Morton (1987), USDA GRIN, UCR CRCs (`3523/1795/3768/3891`), UGA B804/B1589, UMN Extension, MU IPM, UC IPM Bud Mite / *Phytophthora* / HLB, UF/IFAS, RHS, Nakahigashi (2025), and Citrus EO Safety Review (`PMC13376701`). Open gaps: *C. medica*-specific orchard fertilization rates, indoor container fruiting pollination yields, and dry brine salt-concentration tolerances by cultivar ([citron research summary](../sources/citron-research.md)). |

Full workflows: [establish, stake, and overwinter citron](../procedures/establish-citron.md), [harvest and candy citron peel](../procedures/harvest-citron.md), and [research provenance](../sources/citron-research.md).

## Decisions needing more information

| Missing information | Affected decision | Next step |
| --- | --- | --- |
| Exact sea-salt brine concentration (`% NaCl`) and sulfur-dioxide omission limits during traditional 40-day citron peel fermentation | Standardizing safe home/small-scale brined candied peel fermentation without spoilage | Verify traditional Mediterranean/USDA food-preservation extension circulars specifying citron brine salinity and pH safety limits. |
| Cultivar-specific fertilizer schedules and `C. medica` micronutrient thresholds separate from sweet orange/lemon | Tuning spring-to-summer feeding for heavy-rind fruiting without burning container roots | Obtain horticultural trials comparing Diamante/Etrog nitrogen/potassium demands vs standard commercial lemon curves. |
| Controlled cold-injury temperatures comparing `C. medica` acid cultivars vs non-acid `'Corsican'` | Defining microclimate cover cutoffs in marginal Zone 9b/10a frost pockets | Search subtropical frost-chamber tests comparing *C. medica* morphotypes alongside Meyer lemon and key lime. |

[^morton-citron]: [Morton (1987) — Citron (Citrus medica L.), Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/citron.html)
[^grin-citron]: [USDA-ARS GRIN-Global — Taxon Citrus medica L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10745)
[^ucr-diamante]: [UCR Givaudan Citrus Variety Collection — Diamante citron CRC 3523](https://citrusvariety.ucr.edu/crc3523)
[^ucr-corsican]: [UCR Givaudan Citrus Variety Collection — Corsican citron CRC 1795](https://citrusvariety.ucr.edu/crc1795)
[^ucr-buddhas-hand]: [UCR Givaudan Citrus Variety Collection — Buddha’s Hand citron CRC 3768](https://citrusvariety.ucr.edu/crc3768)
[^ucr-etrog]: [UCR Givaudan Citrus Variety Collection — Etrog citron CRC 3891](https://citrusvariety.ucr.edu/crc3891)
[^uga-b804]: [UGA Cooperative Extension Bulletin 804 — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/)
[^mu-buddha]: [University of Missouri IPM — Buddha’s Hand Citron (Warmund, 2013/2015)](https://ipm.missouri.edu/meg/2013/12/Buddhas-Hand-Citron-A-Truly-Extraordinary-Fruit/)
[^ucipm-bud-mite]: [UC IPM Pest Management Guidelines — Citrus Bud Mite](https://ipm.ucanr.edu/agriculture/citrus/citrus-bud-mite/)
[^uf-hlb]: [UF/IFAS Gardening Solutions — Citrus Greening FAQ](https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/)
[^citrus-eo-safety]: [Citrus Essential Oils — Composition, Safe Use, and Phototoxicity Review (PMC13376701)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13376701/)
