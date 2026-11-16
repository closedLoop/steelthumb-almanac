---
type: Source
title: Durian Research Summary
description: Synthesized taxonomic, tropical extension, Phytophthora palmivora pathology, nocturnal pollination ecology, harvest-route, and alcohol-interaction literature supporting Durio zibethinus cultivation guidance.
status: draft
sources:
- id: grin-durian
  title: Taxon Durio zibethinus L. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14755
- id: nparks-durian
  title: Durio zibethinus L. — Singapore National Parks Board Flora&FaunaWeb
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2865
- id: ctahr-fn53
  title: "Durian for Hawai'i (F_N-53) — Love, Gasik, & Paull (2019), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf
- id: ctahr-fn27
  title: "Durian: Postharvest Quality-Maintenance Guidelines (F_N-27) — Paull & Ketsa (2014), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-27.pdf
- id: aciar-phytophthora
  title: "Phytophthora Diseases of Durian and Durian-Decline Syndrome (ACIAR Monograph 114) — O'Gara et al. (2004)"
  resource: https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf
- id: phetkhajone-2021
  title: Sensitivity to Metalaxyl in Phytophthora palmivora from Thai Durian Orchards — Phetkhajone et al. (2021)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8067542/
- id: ng-2020
  title: Floral biology and pollination strategy of durian in Sarawak — Ng, Mohd-Azlan, & Wong (2020)
  resource: https://smujo.id/biodiv/article/download/6848/4407/31968
- id: bumrungsri-2009
  title: Pollination ecology of durian in southern Thailand — Bumrungsri et al. (2009)
  resource: https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E
- id: baqi-2022
  title: A review of durian plant-bat pollinator interactions — Baqi et al. (2022)
  resource: https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf
- id: itfnet-preharv
  title: Pre-harvest Management of Durian (Thinning and Fruit Tying) — ITFNet
  resource: http://www.itfnet.org/gfruit/Templates%20English/durian.harv.pre.htm
- id: itfnet-harvest
  title: Durian Harvesting Practices — ITFNet
  resource: http://www.itfnet.org/gfruit/Templates%20English/durian.harvest.htm
- id: maninang-2009
  title: Alcohol-metabolizing enzyme inhibition by durian fruit extract and diethyl disulfide — Maninang, Lizada, & Gemma (2009)
  resource: https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf
- id: lu-2018
  title: Aroma-active volatile sulfur compounds and odorants in durian pulp — Lu et al. (2018, PMC6100591)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-phytophthora-management
    kind: descriptive
    statement: 'Controlled Australian and Southeast Asian orchard pathology confirms Phytophthora palmivora drives root rot, patch canker, and durian-decline syndrome; durable control pairs hillside drainage, non-wounded grafted/tolerant stock, organic mulch kept off trunk collars, and potassium phosphonate treatment rather than metalaxyl reliance.'
    evidence:
    - source_id: aciar-phytophthora
      relation: supports
      locator: Integrated Phytophthora control and MDUR resistant cultivars
    - source_id: phetkhajone-2021
      relation: supports
      locator: Metalaxyl resistance findings in Thai isolates
    - source_id: ctahr-fn53
      relation: supports
      locator: Root pruning warning and mulch/drainage practice (p. 14)
  - id: synthesis-pollination-and-self-compatibility
    kind: descriptive
    statement: 'Ecological studies across Malaysia and southern Thailand document nocturnal protogyny, predominant self-incompatibility, and reliance on nectarivorous bats (especially Eonycteris spelaea) and nocturnal insects, while Sarawak studies note partial self-compatibility in Monthong and Kradum Thong without eliminating outcross yield advantages.'
    evidence:
    - source_id: bumrungsri-2009
      relation: supports
      locator: Southern Thailand exclusion experiments and hand-cross 12.2% vs open 5.1%
    - source_id: ng-2020
      relation: supports
      locator: Sarawak anthesis 14:30, anther dehiscence 16:30, partial self-compatibility notes
    - source_id: baqi-2022
      relation: supports
      locator: Regional chiropterophilous review
  - id: synthesis-regional-harvest-tradeoffs
    kind: descriptive
    statement: 'Malaysia/Indonesia natural-abscission harvesting prioritizes full on-tree sensory maturity at the cost of a 2–3 day shelf window and hillside bruising risk, whereas Thai pre-drop peduncle-cut harvesting (3–4 cm above abscission zone at >=32% dry matter) buys 7–8 day logistics resilience.'
    evidence:
    - source_id: itfnet-harvest
      relation: supports
      locator: Regional natural-drop vs tree-cut comparisons
    - source_id: ctahr-fn27
      relation: supports
      locator: Shelf-life comparison, >=32% dry matter, and 15 °C chilling threshold
---

# Durian Research Summary

Inspected 2026-11-14. Evidence backbone for [durian](../crops/durian.md), [establishment & Phytophthora IPM](../procedures/establish-durian.md), and [harvest & storage](../procedures/harvest-durian.md).

## Taxonomy and tropical extension baseline

- **USDA-ARS GRIN-Global (`#14755`)** and **NParks Flora&FaunaWeb:** confirm *Durio zibethinus* L. placement in Malvaceae (subfam. Bombacoideae; formerly Bombacaceae), `2n = 56`, Borneo/Sumatra origin, and mature unpruned forest stature up to `40 m`.[^grin-durian][^nparks-durian]
- **UH-CTAHR `F_N-53` (Love, Gasik, & Paull 2019):** 22-page comprehensive Hawai'i production guide specifying `<914 m` elevation limit, `29 °C` daytime / `70–85% RH`, `2,540–3,810 mm` rainfall with dry floral-induction stress, `pH 5.0–7.5`, recalcitrant seed handling (`~10 d`, `90%`), grafting (`cleft`/`approach`/`hypocotyl`) vs topple-prone air-layering, non-root-pruning warnings, `4.5–6 m` vs `7.6–10.7 m` vs `3.7 m` Open Tatura trellis spacings, `72–87%` shallow top-`45 cm` rooting, hand pollination, fruit thinning/tying, and harvesting indices.[^ctahr-fn53]

## Phytophthora palmivora pathology and resistance stewardship

<a id="synthesis-phytophthora-management"></a>
- **ACIAR Monograph 114 (O'Gara et al. 2004):** details *Phytophthora palmivora* biology, feeder-root collapse, reddish-gum patch canker, foliar blight, and pre/postharvest fruit rot, demonstrating integrated suppression via slope drainage, composted poultry manure & straw mulches kept clear of trunk collars, tolerant rootstocks (`'MDUR 78'`, `'MDUR 88'`, `'Perwira'`, `'Sunan'`) vs susceptible `'D24'`/`'Chanee'`/`'Monthong'`, and potassium phosphonate trunk injection/drench.[^aciar-phytophthora]
- **Phetkhajone et al. (2021):** documents metalaxyl-resistant *P. palmivora* isolates across Thai durian orchards, underscoring why chemical control cannot rely on phenylamide monotherapy.[^phetkhajone-2021]

## Pollination ecology and preharvest load support

<a id="synthesis-pollination-and-self-compatibility"></a>
- **Bumrungsri et al. (2009)** and **Baqi et al. (2022):** document nocturnal anthesis (`16:00–16:30` Thailand), `~19:30–20:00` anther dehiscence, dominant bat pollination (*Eonycteris spelaea* accounting for `89%` bat visits plus *Pteropus* spp.), and exclusion trials showing hand cross-pollination lifting 2-month fruit set (`12.2%`) over open pollination (`5.1%`).[^bumrungsri-2009][^baqi-2022]
- **Ng, Mohd-Azlan, & Wong (2020):** records Sarawak timing differences (`14:30` flower opening, `16:30` dehiscence, dawn stamen shedding) and preserves nuance on partial self-compatibility reported in `'Monthong'` and `'Kradum Thong'` alongside self-incompatible cultivars.[^ng-2020]
- **ITFNet Pre-harvest Management:** provides operational `5–8 week` fruitlet thinning (`1` fruit/panicle, `~70–80`/tree) and branch/peduncle tying practices.[^itfnet-preharv]

## Harvest routes, postharvest physiology, and food safety

<a id="synthesis-regional-harvest-tradeoffs"></a>
- **UH-CTAHR `F_N-27` (Paull & Ketsa 2014)** and **ITFNet Harvest:** contrast Malaysia/Indonesia daily abscission collection (`2–3 d` peak window) with Thai pre-drop peduncle cutting (`3–4 cm` above abscission zone at `~85%` maturity, `>=32%` dry matter, `7–8 d` shelf life), establish the `15 °C` (`59 °F`) chilling injury floor, and flag US restrictions against postharvest ethephon dips.[^ctahr-fn27][^itfnet-harvest]
- **Maninang, Lizada, & Gemma (2009)** and **Lu et al. (2018):** identify volatile sulfur constituents (diethyl disulfide, ethanethiol, 1-propanethiol) and demonstrate up to `~70%` in vitro yeast ALDH inhibition, grounding co-consumption warnings with alcohol.[^maninang-2009][^lu-2018]

## Remaining coverage gaps

Controlled cultivar-by-soil NPK fertigation schedules across non-monsoon climates, quantified dry-stress days required per cultivar for uniform floral induction, and verified postharvest phosphonate residue withdrawal timelines remain open research targets.

[^grin-durian]: [USDA-ARS GRIN-Global — Durio zibethinus L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14755)
[^nparks-durian]: [NParks Flora&FaunaWeb — Durio zibethinus L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/8/2865)
[^ctahr-fn53]: [Love, Gasik, & Paull (2019) — Durian for Hawai'i, UH-CTAHR F_N-53](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf)
[^ctahr-fn27]: [Paull & Ketsa (2014) — Durian Postharvest Guidelines, UH-CTAHR F_N-27](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-27.pdf)
[^aciar-phytophthora]: [O'Gara et al. (2004) — Phytophthora Diseases of Durian, ACIAR Monograph 114](https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf)
[^phetkhajone-2021]: [Phetkhajone et al. (2021) — Metalaxyl resistance in P. palmivora from Thai durian orchards (PMC8067542)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8067542/)
[^ng-2020]: [Ng, Mohd-Azlan, & Wong (2020) — Floral biology and pollination strategy of durian in Sarawak, Biodiversitas 21(12)](https://smujo.id/biodiv/article/download/6848/4407/31968)
[^bumrungsri-2009]: [Bumrungsri et al. (2009) — Pollination ecology of durian in southern Thailand, J. Trop. Ecol.](https://www.cambridge.org/core/journals/journal-of-tropical-ecology/article/abs/pollination-ecology-of-durian-durio-zibethinus-bombacaceae-in-southern-thailand/49DC9193B3C660B03B500046998EA98E)
[^baqi-2022]: [Baqi et al. (2022) — A review of durian plant-bat pollinator interactions](https://researchmgt.monash.edu/ws/portalfiles/portal/414461429/371699345_oa.pdf)
[^itfnet-preharv]: [ITFNet — Pre-harvest Management of Durian](http://www.itfnet.org/gfruit/Templates%20English/durian.harv.pre.htm)
[^itfnet-harvest]: [ITFNet — Durian Harvesting Practices](http://www.itfnet.org/gfruit/Templates%20English/durian.harvest.htm)
[^maninang-2009]: [Maninang, Lizada, & Gemma (2009) — ALDH inhibition by durian extract and diethyl disulfide, Food Chem.](https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf)
[^lu-2018]: [Lu et al. (2018) — Volatile sulfur compounds and odorants in durian pulp (PMC6100591)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/)
