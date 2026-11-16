---
type: Source
title: 'Research Dossier — Garlic Mustard (Alliaria petiolata)'
description: Land-grant invasive biology, statutory bans, phytochemistry (sinigrin/HCN), eco-evolutionary decline caveats, and European native-range references for Alliaria petiolata.
status: draft
sources:
  - id: grin_alliaria
    title: 'USDA ARS GRIN-Global — Alliaria petiolata'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2210'
  - id: ncsu_alliaria
    title: 'NC State Extension Plant Toolbox — Alliaria petiolata'
    resource: 'https://plants.ces.ncsu.edu/plants/alliaria-petiolata/'
  - id: psu_garlic_mustard
    title: 'Penn State Extension — Garlic Mustard'
    resource: 'https://extension.psu.edu/garlic-mustard'
  - id: umn_garlic_mustard
    title: 'University of Minnesota Extension — Garlic Mustard'
    resource: 'https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/garlic-mustard'
  - id: uiuc_garlic_mustard
    title: 'University of Illinois Extension — Garlic Mustard Land Manager Info Sheet'
    resource: 'https://extension.illinois.edu/sites/default/files/garlic_mustard_managers_infosheet.pdf'
  - id: vt_garlic_mustard
    title: 'Virginia Tech FREC — Exotic Invasive of the Quarter: Garlic Mustard (Gagnon 2012)'
    resource: 'https://forestupdate.frec.vt.edu/content/dam/forestupdate_frec_vt_edu/newsletter/archives/2012/garlicmustard.pdf'
  - id: cornell_garlic_mustard
    title: 'Cornell CCE Erie County — Garlic Mustard'
    resource: 'https://erie.cce.cornell.edu/invasive-species/garlic-mustard'
  - id: usda_ars_sinigrin
    title: 'USDA ARS — Edaphic Controls on Phytochemistry of Alliaria petiolata (Abts et al. 2006)'
    resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=202543'
  - id: nyisri_decline
    title: 'NYISRI — Garlic Mustard Populations Likely to Decline'
    resource: 'https://www.nyisri.org/2016/06/garlic-mustard-populations-decline-time/'
  - id: natgeo_garlic_mustard
    title: 'National Geographic — Invasive Garlic Mustard & Cyanide'
    resource: 'https://www.nationalgeographic.com/environment/article/garlic-mustard-toxic-invader-power-waning-edible-cyanide'
  - id: rhs_alliaria
    title: 'RHS — Alliaria petiolata Plant Details'
    resource: 'https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-garlic-mustard-pulling-debate
      kind: descriptive
      statement: 'Extension guides consistently advise pulling small or edge infestations at >=90% removal over 5–10 years, whereas long-term ecological research by Blossey (Cornell) and Davis (UIUC/USDA-ARS) reports that 20–30-year established patches often self-thin via negative soil feedbacks where intensive trampling-pulling could backfire if incomplete.'
      evidence:
        - source_id: psu_garlic_mustard
          relation: supports
        - source_id: uiuc_garlic_mustard
          relation: supports
        - source_id: umn_garlic_mustard
          relation: supports
        - source_id: nyisri_decline
          relation: qualifies
        - source_id: natgeo_garlic_mustard
          relation: qualifies
    - id: source-garlic-mustard-propagation-template-flag
      kind: descriptive
      statement: 'While NC State generic Plant Toolbox attributes populate "Recommended Propagation Strategy: Division / Seed", the narrative on that same NC State sheet explicitly classifies Alliaria petiolata as invasive and urges planting native substitutes, and Penn State specifies it propagates exclusively by seed without root-fragment regrowth.'
      evidence:
        - source_id: ncsu_alliaria
          relation: supports
        - source_id: psu_garlic_mustard
          relation: contradicts
---

This research dossier compiles primary extension, taxonomic, ecological, and food-chemistry sources grounding [Garlic mustard](../crops/garlic-mustard.md), [Manage and Contain Garlic Mustard](../procedures/manage-and-contain-garlic-mustard.md), and [Harvest and Prepare Garlic Mustard](../procedures/harvest-garlic-mustard.md).

## Evidence Assessment and Scoped Conflicts

<a id="source-garlic-mustard-pulling-debate"></a>
Extension guidance from Penn State, UMN, Illinois, Cornell, NC State, and Virginia Tech aligns tightly on invasive prevention (`no outdoor planting`), spring identification (`kinked S-shaped taproot`, `heart/triangular toothed leaves`, `garlic smell`), pre-silique extraction, and multi-year (`5–10 yr`) seedbank depletion[^psu_garlic_mustard][^umn_garlic_mustard][^uiuc_garlic_mustard][^vt_garlic_mustard][^cornell_garlic_mustard][^ncsu_alliaria]. At the ecological-management scale, NYISRI and National Geographic report important nuanced research from University of Illinois / USDA-ARS (`Adam Davis`) and Cornell (`Bernd Blossey`) showing `20–30 year` stands reduce *sinigrin* production via evolutionary fitness costs and soil-microbe negative feedbacks—meaning patchy half-pulling across huge mature infestations risks soil disturbance without eradication—while preserving universal consensus to **prevent new colonization and clear incipient edges aggressively**[^nyisri_decline][^natgeo_garlic_mustard].

<a id="source-garlic-mustard-propagation-template-flag"></a>
NC State's database template automatically displays `Division / Seed` metadata while its actual text classifies the plant as an invasive hazard and tells gardeners not to plant it; Penn State explicitly corrects the biology by clarifying garlic mustard reproduces **only by seed** (`~360` average to `7,900–10,000` max per stem) and will not regrow from left root tips[^ncsu_alliaria][^psu_garlic_mustard][^vt_garlic_mustard][^umn_garlic_mustard]. Meanwhile RHS UK details provide accurate native-range biological contrast (`69` Eurasian insects / `7` fungi balancing *A. petiolata* as an orange-tip butterfly foodplant in Britain) without normalizing outdoor cultivation in invaded North American habitats[^rhs_alliaria][^vt_garlic_mustard].

## Remaining Knowledge Gaps

- **Exact residual HCN parts-per-million after standard culinary steps:** Direct peer-reviewed quantification of post-blanch vs pesto-rest HCN concentration (PubMed `17146719` returned HTTP 203 during automated fetch) -> culinary prep relies on Cipollini's qualitative chopping/cooking advice in National Geographic -> inspect *Journal of Chemical Ecology* cyanogenic-glycoside / alliarinoside assays directly for numeric thermal degradation thresholds.
- **State-by-state statutory disposal and quarantine matrix:** UIUC cites 8 prohibited/noxious states while VT lists 9 and UMN details landfill bans -> interstate foraging/disposal legality differs by state/county -> consult current USDA PLANTS state noxious-weed statute tables.

---
[^grin_alliaria]: [USDA ARS GRIN-Global — *Alliaria petiolata*](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2210)
[^ncsu_alliaria]: [NC State Extension Plant Toolbox — *Alliaria petiolata*](https://plants.ces.ncsu.edu/plants/alliaria-petiolata/)
[^psu_garlic_mustard]: [Penn State Extension — Garlic Mustard](https://extension.psu.edu/garlic-mustard)
[^umn_garlic_mustard]: [University of Minnesota Extension — Garlic Mustard](https://extension.umn.edu/natural-resources/forestry-and-wildlife/invasive-species/garlic-mustard)
[^uiuc_garlic_mustard]: [University of Illinois Extension — Garlic Mustard Land Manager Info Sheet PDF](https://extension.illinois.edu/sites/default/files/garlic_mustard_managers_infosheet.pdf)
[^vt_garlic_mustard]: [Virginia Tech FREC — Exotic Invasive of the Quarter: Garlic Mustard PDF](https://forestupdate.frec.vt.edu/content/dam/forestupdate_frec_vt_edu/newsletter/archives/2012/garlicmustard.pdf)
[^cornell_garlic_mustard]: [Cornell CCE Erie County — Garlic Mustard](https://erie.cce.cornell.edu/invasive-species/garlic-mustard)
[^usda_ars_sinigrin]: [USDA ARS — Edaphic Controls on Phytochemistry of *Alliaria petiolata*](https://www.ars.usda.gov/research/publications/publication/?seqNo115=202543)
[^nyisri_decline]: [NYISRI — Garlic Mustard Populations Likely to Decline](https://www.nyisri.org/2016/06/garlic-mustard-populations-decline-time/)
[^natgeo_garlic_mustard]: [National Geographic — Invasive Garlic Mustard & Cyanide](https://www.nationalgeographic.com/environment/article/garlic-mustard-toxic-invader-power-waning-edible-cyanide)
[^rhs_alliaria]: [RHS — *Alliaria petiolata* Plant Details](https://www.rhs.org.uk/plants/41250/alliaria-petiolata/details)
