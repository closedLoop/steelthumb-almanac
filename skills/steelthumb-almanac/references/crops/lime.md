---
type: Crop
title: 'Lime: Persian (Citrus × latifolia) and Key Lime (Citrus × aurantiifolia)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Citrus × latifolia (Yu. Tanaka) Tanaka (Persian/Tahiti/Bearss lime) and Citrus × aurantiifolia
    (Christm.) Swingle (Key/Mexican/West Indian lime), Rutaceae
  classification: Fruit and nut trees (tropical to warm-subtropical evergreen citrus)
  cultivar_note: >-
    Separates triploid, seedless, nearly thornless Persian/Tahiti ('Bearss') limes from diploid,
    heavily spined, seedy, ultra-aromatic Key/Mexican ('Kagzi', spineless 'Yung') limes; culinary
    aromatic-leaf makrut lime (Citrus hystrix) is covered separately.
  claims:
    - id: lime-persian-vs-key-identity
      kind: descriptive
      statement: >-
        Persian/Tahiti lime (Citrus × latifolia) is a nearly thornless, pollen-sterile triploid
        tree yielding 5–7.5 cm seedless fruit, whereas Key/Mexican lime (Citrus × aurantiifolia)
        is a densely spined 2–4 m tropical shrub bearing smaller 2.5–5 cm polyembryonic seeded
        fruit with stronger aroma, thinner peel, and greater frost sensitivity.
      evidence:
        - source_id: grin_persian
          relation: supports
        - source_id: grin_key
          relation: supports
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: nparks_key
          relation: supports
    - id: lime-cold-threshold
      kind: descriptive
      statement: >-
        Both limes are more cold-sensitive than Meyer lemon or kumquat: Key lime is more tender
        than true lemon, outdoor trees in temperate-subtropical margins suffer severe freeze damage
        or death in the mid-to-high 20s °F, and UK cool-greenhouse guidance keeps limes at or above
        10 °C (50 °F) in winter.
      quantity:
        property: greenhouse winter minimum temperature
        value: 10
        unit: °C
      evidence:
        - source_id: morton_key
          relation: supports
        - source_id: morton_tahiti
          relation: supports
        - source_id: uga_b804
          relation: supports
        - source_id: msstate_container
          relation: qualifies
        - source_id: rhs_citrus
          relation: supports
    - id: lime-drainage-limestone-substrate
      kind: recommendation
      statement: >-
        Grow limes only in sharply drained soil, mounded/trenched porous limestone, or coarse bark
        container media—stiff clays trigger Phytophthora root failure—while monitoring mainland sandy
        soils (periodic liming prevents thick-peeled light crops on Key lime) vs reef soils.
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: msstate_container
          relation: supports
        - source_id: uc_phyt_root
          relation: supports
    - id: lime-harvest-green-vs-yellow
      kind: recommendation
      statement: >-
        Pick Tahiti limes green once juice reaches at least 42% before tree yellowing triggers
        stylar-end breakdown, whereas fresh-market Key limes are harvested light-green and slightly
        soft to limit rind scald while dropped yellow fruit is collected for juice and oil.
      quantity:
        property: Tahiti lime minimum harvest juice content
        value: 42
        unit: percent
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: pmc_tahiti_fly
          relation: supports
    - id: lime-stylar-breakdown-and-canker
      kind: recommendation
      statement: >-
        Separate physiological stylar-end breakdown in oversized (>6.25 cm) turgid morning-picked
        Tahiti limes left in sun (prevented by dry late picks and 24 h precooling) from key-lime
        withertip (Gloeosporium limetticolum) and citrus canker (Xanthomonas citri), to which
        Mexican lime is highly susceptible.
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: morton_key
          relation: supports
        - source_id: pmc_canker
          relation: supports
    - id: lime-chilling-storage-split
      kind: descriptive
      statement: >-
        Tahiti limes store cleanly for 6–8 weeks near 10 °C (50 °F) without curing, whereas Key
        limes suffer chilling injury at 7 °C (44.6 °F) and must be held near 9 °C (48.2 °F) at
        85–90% relative humidity.
      quantity:
        property: Key lime chilling injury threshold
        value: 7.0
        unit: °C
      evidence:
        - source_id: morton_tahiti
          relation: supports
        - source_id: pmc_tahiti_fly
          relation: supports
        - source_id: morton_key
          relation: supports
    - id: lime-phytophotodermatitis-quarantine-canning
      kind: recommendation
      statement: >-
        Wash lime juice and peel oil promptly off skin before sunlight exposure to avoid severe
        furocoumarin phytophotodermatitis, observe HLB/ACP quarantine rules and spine protection,
        and use standardized bottled lime juice (not fresh lime juice) for safe boiling-water
        acidified canning.
      evidence:
        - source_id: pmc_furo
          relation: supports
        - source_id: cct_hlb
          relation: supports
        - source_id: nchfp_acid
          relation: supports
        - source_id: umn_canning
          relation: supports
sources:
  - id: grin_persian
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314293
  - id: grin_key
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10683
  - id: morton_tahiti
    resource: https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
  - id: morton_key
    resource: https://hort.purdue.edu/newcrop/morton/mexican_lime.html
  - id: nparks_key
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2810
  - id: uga_b804
    resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
  - id: msstate_container
    resource: https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
  - id: umd_citrus
    resource: https://extension.umd.edu/resource/growing-dwarf-citrus
  - id: rhs_citrus
    resource: https://www.rhs.org.uk/fruit/citrus/grow-your-own
  - id: uc_phyt_root
    resource: https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
  - id: uf_hlb
    resource: https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
  - id: pmc_tahiti_fly
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
  - id: pmc_canker
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
  - id: pmc_furo
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
  - id: cct_hlb
    resource: https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
  - id: nchfp_acid
    resource: https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
  - id: umn_canning
    resource: https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
---

# Lime: Persian (*Citrus × latifolia*) and Key Lime (*Citrus × aurantiifolia*)

<a id="lime-persian-vs-key-identity"></a>
Acid culinary limes split into two distinct species groups with different architecture, cold hardiness, propagation, disease vulnerability, and harvest timing (separate from both indoor container summaries in [dwarf lime](../crops/dwarf-lime.md) and leaf-culinary [makrut lime leaves](../crops/makrut-lime-leaves.md) of *Citrus hystrix*):

- **Persian / Tahiti / `'Bearss'` lime (*Citrus × latifolia* (Yu. Tanaka) Tanaka)**: A vigorous, nearly thornless 4.5–6 m (15–20 ft) triploid evergreen bearing sterile pollen and seedless oval-oblong fruit 5–7.5 cm long × 4–6.25 cm wide (`90–120 g`), smooth thin vivid-green peel turning pale-yellow at senescence[^grin_persian][^morton_tahiti][^pmc_tahiti_fly].
- **Key / Mexican / West Indian / `'Kagzi'` lime (*Citrus × aurantiifolia* (Christm.) Swingle)**: A 2–4 m (6.5–13 ft) tropical shrub armed with sharp 1 cm (`3/8 in`) axillary spines (rare spineless sports include `'Yung'` and `'Palmetto'`), small aromatic leaves, 2.5–5 cm thin-peeled green-to-yellow fruit packed with greenish polyembryonic seeds, and a sharper floral-citrus bouquet preferred for classic Key lime juice and distilled lime oil[^grin_key][^morton_key][^nparks_key].

## Quick Reference

| Aspect | Persian / Tahiti (*C. × latifolia*) | Key / Mexican (*C. × aurantiifolia*) | Source |
| :--- | :--- | :--- | :--- |
| **Material** | Triploid, seedless, almost thornless (`'Bearss'`, `'USDA No. 1/2'`); grafted on alemow/rough lemon or air-layered | Diploid, thorny (`1 cm` spines), seedy polyembryonic (`'Kagzi'`, spineless `'Yung'`/`'Palmetto'`) | [^morton_tahiti][^morton_key][^nparks_key] |
| **Cold Tolerance** | Hardier than Key lime, yet mid-to-high 20s °F injury outdoors; greenhouse `>=10 °C` (`50 °F`) | Most cold-tender commercial lime (more tender than true lemon); tropical/protected frost-free or indoor pots | [^morton_tahiti][^morton_key][^uga_b804][^rhs_citrus] |
| **Site / Soil / pH** | Sharp drainage, mounded beds or trenched oolitic limestone; bark pots indoors (`>=6–8 h` sun) | Drought-tolerant in tropics yet intolerant of clay/standing water; limestone or limed sand | [^morton_tahiti][^morton_key][^msstate_container][^umd_citrus] |
| **Planting / Spacing / Propagation** | `3–4.5 × 6 m` (`10–15 × 20 ft`) hedged or `6 × 6 m`; air-layers fruit 1 yr sooner but yield less than budded alemow | `7.5 m` (`25 ft`) or closer pots; seeds true-to-type (polyembryonic), fruiting `3–6 yr`; air-layers/budding beat cuttings | [^morton_tahiti][^morton_key] |
| **Care / Diagnostics** | Split high-N fertilizer (`4/yr` or `4-6-6` / 60 d) to prevent bark lesions; immune to withertip; red alga & scab | Rainfall drives *Gloeosporium* withertip and bacterial canker; inspect asymmetrical HLB mottling & root-rot drainage | [^morton_tahiti][^morton_key][^pmc_canker][^uf_hlb] |
| **Harvest & Storage** | Pick vivid green at `>=42%` juice (`8–12 picks/yr`); precool `24 h` to stop **stylar-end breakdown**; `6–8 wk` at `10 °C` | Pick light-green slightly soft for fresh (or gather fallen yellow fruit `2×/wk`); chill injury at `7 °C`, store `9 °C` / `85–90% RH` | [^morton_tahiti][^morton_key][^pmc_tahiti_fly] |
| **Safety & Food Rules** | Severe UVA **phytophotodermatitis** from furocoumarins; HLB/ACP quarantine; use commercial bottled juice (`>=1 Tbsp/pt`) for canning | Same furocoumarin + quarantine + canning rules, PLUS stiff `1 cm` axillary thorns during pruning/picking | [^pmc_furo][^morton_key][^cct_hlb][^nchfp_acid] |
| **Sources / Gaps** | Well documented in Morton, USDA GRIN, PMC, US/UK extensions; rootstock trials on modern HLB-tolerant lines thin (`sources/lime-research.md`) | Same plus limited temperate greenhouse cultivar trials on `'Yung'`/`'Palmetto'` (`sources/lime-research.md`) | — |

<a id="lime-cold-threshold"></a>
## Climate Sensitivity & Winter Boundaries

Neither acid lime tolerates sustained hard freezes: Mexican/Key lime is even more frost-tender than true lemon and succeeds in ground only in nearly frost-free tropical to ultra-mild subtropical pockets (`15–38 cm` / high warm moisture with dry drainage, yet drought-hardy once rooted), while Tahiti lime tolerates mainland southern Florida better than Key lime with wind/sprinkler frost protection[^morton_key][^morton_tahiti]. Across marginal Southeast states and container regions, limes suffer severe kill/damage in the mid-to-high 20s °F outdoors (`uga_b804`), so containers should come under protection before `-2.2 °C` (`28 °F`) and RHS glasshouse schedules maintain higher winter minimums (`>=10 °C` / `50 °F`) for limes than for true lemons (`5 °C`) or kumquats (`7 °C`)[^uga_b804][^msstate_container][^rhs_citrus].

<a id="lime-drainage-limestone-substrate"></a>
## Drainage, Rootstocks & Nutrition

Stiff clay soils and wet crowns invite rapid *Phytophthora* root rot in both species; commercial Florida plantings use scarified trenches or elevated mounds on porous oolitic limestone or deep sand, while pot growers rely on fast-draining pine-bark/sand (`4–5:1`) or gritty compost mixes[^morton_tahiti][^morton_key][^uc_phyt_root][^msstate_container]. On deep mainland Florida sands, periodic liming prevents Key limes from producing sparse, thick-peeled, low-juice crops[^morton_key]. Note two species-specific propagation rules: Tahiti lime's scarce monoembryonic seeds yield thorny, erratic seedlings (`<10%` true to type), so rely on virus-free `'USDA No. 1/2'` or `'Bearss'` budwood grafted onto alemow (`Citrus macrophylla`, yielding ~41 kg vs 29 kg on rough lemon for 2.1 m trees) or air-layers[^morton_tahiti]; by contrast, Key lime polyembryonic seeds breed true to parent, though sour-orange rootstock improves hurricane anchorage while unassisted stem cuttings make weak roots[^morton_key].

## Core Workflows

- **[Establish Lime](../procedures/establish-lime.md)** — Certified HLB/ACP quarantine sourcing, Persian vs Key rootstock/air-layer propagation, limestone mound/spacing rules, four-split fertilization (`4-6-6`), sharp-draining containers, and `>=10 °C` winter care.
- **[Harvest and Handle Lime](../procedures/harvest-lime.md)** — Judging green maturity (`>=42%` juice Tahiti vs light-green slightly soft Key lime), stopping **stylar-end breakdown** and oleocellosis, separating physiological breakdown from fungal withertip/canker, `9 °C` vs `10 °C` cold storage, and phytophotodermatitis/canning safety.

<a id="lime-harvest-green-vs-yellow"></a>
<a id="lime-stylar-breakdown-and-canker"></a>
<a id="lime-chilling-storage-split"></a>
## Harvest Timing, Stylar-End Breakdown & Disease Diagnostics

- **Green vs Yellow Timing**: Tahiti limes turn pale-yellow rapidly within days at room temperature after harvest and lose crisp color on the tree if over-held, so pick dark vivid green across `8–12` passes/year at `>=42%` juice[^morton_tahiti][^pmc_tahiti_fly]. Pick fresh-market Key limes light-green and slightly yielding to reduce dark-brown rind scald, or collect dropped yellow Key limes twice weekly for juice and oil processing[^morton_key].
- **Stylar-End Breakdown vs Withertip / Canker**: Oversized Tahiti limes (`>6.25 cm` / `2.5 in`) picked early in humid morning turgor and left in hot sun suffer rapid juice-vesicle rupture and brown apical softening (**stylar-end breakdown**, losses up to `40%` within `2 h` to days)—prevent by avoiding wet morning picks, shading field boxes, and precooling for `24 h`[^morton_tahiti]. In contrast, necrotic twig-tip dieback and young fruit lesions on Key lime indicate **withertip** (*Gloeosporium limetticolum*, to which Tahiti lime is immune) or **citrus canker** (*Xanthomonas citri* subsp. *citri*, to which Mexican lime is susceptible)[^morton_tahiti][^morton_key][^pmc_canker].
- **Asymmetrical HLB vs Deficiency Chlorosis**: Test any shoot showing asymmetrical blotchy leaf mottling crossing veins or small lopsided fruit with aborted seeds for HLB rather than misdiagnosing micronutrient chlorosis[^uf_hlb].
- **Storage Temperature Split**: Tahiti limes keep `6–8 weeks` at `10 °C` (`50 °F`) without curing, whereas Key limes develop chilling injury pitting at `7 °C` (`44.6 °F`) and require `9 °C` (`48.2 °F`) at `85–90%` RH[^morton_tahiti][^pmc_tahiti_fly][^morton_key].

<a id="lime-phytophotodermatitis-quarantine-canning"></a>
## Safety & Quarantine Boundaries

- **Phytophotodermatitis ("Margarita Burn")**: Lime peel and expressed juice are potent triggers of furocoumarin UVA phytophotodermatitis causing delayed painful erythema, vesicles, and dark linear pigmentation; wear nitrile/cotton protection when juicing or zesting in quantity and wash thoroughly before outdoor UV exposure[^pmc_furo].
- **Axillary Thorns & Quarantine**: Guard hands and eyes around stiff `1 cm` spines on Key lime[^morton_key]. Inside ACP/HLB quarantine regions, never move uncertified lime cuttings, potted plants, or stemmed/leafed fruit across quarantine lines[^cct_hlb].
- **Home-Canning Acidification**: Because fresh Key and Persian lime acidity fluctuates with ripeness and cultivar and rinds carry microbes, USDA/extension canning protocols specify **commercially bottled lemon or lime juice from concentrate** (`1 Tbsp/pint` or `2 Tbsp/quart` tomatoes) rather than fresh-squeezed juice for safe boiling-water acidification[^nchfp_acid][^umn_canning].

[^grin_persian]: USDA ARS GRIN-Global Taxonomy, *Citrus × latifolia* (syn. *C. × aurantiifolia* var. *latifolia*, Taxon 314293), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=314293
[^grin_key]: USDA ARS GRIN-Global Taxonomy, *Citrus × aurantiifolia* (Taxon 10683), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10683
[^morton_tahiti]: Morton, J.F. (1987), *Tahiti Lime* (*Citrus latifolia*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/tahiti_lime.html
[^morton_key]: Morton, J.F. (1987), *Mexican Lime* (*Citrus aurantifolia*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/mexican_lime.html
[^nparks_key]: Singapore NParks Flora & Fauna Web, *Citrus × aurantiifolia*, https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2810
[^uga_b804]: University of Georgia Extension Bulletin 804 (rev. Oct 2024), *Citrus Fruit for Southern and Coastal Georgia*, https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
[^msstate_container]: Mississippi State University Extension Publication P2542, *Growing Citrus in Containers in Mississippi*, https://extension.msstate.edu/publications/growing-citrus-containers-mississippi
[^umd_citrus]: University of Maryland Extension, *Growing Dwarf Citrus*, https://extension.umd.edu/resource/growing-dwarf-citrus
[^rhs_citrus]: Royal Horticultural Society (RHS), *Citrus: grow your own*, https://www.rhs.org.uk/fruit/citrus/grow-your-own
[^uc_phyt_root]: UC IPM Agriculture, *Citrus: Phytophthora Root Rot*, https://ipm.ucanr.edu/agriculture/citrus/phytophthora-root-rot/
[^uf_hlb]: UF/IFAS Gardening Solutions, *Citrus Greening FAQs*, https://gardeningsolutions.ifas.ufl.edu/care/pests-and-diseases/diseases/citrus-greening-faq/
[^pmc_tahiti_fly]: Follett et al. (PMC11508662), Green Persian lime (*Citrus latifolia*) storage, rapid yellowing, and nonhost testing, https://pmc.ncbi.nlm.nih.gov/articles/PMC11508662/
[^pmc_canker]: *Xanthomonas citri* subsp. *citri* citrus canker susceptibility across Mexican lime and citrus genotypes (PMC11788333), https://pmc.ncbi.nlm.nih.gov/articles/PMC11788333/
[^pmc_furo]: Citrus furocoumarin UVA phytophotodermatitis review and clinical case (PMC12503638), https://pmc.ncbi.nlm.nih.gov/articles/PMC12503638/
[^cct_hlb]: California Citrus Threat, *Huanglongbing Quarantine*, https://californiacitrusthreat.org/pest-disease/huanglongbing-quarantine/
[^nchfp_acid]: National Center for Home Food Preservation (NCHFP), *Tomato Acidification Directions*, https://nchfp.uga.edu/how/can/canning-tomatoes/tomato-acidification-directions/
[^umn_canning]: University of Minnesota Extension, *Canning Tomatoes (Acidification & Bottled Lemon/Lime Juice)*, https://extension.umn.edu/food/preparing/cooking-at-home/food-preservation/canning/tomatoes
