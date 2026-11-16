---
type: Procedure
title: Establish, Pollinate, and Protect Durian
description: Siting on well-drained frost-free slopes, grafting onto seedling rootstocks without root pruning, managing shallow organic mulches against Phytophthora palmivora, nocturnal cross-pollination, fruitlet thinning, and limb/fruit tying for Durio zibethinus.
status: draft
sources:
- id: ctahr-fn53
  title: "Durian for Hawai'i (F_N-53) — Love, Gasik, & Paull (2019), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf
- id: aciar-phytophthora
  title: "Phytophthora Diseases of Durian and Durian-Decline Syndrome (ACIAR Monograph 114) — O'Gara et al. (2004)"
  resource: https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf
- id: phetkhajone-2021
  title: "Sensitivity to Metalaxyl and Baseline Resistance in Phytophthora palmivora from Thai Durian Orchards — Phetkhajone et al. (2021)"
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8067542/
- id: ng-2020
  title: Floral biology and pollination strategy of durian (Durio zibethinus) in Sarawak — Ng, Mohd-Azlan, & Wong (2020)
  resource: https://smujo.id/biodiv/article/download/6848/4407/31968
- id: bumrungsri-2009
  title: Pollination ecology of durian in southern Thailand — Bumrungsri et al. (2009)
  resource: https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E
- id: baqi-2022
  title: A review of durian plant-bat pollinator interactions — Baqi et al. (2022)
  resource: https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf
- id: itfnet-preharv
  title: Pre-harvest Management of Durian (Thinning and Fruit Tying) — International Tropical Fruits Network (ITFNet)
  resource: http://www.itfnet.org/gfruit/Templates%20English/durian.harv.pre.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/durian.md
  claims:
  - id: well-drained-hillside-ph
    kind: recommendation
    statement: 'Plant durian on wind-protected, frost-free gentle-to-steep well-drained slopes at pH 5.0–7.5 (ideal 6.0–6.5), strictly avoiding standing water, compacted clay basins, and exposed high-wind ridges.'
    quantity:
      property: soil_ph_target
      unit: pH
      min: 5.0
      max: 7.5
      basis: Hawai'i extension and Malaysian field soil pH tolerance range
    evidence:
    - source_id: ctahr-fn53
      relation: supports
      locator: Soils, Site selection, and Windbreaks (pp. 4–5)
    - source_id: aciar-phytophthora
      relation: supports
      locator: Site drainage and Phytophthora suppression
  - id: grafting-and-root-preservation
    kind: recommendation
    statement: 'Sow recalcitrant seeds fresh within days (reaching ~90% germination in ~10 days if kept moist) for 6–12 month rootstocks (~75 cm tall), graft using cleft, approach, or hypocotyl grafting onto Phytophthora-tolerant stocks where endemic, and never prune roots during repotting or outplanting.'
    evidence:
    - source_id: ctahr-fn53
      relation: supports
      locator: Seed viability, Grafting methods, and Transplanting warning (pp. 5–7, 10)
    - source_id: aciar-phytophthora
      relation: supports
      locator: Root injury avoidance and tolerant selections (MDUR 78, MDUR 88, Sunan)
  - id: spacing-shade-and-training
    kind: recommendation
    statement: 'Protect young field transplants with 30–50% temporary shade for 12–18 months, space trees 4.5–6 m in pruned intensive blocks (7.6–10.7 m in unpruned Malaysia blocks; 3.7 m on Open Tatura Trellis), and train a single central leader pyramid capped around 7.5–12 m.'
    quantity:
      property: field_tree_spacing
      unit: m
      min: 4.5
      max: 10.7
      basis: intensive pruned orchard vs standard Malaysian orchard spacing range
    evidence:
    - source_id: ctahr-fn53
      relation: supports
      locator: Shading, Spacing, Trellis, and Pruning (pp. 9–11)
  - id: surface-root-mulch-clearance
    kind: recommendation
    statement: 'Because 72–87% of durian feeder roots occupy the top 45 cm of soil, blanket the root zone out to the drip line with organic straw/leaf mulch and composted poultry manure while keeping trunk collars clean and bare and skirting low branches to stop soil-splash Phytophthora zoospores.'
    evidence:
    - source_id: aciar-phytophthora
      relation: supports
      locator: Suppressive organic mulches, poultry manure, and collar hygiene
    - source_id: ctahr-fn53
      relation: supports
      locator: Root distribution (top 18 in), Mulching, and Disease sanitation (pp. 10, 14)
  - id: phytophthora-diagnostics-phosphonate
    kind: recommendation
    statement: 'Scout collars and branch crotches regularly for dark water-soaked bark lesions oozing reddish-brown resin and yellow canopy dieback; treat early stem cankers by scraping dead bark and applying potassium phosphonate trunk injection or foliar/soil drench rather than relying solely on metalaxyl where resistant Phytophthora palmivora strains occur.'
    evidence:
    - source_id: aciar-phytophthora
      relation: supports
      locator: Patch canker diagnostics and phosphonate trunk injection protocol
    - source_id: phetkhajone-2021
      relation: supports
      locator: Metalaxyl resistance documented across Thai durian orchard isolates
    - source_id: ctahr-fn53
      relation: supports
      locator: Phytophthora management (p. 14)
  - id: pollination-thinning-and-tying
    kind: recommendation
    statement: 'Conserve nectarivorous bats (Eonycteris spelaea) and nocturnal pollinators or hand cross-pollinate emasculated receptive flowers between ~18:00 and 22:00; thin fruitlets at 5–8 weeks post-anthesis to 1 symmetrical fruit per panicle (~70–80 fruits on a mature tree) and prop heavy limbs or tie peduncles upward with cord to prevent limb breakage and drop bruising.'
    evidence:
    - source_id: itfnet-preharv
      relation: supports
      locator: Fruit thinning (5–8 weeks) and fruit/branch tying
    - source_id: ctahr-fn53
      relation: supports
      locator: Hand pollination, thinning, propping, and tying (pp. 12–13, 15)
    - source_id: bumrungsri-2009
      relation: supports
      locator: Hand cross-pollination fruit set (12.2% vs 5.1% open) and bat visitation
    - source_id: ng-2020
      relation: supports
      locator: Nocturnal floral biology and protogyny
    - source_id: baqi-2022
      relation: supports
      locator: Bat pollinator conservation guidelines
---

# Establish, Pollinate, and Protect Durian

Field establishment, *Phytophthora palmivora* collar/root defense, nocturnal cross-pollination, and preharvest load management for [durian](../crops/durian.md).

## Site selection and soils

<a id="well-drained-hillside-ph"></a>
Choose a frost-free, ultra-tropical site below `914 m` protected from prevailing winds by windbreaks, avoiding depressions where heavy rains pool.[^ctahr-fn53] Well-drained hillsides and deep aerated sandy clay loams at **`pH 5.0–7.5`** (`6.0–6.5` ideal in Hawai'i) starve *Phytophthora* zoospores of standing-water dispersal pathways while supporting vigorous root respiration.[^ctahr-fn53][^aciar-phytophthora]

## Propagation and root protection

<a id="grafting-and-root-preservation"></a>
Durian seeds lose viability rapidly if dried, so rinse fresh pulp clean and sow immediately in shaded, damp media (`~90%` germination within `~10 days`, noting that emerging hypocotyls elevate the seed coat `20–25 cm`).[^ctahr-fn53] Use `6–12 month` seedling rootstocks (`~75 cm` tall)—selecting tolerant parentage or clones (`'MDUR 78'`, `'MDUR 88'`, `'Sunan'`, `'Perwira'`) over ultra-susceptible `'D24'`, `'Chanee'`, or `'Monthong'` where *P. palmivora* pressure is severe—for cleft, approach, or Hawai'i hypocotyl grafting.[^ctahr-fn53][^aciar-phytophthora] **Never root-prune durian seedlings or field trees** at transplanting: severed roots provide direct entry wounds for *P. palmivora*.[^ctahr-fn53][^aciar-phytophthora]

## Spacing, shade, and canopy training

<a id="spacing-shade-and-training"></a>
Provide `30–50%` overhead shade during the first `12–18 months` after outplanting to prevent sunscald on young foliage.[^ctahr-fn53] Spacing scales to pruning intensity:
- **Intensive pruned orchards (Thailand / Vietnam):** `4.5–6 m` (`15–20 ft`) apart, topped around `7.5–12 m` in an open "Christmas-tree" pyramidal leader with horizontal fruiting scaffolds (`>=1.2 m` above ground) and `1–2` water-sprout prunings yearly.[^ctahr-fn53]
- **Traditional wide spacing (Malaysia):** `7.6–10.7 m` (`25–35 ft`) on fertile soils.[^ctahr-fn53]
- **High-density Open Tatura Trellis:** `3.7 m` (`12 ft`) row spacings used in precision Hawai'i/Australian layouts for wind resistance and spray reach.[^ctahr-fn53]

## Root-zone mulching and Phytophthora IPM

<a id="surface-root-mulch-clearance"></a>
Roughly `72–87%` of durian feeder roots occupy the uppermost `45 cm` (`18 in`) of soil.[^ctahr-fn53] Keep this zone cool and biologically suppressive by spreading `10–15 cm` coarse organic mulch (hay, leaf litter) and moderate composted poultry manure across the drip line—which boosts antagonistic rhizosphere microbes—while keeping **mulch and raw soil completely clear of the trunk collar** and pruning off trailing skirt branches that guide rain splash upward.[^aciar-phytophthora][^ctahr-fn53]

<a id="phytophthora-diagnostics-phosphonate"></a>
Walk rows monthly during wet weather to spot *Phytophthora palmivora*:
1. **Patch / collar canker:** Look for dark, wet-looking bark patches near the crown or main crotches weeping reddish-brown resin, accompanied by general chlorosis, wilted leaves, and sudden tip dieback; pare back bark gently to reveal diagnostic dark-red/cinnamon necrotic wood streaks.[^aciar-phytophthora][^ctahr-fn53]
2. **Treatment & resistance stewardship:** Correct surface drainage immediately, expose wet collars to sun/air, gently scrape surface canker margin if superficial, and treat via **potassium phosphonate** trunk injection or soil/foliar application—rotating away from repeated metalaxyl monotherapy where Thai and Asian orchard testing shows resistant *P. palmivora* strains.[^aciar-phytophthora][^phetkhajone-2021][^ctahr-fn53]

## Pollination, thinning, and fruit tying

<a id="pollination-thinning-and-tying"></a>
Maximize symmetrical multi-locule set and protect limb geometry through bloom and fill:
- **Pollination:** Protect roosts of cave nectar bats (*Eonycteris spelaea*) and giant/native bees (`Apis dorsata`, stingless bees) and avoid dusk broad-spectrum spraying; where natural pollinators are scarce or single-cultivar blocks need outcrossing, brush pollen between cultivars onto emasculated sticky stigmas around `18:00–22:00` (raising 2-month set from `~5.1%` open to `~12.2%` hand-cross in Thai trials; pollen holds viability `~24 h` refrigerated).[^bumrungsri-2009][^ng-2020][^baqi-2022][^ctahr-fn53]
- **Thinning (`5–8 weeks` post-bloom):** Remove deformed, crowded, and undersized fruitlets, retaining **1 well-shaped fruit per panicle** (typically `~70–80` fruits per mature vigorous tree) spaced along thick inner limbs.[^itfnet-preharv][^ctahr-fn53]
- **Propping and tying (`~2 months` onward):** Prop overloaded horizontal branches from underneath with bamboo/steel struts and tie heavy fruits or fruiting peduncles individually upward to sturdy upper branches with nylon cord so limbs do not split and maturing abscised fruit dangle cleanly without rolling down slopes or bruising on impact.[^itfnet-preharv][^ctahr-fn53]

[^ctahr-fn53]: [Love, Gasik, & Paull (2019) — Durian for Hawai'i, UH-CTAHR F_N-53](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf)
[^aciar-phytophthora]: [O'Gara et al. (2004) — Phytophthora Diseases of Durian and Durian-Decline Syndrome, ACIAR Monograph 114](https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf)
[^phetkhajone-2021]: [Phetkhajone et al. (2021) — Metalaxyl sensitivity in Phytophthora palmivora from Thai durian orchards (PMC8067542)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8067542/)
[^ng-2020]: [Ng, Mohd-Azlan, & Wong (2020) — Floral biology and pollination strategy of durian in Sarawak, Biodiversitas 21(12)](https://smujo.id/biodiv/article/download/6848/4407/31968)
[^bumrungsri-2009]: [Bumrungsri et al. (2009) — Pollination ecology of durian in southern Thailand, J. Trop. Ecol.](https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E)
[^baqi-2022]: [Baqi et al. (2022) — A review of durian plant-bat pollinator interactions](https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf)
[^itfnet-preharv]: [ITFNet — Pre-harvest Management of Durian (Thinning and Fruit Tying)](http://www.itfnet.org/gfruit/Templates%20English/durian.harv.pre.htm)
