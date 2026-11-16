---
type: Procedure
title: "Establish Olive Trees"
status: draft
sources:
  - id: pmc_olive_chill
    title: "Engelen et al. 2023 (PMC10143890): Studying Parameters Affecting Accumulation of Chilling Units Required for Olive Winter Flower Induction"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10143890/
  - id: ucanr_el_dorado_olive
    title: "UCCE El Dorado County: Olives - Growing and Preserving"
    resource: https://ucanr.edu/sites/default/files/2017-10/272285.pdf
  - id: uc_ipm_phytophthora
    title: "UC IPM Agriculture: Phytophthora Root and Crown Rot on Olive"
    resource: https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/
  - id: uc_ipm_verticillium
    title: "UC IPM Agriculture: Olive Verticillium Wilt"
    resource: https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/
  - id: az_verticillium
    title: "University of Arizona Cooperative Extension AZ1034: Verticillium Wilt"
    resource: https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf
  - id: ucanr_189831
    title: "UC ANR: Olive Phenology, Alternate Bearing, Cold Injury, and Olive Knot (189831)"
    resource: https://ucanr.edu/sites/default/files/2014-06/189831.pdf
  - id: uc_ipm_olive_home
    title: "UC IPM Home and Landscape: Olive"
    resource: https://ipm.ucanr.edu/home-and-landscape/olive/
  - id: rhs_olive
    title: "Royal Horticultural Society: Olives - Grow Your Own"
    resource: https://www.rhs.org.uk/fruit/olives/grow-your-own
  - id: uc_ipm_olive_knot
    title: "UC IPM Agriculture: Olive Knot"
    resource: https://ipm.ucanr.edu/agriculture/olive/olive-knot/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: establishment
  relations:
    - predicate: applies_to
      target: /crops/olive.md
  claims:
    - id: establish-olive-climate-cultivar
      kind: recommendation
      statement: Match cultivar chill demand to local winter regimes (e.g., 339 CUs for Arbequina vs. 612-671 CUs for Frantoio and Leccino in De Melo-Abreu modeling), site in sites staying above 15 F (-9 C) or use sheltered containers (30-35 cm initially) in marginal cool climates, and include wind-pollinating companions because many olive cultivars are self-incompatible.
      quantity:
        property: winter mortality lower limit
        value: 15
        unit: F
      evidence:
        - source_id: pmc_olive_chill
          relation: supports
          locator: Cultivar chill units (Arbequina 339, Frantoio 612, Leccino 671) and self-incompatibility
        - source_id: ucanr_189831
          relation: supports
          locator: Mortality below 15 F and cold injury below 25 F
        - source_id: rhs_olive
          relation: qualifies
          locator: Marginal UK south-wall and 30-35 cm free-draining container establishment
    - id: establish-olive-verticillium-screening
      kind: recommendation
      statement: Reject old cotton, tomato, pepper, eggplant, or cucurbit ground unless tested free of Verticillium dahliae or planted exclusively with Verticillium-resistant rootstocks and cultivars, because microsclerotia persist for years and there is no post-infection cure.
      evidence:
        - source_id: az_verticillium
          relation: supports
          locator: Persistent microsclerotia on old cotton/vegetable ground and no post-infection cure
        - source_id: uc_ipm_verticillium
          relation: supports
          locator: Preplant Verticillium prevention and resistant selection
    - id: establish-olive-berm-drainage
      kind: recommendation
      statement: Dig planting holes 1.5 to 2 times the container width on fast-draining soil (or raise planting berms where surface drainage slows), keep drip emitters away from the trunk crown, and exclude olives from lawns or low heavy-clay pockets.
      evidence:
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: Hole 1.5-2x container width and well-drained pH 6.5 site
        - source_id: uc_ipm_phytophthora
          relation: supports
          locator: Planting on berms, off-trunk emitters, avoid low clay spots
        - source_id: uc_ipm_olive_home
          relation: supports
          locator: Exclusion from lawn irrigation regimes
    - id: establish-olive-spacing
      kind: recommendation
      statement: Space standard fruiting olive trees 30 by 30 ft in traditional open-ground orchards and yards unless maintaining compact hedges or sterile dwarf ornamental selections (such as 12 ft dwarf forms or Swan Hill).
      quantity:
        property: traditional orchard spacing
        value: 30
        unit: ft
      evidence:
        - source_id: ucanr_el_dorado_olive
          relation: supports
          locator: Traditional 30x30 ft spacing and fruitless cultivar list
        - source_id: uc_ipm_olive_home
          relation: supports
          locator: 25-30 ft standard height, 12 ft dwarf, Swan Hill low-fruit/pollen option
    - id: establish-olive-dry-prune-sanitation
      kind: recommendation
      statement: Prune established olive canopies lightly during dry late-spring/summer weather (July-August where olive knot exists) to preserve 1-year-old fruiting shoots, clear interior shade and basal suckers, and never shear during winter rains without wound protection.
      evidence:
        - source_id: uc_ipm_olive_knot
          relation: supports
          locator: Dry July-August pruning and tool sanitation for olive knot
        - source_id: ucanr_189831
          relation: supports
          locator: Summer pruning best over winter cuts against Pseudomonas savastanoi
        - source_id: rhs_olive
          relation: supports
          locator: Spring/early-summer structural shaping
---

# Establish Olive Trees

Applies to [Olive](../crops/olive.md).

## Climate, chill match, and pollination

<a id="establish-olive-climate-cultivar"></a>Choose fruiting varieties whose winter chill demand fits local winters—modeled De Melo-Abreu thresholds span lower-chill `Arbequina` (339 CUs) up through `Frantoio` (612 CUs) and `Leccino` (671 CUs), while controlled studies confirm weeks of cool weather above 5°C and below 15.5°C trigger floral *FT* genes [^pmc_olive_chill]. Plant where winter lows stay safely above the 25°F freeze-injury zone and never regularly drop below 15°F, or grow young trees in 30–35 cm containers of free-draining loam compost sheltered against a warm south wall in cool regions [^ucanr_189831] [^rhs_olive]. Because most olive cultivars show partial to strong self-incompatibility and rely on wind pollination, co-plant compatible cultivars unless choosing sterile landscape selections (`Swan Hill`, `Wilsonii`, `Majestic Beauty`) specifically to avoid stained pavement or heavy allergenic pollen [^pmc_olive_chill] [^uc_ipm_olive_home] [^ucanr_el_dorado_olive].

## Soil screening, berm drainage, and spacing

<a id="establish-olive-verticillium-screening"></a>Verify cropping history before planting: avoid soils with recent cotton, pepper, eggplant, tomato, or cucurbit history infested by persistent *Verticillium dahliae* microsclerotia—or insist on resistant rootstocks/varieties—because infected field trees cannot be cured [^az_verticillium] [^uc_ipm_verticillium].

<a id="establish-olive-berm-drainage"></a>Because no olive rootstock is resistant to *Phytophthora* root and crown rot, plant at root-ball grade (never deeper) in holes dug 1.5 to 2 times the container width, elevate trees on broad drainage berms in heavier soils, route drip emitters away from the trunk crown, and exclude olives from damp turfgrass irrigation [^ucanr_el_dorado_olive] [^uc_ipm_phytophthora] [^uc_ipm_olive_home].

<a id="establish-olive-spacing"></a>Allow roughly 30 by 30 ft between standard full-sized fruiting olive trees (mature height 25–30 ft) for full sun penetration and air drainage, reserving tighter spacings only for dwarf 12 ft selections or intensively pruned hedges [^ucanr_el_dorado_olive] [^uc_ipm_olive_home].

## Training, sucker removal, and dry-season pruning

<a id="establish-olive-dry-prune-sanitation"></a>Because olive inflorescences form on lateral meristems of 1-year-old shoots, avoid heavy annual heading that strips next season's fruiting wood [^pmc_olive_chill]. Clear rootstock and basal trunk suckers early, open crowded interior limbs after spring/summer set, and restrict gall removal or major cuts on `Manzanillo` and `Koroneiki` to dry July–August weather with sanitized shears so rain-splashed *Pseudomonas savastanoi* does not seed olive knot galls [^uc_ipm_olive_knot] [^ucanr_189831] [^rhs_olive].

[^pmc_olive_chill]: Engelen et al. 2023 (PMC10143890): *Studying Parameters Affecting Accumulation of Chilling Units Required for Olive Winter Flower Induction* (https://pmc.ncbi.nlm.nih.gov/articles/PMC10143890/)
[^ucanr_el_dorado_olive]: UCCE El Dorado County: *Olives - Growing and Preserving* (https://ucanr.edu/sites/default/files/2017-10/272285.pdf)
[^uc_ipm_phytophthora]: UC IPM Agriculture: *Phytophthora Root and Crown Rot on Olive* (https://ipm.ucanr.edu/agriculture/olive/phytophthora-root-and-crown-rot/)
[^uc_ipm_verticillium]: UC IPM Agriculture: *Olive Verticillium Wilt* (https://ipm.ucanr.edu/agriculture/olive/verticillium-wilt/)
[^az_verticillium]: University of Arizona Cooperative Extension AZ1034: *Verticillium Wilt* (https://extension.arizona.edu/sites/extension.arizona.edu/files/pubs/az1034.pdf)
[^ucanr_189831]: UC ANR: *Olive Phenology, Alternate Bearing, Cold Injury, and Olive Knot* (https://ucanr.edu/sites/default/files/2014-06/189831.pdf)
[^uc_ipm_olive_home]: UC IPM Home and Landscape: *Olive* (https://ipm.ucanr.edu/home-and-landscape/olive/)
[^rhs_olive]: Royal Horticultural Society: *Olives - Grow Your Own* (https://www.rhs.org.uk/fruit/olives/grow-your-own)
[^uc_ipm_olive_knot]: UC IPM Agriculture: *Olive Knot* (https://ipm.ucanr.edu/agriculture/olive/olive-knot/)
