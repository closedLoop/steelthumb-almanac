---
type: Procedure
title: Macropropagate, Transplant, and Protect Enset
description: Establishing Ethiopian highland Ensete ventricosum via mother-corm apical meristem destruction and splitting, multi-stage nursery transplanting to 2.5 × 2.5 m field spacing, fire/bleach tool sterilization against Xanthomonas wilt, and Pratylenchus goodeyi clean-sucker sanitation.
status: draft
sources:
- id: borrell-2019
  title: Enset in Ethiopia — a poorly characterized but resilient starch staple — Borrell et al. (2019, PMC6526316)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6526316/
- id: yemataw-2018
  title: Traditional enset macropropagation and nursery practices — Yemataw et al. (2018, Fruits)
  resource: https://revues.cirad.fr/index.php/fruits/article/download/37081/37082/42173
- id: haile-2021
  title: Mother corm splitting and apical meristem removal in enset — Haile, Tesfaye, & Olango (2021, PMC8606348)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8606348/
- id: nakato-2018
  title: Epidemiology and control of Xanthomonas wilt in banana and enset — Nakato, Mahuku, & Coutinho (2018, PMC6638165)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6638165/
- id: kidane-2021
  title: Pratylenchus goodeyi prevalence in Ethiopian enset suckers — Kidane et al. (2021, PMC8300954)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8300954/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/enset.md
  claims:
  - id: highland-site-and-manure
    kind: recommendation
    statement: "Site cultivated enset at 1,200–3,100 m a.s.l. (optimum 2,000–2,750 m, 1,100–2,000+ mm annual rainfall) on deep, well-drained fertile volcanic loams heavily amended with animal manure and household organic compost, protecting nursery beds from standing water."
    evidence:
    - source_id: borrell-2019
      relation: supports
      locator: Altitude 1,200–3,100 m, rainfall, and organic homestead soil enrichment
    - source_id: yemataw-2018
      relation: supports
      locator: Nursery soil drainage and manure placement
  - id: corm-splitting-macropropagation
    kind: recommendation
    statement: "To propagate clones without spontaneous suckering, select vigorous 2–6 year pre-flowering mother corms, sever the pseudostem cleanly (at corm junction 'tero' or leaving 10–30 cm 'tubo'), gouge out the central apical meristem completely, halve or quarter the corm, and plant 20–30 cm deep packed with manure—multiplying yields from 2.5–22 (whole corms) up to 60–140+ shoots per corm emerging earlier around 71–79 days."
    quantity:
      property: corm_burial_depth
      unit: cm
      min: 20
      max: 30
      basis: recommended mother-corm planting pit depth with surrounding manure
    evidence:
    - source_id: yemataw-2018
      relation: supports
      locator: Mother corm age (2–6 yr), tero/tubo cut, apical meristem gouging, and burial depth 20–30 cm
    - source_id: haile-2021
      relation: supports
      locator: Halving/quartering 71–79 d emergence vs 120 d uncut and 60–140+ sucker yield advantage
  - id: progressive-nursery-transplanting
    kind: recommendation
    statement: "Lift emerged suckers at ~1 year and step clones through 1 to 4 progressively wider nursery stages over 2–4 years before planting permanent production mats at ~2.5 × 2.5 m field spacing (retaining space around homesteads and intercrops)."
    quantity:
      property: final_field_spacing
      unit: m
      value: 2.5
      basis: typical permanent smallholder field spacing (2.5 × 2.5 m) after multi-stage nursery cycles
    evidence:
    - source_id: yemataw-2018
      relation: supports
      locator: Multi-stage nursery progression (up to 4 stages) and 2.5 × 2.5 m final spacing
    - source_id: borrell-2019
      relation: supports
      locator: Multi-year perennial spacing and homestead layout
  - id: xanthomonas-tool-sterilization
    kind: recommendation
    statement: "Enforce strict tool sterilization against Xanthomonas campestris pv. musacearum (which survives up to 20 days on stainless steel machetes): flame blades over open fire or soak in sodium hypochlorite between every individual plant and farm, plant tolerant clones (Mezya/Mazia, Hiniba, Bedadet), rogue and bury infected mats immediately, and exclude grazing ruminants."
    evidence:
    - source_id: nakato-2018
      relation: supports
      locator: 20-day steel tool survival, flaming/hypochlorite disinfection, roguing, and mammalian exclusion
    - source_id: borrell-2019
      relation: supports
      locator: Bacterial wilt tolerant landraces Mezya/Hiniba/Bedadet
  - id: nematode-corm-inspection
    kind: recommendation
    statement: "Before transplanting any farmer-saved or purchased sucker, strip soil, pare back blackened or purplish-red necrotic corm cortex caused by Pratylenchus goodeyi lesion nematodes (detected in 100% of 340 surveyed suckers) down to clean creamy-white tissue, discard heavily riddled corms, and prioritize macropropagated clean nursery material."
    evidence:
    - source_id: kidane-2021
      relation: supports
      locator: 100% sucker infestation in 340 surveyed farmer/market samples and corm paring/clean seed recommendations
    - source_id: yemataw-2018
      relation: supports
      locator: Healthy mother-corm selection prior to macropropagation
---

# Macropropagate, Transplant, and Protect Enset

Mother-corm macropropagation, multi-stage nursery spacing, bacterial wilt blade sterilization, and nematode sucker hygiene for [enset](../crops/enset.md).

## Highland site and manured garden layout

<a id="highland-site-and-manure"></a>
Establish production gardens across Ethiopian-type montane zones at **`1,200–3,100 m` a.s.l.** (`2,000–2,750 m` optimal, `1,100–2,000+ mm` annual rainfall) on deep, well-drained volcanic or alluvial loams enriched consistently with livestock manure and household waste, avoiding waterlogged swales that rot buried mother corms.[^borrell-2019][^yemataw-2018]

## Mother-corm macropropagation (`tero` / `tubo` splitting)

<a id="corm-splitting-macropropagation"></a>
Because domesticated enset refuses to sucker spontaneously while apical dominance persists, clone chosen cultivars through targeted meristem destruction:
1. **Select clean stock:** Dig out a healthy, disease-free `2–6 year` pre-flowering mother plant.[^yemataw-2018]
2. **Cut and core apex:** Sever the pseudostem right at the corm crown (`tero`) or leave a `10–30 cm` basal collar (`tubo`), then **gouge out the central apical meristem completely** with a clean knife so lateral buds activate.[^yemataw-2018]
3. **Split and bury:** Halve or quarter the cored corm (letting cut surfaces dry/cure briefly if soils are very damp) and set **`20–30 cm` deep** bordered cleanly with well-rotted cow manure and soil.[^yemataw-2018][^haile-2021] In controlled comparisons, halved/quartered corms break shoots sooner (`71–79 days` vs `~120 days` uncut whole corms) and yield **`60–140` (up to `200+`) suckers/corm** compared with `2.5–22` from whole uncut corms.[^haile-2021]

## Multi-stage nursery transplanting and field spacing

<a id="progressive-nursery-transplanting"></a>
Separate crowded shoots roughly `1 year` after propagation (`~40–60` shoots/bed cluster) and step plants upward through **`1` to `4` progressively wider nursery beds over `2–4 years`** (`~0.5 m` early rows widening step-by-step), finally setting sturdy crowns at **`~2.5 × 2.5 m`** permanent production spacing where wide spreading rosettes mature for `4–8 years`.[^yemataw-2018][^borrell-2019]

## Bacterial wilt sterilization and nematode inspection

<a id="xanthomonas-tool-sterilization"></a>
***Xanthomonas campestris* pv. *musacearum* (Enset Bacterial Wilt)** is spread rapidly on machetes and by browsing animals, remaining infectious on stainless-steel tools for **up to `20 days`**:[^nakato-2018]
- **Diagnose early:** Watch for dull greyish-brown collapse of the central folded heart leaf, uniform foliar yellowing/wilting, and **pale-yellow creamy bacterial ooze beading from sliced leaf-sheath pockets**.[^nakato-2018]
- **Enforce strict hygiene:** **Flame every cutting knife over fire** or immerse in sodium hypochlorite solution between individual plants and plots, rogue and deeply bury infected clumps immediately, exclude free-ranging livestock, and propagate tolerant clones (`'Mezya'`/`'Mazia'`, `'Hiniba'`, `'Bedadet'`) in endemic zones.[^nakato-2018][^borrell-2019]

<a id="nematode-corm-inspection"></a>
Because surveys across `340` traditional farmer and market suckers found **`100%` infestation with *Pratylenchus goodeyi* root-lesion nematodes**, never blindly plant gifted suckers: wash roots, pare off every blackened or reddish-purple necrotic root cortex lesion back to clean white corm parenchyma (discarding badly tunneled corms), and shift nurseries onto nematode-free fallow beds.[^kidane-2021][^yemataw-2018]

[^borrell-2019]: [Borrell et al. (2019) — Enset in Ethiopia, Annals of Botany (PMC6526316)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6526316/)
[^yemataw-2018]: [Yemataw et al. (2018) — Traditional enset macropropagation and nursery practices, Fruits](https://revues.cirad.fr/index.php/fruits/article/download/37081/37082/42173)
[^haile-2021]: [Haile, Tesfaye, & Olango (2021) — Mother corm splitting and apical meristem removal in enset (PMC8606348)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8606348/)
[^nakato-2018]: [Nakato, Mahuku, & Coutinho (2018) — Xanthomonas wilt epidemiology and control (PMC6638165)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6638165/)
[^kidane-2021]: [Kidane et al. (2021) — Pratylenchus goodeyi prevalence in Ethiopian enset suckers (PMC8300954)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8300954/)
