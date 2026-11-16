---
type: Procedure
title: 'Pollinate, Prune, and Troubleshoot Sugar Apple'
description: Managing Annona squamosa protogynous dichogamy with sunrise-11 AM hand-pollination, spring sap-rise pruning only, and seed-borer, scale, and drought-split diagnostics.
status: draft
sources:
  - id: ifas-hs38
    title: 'UF/IFAS Extension EDIS HS38: Sugar Apple Growing in the Florida Home Landscape (2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116065/114248
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-hs1372
    title: 'UF/IFAS Extension EDIS HS1372: Hand Pruning and Training of Tropical and Subtropical Fruit Trees (2020)'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: morton-sugar
    title: 'Purdue NewCROP: Sugar Apple (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/sugar_apple.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sugar-apple.md
  claims:
    - id: pollinate-sugar-apple-dichogamy
      kind: recommendation
      statement: Hand-pollinate sugar apple between sunrise and 11:00 AM during high humidity (>=70% RH) using overnight-dehisced pollen (optionally diluted in talc) brushed onto glistening slightly-parted Day 1 female flowers to raise fruit set from near 0-3% toward 50% and eliminate gnarled fruits.
      applicability:
        conditions: Low ambient humidity, scarce nitidulid beetles (Carpophilus spp.), or hand-pollinated cultivars such as 'LeahReese'.
      quantity:
        property: pollination-optimal-relative-humidity
        unit: '%'
        min: 70
        max: 100
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 6 and Table 4 (0-3% natural vs ~50% hand set, sunrise-11 AM brush/talc method, >=70% RH)
        - source_id: ifas-eny834
          relation: supports
          locator: p. 1-2 Carpophilus mutilatus / Haptoncus luteolus pollinators; bait trials raise set from 5% to 10-38%
        - source_id: ifas-garden-annona
          relation: supports
          locator: LeahReese cultivar requires hand pollination
    - id: prune-sugar-apple-spring-sap
      kind: recommendation
      statement: Prune sugar apple only in early spring when sap begins to rise and buds break (February-March in south Florida), cutting back one-third to one-half of prior shoot length to keep trees at 2.4 to 3.7 m (8 to 12 ft); never prune dormant trees in autumn or winter, which causes fatal bark drying and dieback.
      applicability:
        conditions: Annual fruiting-tree renovation and height control.
      quantity:
        property: maintenance-tree-height
        unit: m
        min: 2.4
        max: 3.7
      evidence:
        - source_id: morton-sugar
          relation: supports
          locator: Pruning section explicitly warning to prune ONLY in spring when sap flows, never during dormancy
        - source_id: ifas-hs38
          relation: supports
          locator: p. 6 & Table 2 March bud-break pruning (remove 1/3-1/2 long shoots, keep 8-12 ft height)
        - source_id: ifas-hs1372
          relation: supports
          locator: Table 1 recommends 8-12 ft height and branch-collar thinning protocol
    - id: diagnose-sugar-apple-pests
      kind: descriptive
      statement: Inspect 1.5 to 5.5 cm young sugar apples for sap-oozing oviposition pinpricks surrounded by transient pale halos followed by 2 mm tunnels and purplish-black fungal mummies caused by the Annona seed borer (Bephratelloides cubensis), distinguish ant-tended stem-end mealybugs (aggravated inside bagged fruit), stem-crotch plumose scale, and rapid drought-followed-by-rain rind splitting.
      applicability:
        conditions: Fruit enlargement from 3 weeks post-bloom through autumn harvest.
      evidence:
        - source_id: ifas-eny834
          relation: supports
          locator: p. 2-3 B. cubensis 1.5-5.5 cm vulnerable stage (3-7 weeks post-bloom), pinprick halos, 2 mm exit holes, bagging mealybug tradeoff
        - source_id: ifas-hs38
          relation: supports
          locator: p. 6-7 seed borer August-September peak, dry fruit rot mummies, plumose scale, Philephedra scale, ambrosia beetle
        - source_id: morton-sugar
          relation: supports
          locator: Drought hardening of young rind causes splitting if followed by heavy rain
---

# Pollinate, Prune, and Troubleshoot Sugar Apple

Return to crop overview: [Sugar Apple crop profile](../crops/sugar-apple.md).

## 1. Pollination Mechanics & Morning Brush Protocol

<a id="pollinate-sugar-apple-dichogamy"></a>
Sugar apple produces small (~2.5 cm), three-petaled green-yellow blossoms in leaf axils along 1- to 2-year-old wood and emerging spring flushes[^ifas-hs38]. Its flowers follow **protogynous dichogamy**: stigmas become moist and receptive first on Day 1 before stamens release pollen on Day 2 (as noted in our crop profile, UF/IFAS *HS38* accidentally labels the mechanism "protandry" in paragraph text while its own Table 4 specifies Day 1 Female -> Day 2 Male pollen shed)[^ifas-hs38].

1. **Why set fails:** Natural fruit set runs only **0–3%** in yards lacking nitidulid sap beetles (*Carpophilus mutilatus*, *C. fumatus*, *Haptoncus luteolus*) or whenever hot dry winds (<70% RH) desiccate exposed stigmatic mucilage within hours[^ifas-hs38][^ifas-eny834]. Pheromone bait stations raised orchard set from 5% to 10–38% in Florida trials[^ifas-eny834].
2. **Collect male-stage flowers:** Gather wide-open, easily shedding male-stage flowers in late afternoon or early evening onto dry paper inside a breathable container so anthers release clean yellow pollen overnight[^ifas-hs38].
3. **Brush female flowers between sunrise and 11:00 AM:** Blend released pollen lightly with unscented talcum powder if scarce, then insert a slim camel-hair watercolor brush gently between the three barely parted fleshy petals of receptive Day-1 flowers to coat all carpels evenly[^ifas-hs38]. Hand pollination lifts fruit set up to ~50% and stops asymmetrical fruit on shy setters like `'LeahReese'`[^ifas-hs38][^ifas-garden-annona].

## 2. Spring-Only Pruning & Canopy Height Control

<a id="prune-sugar-apple-spring-sap"></a>
- **Obey the sap-rise timing rule:** Wait strictly until winter dormancy breaks and buds begin swelling in early spring (February–March in south Florida)[^ifas-hs38]. **Never prune during cool dry dormancy or autumn**—Morton warns that cutting dormant *Annona squamosa* wood allows bark to dry back fatally and kills major limbs[^morton-sugar].
- **Keep trees at 2.4–3.7 m (8–12 ft):** After letting year-1 trees grow freely to anchor roots, train wide crotch scaffolds in spring year 2 and annually remove dead wood plus **one-third to one-half of overly long previous-year shoots** at bud break[^ifas-hs38][^ifas-hs1372]. Because sugar apple bears on year-old and current flushes, clean selective heading boosts lower-canopy light without creating weak stub regrowth[^ifas-hs38][^ifas-hs1372].

## 3. Triage of Key Pests & Physiological Cracking

<a id="diagnose-sugar-apple-pests"></a>
- **Pinpricks -> 2 mm exit holes -> black mummified fruit:** *Annona* seed borer wasp (*Bephratelloides cubensis*), the top pest of Florida sugar apple, overwinters in mummified custard-apple fruit (`A. reticulata`) and surges May–September[^ifas-hs38][^ifas-eny834]. Wasps target small fruitlets **1.5–5.5 cm wide (3–7 weeks post-bloom)** before seed coats harden[^ifas-eny834]. Slip small paper lunch bags around newly set fruit early, monitoring inside because exclusion of parasitoids/ladybugs can let mealybugs multiply[^ifas-eny834]. Strip and destroy every black mummified fruit to break dry fruit-rot cycling[^ifas-hs38][^ifas-eny834].
- **Stem-crotch crusts & underside leaf scales:** Dark circular plumose scales (*Morganella longispina*) cluster tightly in shoot crotches, while *Philephedra* scales crowd undersides of leaves and fruit petioles[^ifas-hs38][^ifas-eny834]. Exclude ants on trunks to let natural enemies suppress stem-end mealybugs and sooty mold[^ifas-eny834].
- **Stunted wood with sawdust toothpicks:** Ambrosia beetles (*Xyleborus* spp.) attacking drought- or flood-stressed trunks[^ifas-hs38].
- **Pre-maturity rind splitting after drought:** Severe dry spells harden the leathery peel before cell expansion finishes, causing fruit to split wide open when sudden heavy rain arrives[^morton-sugar]. Maintain even dry-season soil moisture from bloom through harvest without waterlogging[^ifas-hs38].

## Footnotes

[^ifas-hs38]: Crane, J. H., Balerdi, C. F., & Maguire, I. (2005), *Sugar Apple Growing in the Florida Home Landscape (HS38)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116065/114248).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-hs1372]: Wasielewski, J., Crane, J. H., & Balerdi, C. (2020), *Hand Pruning and Training of Tropical and Subtropical Fruit Trees (HS1372)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/121890/124437).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^morton-sugar]: Morton, J. F. (1987), *Sugar Apple — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/sugar_apple.html).
