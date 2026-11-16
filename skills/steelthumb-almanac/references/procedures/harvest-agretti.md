---
type: Procedure
title: Diagnose agretti stand failure, clip tender pine-needle shoots, and apply thermal/mineral safety
description: Separate dead aged seed from slow cold-soil germination and woody transplant stems, clip young stems cleanly above growth points before lignification, and respect sodin RIP cooking and soil-element bounds.
status: draft
sources:
- id: frontiers-2022
  title: 'Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full
- id: rhs-agretti
  title: RHS Plant Finder — Salsola soda (barilla plant / agretti)
  resource: https://www.rhs.org.uk/plants/161061/salsola-soda/details
- id: pmc9921767
  title: 'Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/
- id: pmc13415321
  title: 'Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/
- id: pmc9412391
  title: 'Landi et al. (2022) — Isolation, Characterization and Biological Action of Type-1 Ribosome-Inactivating Proteins from Salsola soda L.'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9412391/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: When an agretti flat stays bare, distinguish stale seed older than 3 to 12 months (which fails completely) from dry cool field emergence taking up to 3 to 4 weeks; when young stems turn tough and stringy prematurely, diagnose transplant shock/spacing aging or delayed picking past young tender stages rather than boron or mild drought stress.
    applicability:
      conditions: Seedling tray troubleshooting and stem-quality evaluation in field beds.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Materials & Discussion (seed viability <3 mo; woody transplant stem vs direct seed; no B/ETo stress)
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.3 (~1 month field emergence in Apulia)
  - id: pre-woody-clipping
    kind: recommendation
    statement: Shear crisp succulent young stems at 1 cm above the soil surface for single-cut tender direct-seeded stands (40 to 69 days after sowing/planting in California trials; May to June in Mediterranean spring sowings), or cut higher above branching growth points where seeking continued seasonal sprouts before flowering and hard perianth fruit develop.
    quantity:
      property: harvest_days_from_start
      min: 40
      max: 69
      unit: days
    applicability:
      conditions: Fresh tender stem harvest across single-cut row beds vs cut-and-come-above-nodes garden rows.
    evidence:
    - source_id: frontiers-2022
      relation: supports
      locator: Materials Harvest (40–69 d; 1 cm cut above soil; tenderness trigger)
    - source_id: rhs-agretti
      relation: supports
      locator: Harvest guidance (cut above growth points)
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.3 (May–June harvest from March sowing)
    - source_id: pmc13415321
      relation: supports
      locator: Section 2.2 (late spring to early autumn harvest)
  - id: cooking-and-mineral-safety
    kind: recommendation
    statement: Briefly steam, boil, or sauté harvested shoots with lemon and olive oil rather than eating mature plants or any seeds—seeds carry concentrated type-1 ribosome-inactivating sodins (2.9 mg/100 g seed for sodin 5, melting temperature 76.03 °C, versus only 17.5 ug/100 g in edible leaves)—and avoid culinary production on contaminated or high-selenium drainage sites unless monitored, noting agretti accumulates 5 to 9.8% DW sodium and up to ~88 ug Se per 100 g fresh serving under seleniferous saline irrigation.
    applicability:
      conditions: Kitchen thermal preparation, raw seedling limits, sodium control, and soil contaminant vetting.
    evidence:
    - source_id: pmc9412391
      relation: supports
      locator: Abstract & Sections 2.2, 2.4 (sodin levels & 76.03 °C Tm thermal threshold)
    - source_id: frontiers-2022
      relation: supports
      locator: Discussion (88.2 ug Se/serving; 5–9.8% DW Na)
    - source_id: pmc9921767
      relation: supports
      locator: Section 3.3.2 (steamed/boiled/sautéed prep vs young seedling raw salad)
  relations:
  - predicate: applies_to
    target: /crops/agretti.md
---

# Diagnose agretti stand failure, clip tender pine-needle shoots, and apply thermal/mineral safety

Diagnose poor [agretti](../crops/agretti.md) germination or fibrous stem quality early, shear upper pine-needle shoots strictly before woody branching sets in, and manage cooking temperature and mineral boundaries cleanly.

## Troubleshooting bare flats and woody stems

<a id="investigate"></a>
When an agretti flat stays bare, distinguish stale seed older than 3 to 12 months (which fails completely) from dry cool field emergence taking up to 3 to 4 weeks;[^frontiers-2022][^pmc9921767] when young stems turn tough and stringy prematurely, diagnose transplant shock/spacing aging or delayed picking past young tender stages rather than boron toxicity or moderate water deficit stress.[^frontiers-2022]

## Clipping young tender stems

<a id="pre-woody-clipping"></a>
Shear crisp succulent young stems at `1 cm` above the soil surface for single-cut tender direct-seeded stands (40 to 69 days after sowing/planting in California trials;[^frontiers-2022] May to June in Mediterranean spring sowings),[^pmc9921767] or cut higher above branching growth points where seeking continued seasonal sprouts from late spring into early autumn before flowering and hard perianth fruit develop.[^rhs-agretti][^pmc13415321]

## Kitchen preparation and RIP/mineral safety

<a id="cooking-and-mineral-safety"></a>
Briefly steam, boil, or sauté harvested shoots with lemon and olive oil rather than eating mature plants or any seeds[^pmc9921767]—seeds carry concentrated type-1 ribosome-inactivating sodins (`2.9 mg/100 g` seed for sodin 5, thermal unfolding `Tm = 76.03 °C`, versus only `17.5 ug/100 g` in edible leaves)—and avoid culinary production on contaminated or high-selenium drainage sites unless monitored, noting agretti accumulates 5 to 9.8% DW sodium and up to ~88 ug Se per 100 g fresh serving under seleniferous saline irrigation.[^pmc9412391][^frontiers-2022]

[^frontiers-2022]: [Bañuelos et al. (2022) — Salsola soda as selenium biofortification crop under high saline and boron growing conditions](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.996502/full).
[^rhs-agretti]: [RHS Plant Finder — Salsola soda (barilla plant / agretti)](https://www.rhs.org.uk/plants/161061/salsola-soda/details).
[^pmc9921767]: [Accogli et al. (2023) — Edible Halophytes and Halo-Tolerant Species in Apulia Region](https://pmc.ncbi.nlm.nih.gov/articles/PMC9921767/).
[^pmc13415321]: [Vitasović-Kosić et al. (2026) — On the Use of Neglected Edible Plants Soda inermis Fourr. and Bunias erucago L. on the Adriatic Coast](https://pmc.ncbi.nlm.nih.gov/articles/PMC13415321/).
[^pmc9412391]: [Landi et al. (2022) — Isolation, Characterization and Biological Action of Type-1 Ribosome-Inactivating Proteins from Salsola soda L.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9412391/).
