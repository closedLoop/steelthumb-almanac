---
type: Procedure
title: Establish and maintain bilimbi
description: Seed soaking and storage, regional propagation disagreements (seed/air-layering vs. grafting), full-sun ultra-tropical siting, and shade/cold diagnostics for Averrhoa bilimbi.
status: draft
tags:
- procedure
- establishment
- bilimbi
- oxalidaceae
sources:
- id: morton-bilimbi
  title: 'Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/bilimbi.html
- id: nparks-bilimbi
  title: 'Singapore NParks Flora & Fauna Web — Averrhoa bilimbi L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2735
- id: icraf-bilimbi
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF
- id: ctahr-fn49
  title: 'Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bilimbi.md
  claims:
  - id: seed-and-clonal-disagreement
    kind: recommendation
    statement: 'For general propagation, soak fresh or cooled intermediate seeds (viable 6 months at 5 °C when dried to 70% harvest weight) for 24 hours and sow for 14–21 day germination; use air-layering (traditional in Indonesia) or shield-budding/grafting for rare sweet selections while noting conflicting extension records on grafting ease.'
    applicability:
      conditions: 'Morton reports low grafting/budding success outside Wester''s shield-budding on ripe brown budwood (3.8–5 cm), whereas UH-CTAHR F_N-49 marks grafting (XX) as the commonest propagation path in Hawaii alongside seed (X) and air-layering (X).'
    evidence:
    - source_id: icraf-bilimbi
      relation: supports
      locator: Germplasm Management, p. 4
    - source_id: morton-bilimbi
      relation: supports
      locator: Varieties and Propagation
    - source_id: ctahr-fn49
      relation: qualifies
      locator: Table 1 (Bilimbi), p. 4
    quantity:
      property: seed_germination_days
      unit: d
      min: 14
      max: 21
  - id: tropical-climate-and-soil
    kind: recommendation
    statement: 'Plant bilimbi only in frost-free, wind-sheltered full sun (0–1,200 m elevation), preferring rich, moist, slightly acidic, well-drained loam (though fruiting well on sand and limestone) under evenly distributed rainfall with a 2–3 month dry season.'
    applicability:
      conditions: 'Significantly more cold-sensitive than starfruit, particularly in youth; fails to reach productive vigor in deep shade or flooded zones.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Climate and Soil
    - source_id: icraf-bilimbi
      relation: supports
      locator: Ecology and Biophysical Limits, p. 2
    - source_id: nparks-bilimbi
      relation: supports
      locator: Plant Care and Propagation
  - id: canopy-and-nutrition
    kind: recommendation
    statement: 'Because dedicated fertilizer and spacing trials for Averrhoa bilimbi are sparse, apply balanced carambola-type nutrition and drainage management while maintaining open sunlit airflow around the short trunk and thick scaffold limbs where cauliflorous flowers emerge.'
    applicability:
      conditions: 'Unpruned trees grow 5–10 m tall with upright limbs dividing from a short trunk; avoid injuring cauliflorous flowering bark.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Description and Propagation
    - source_id: nparks-bilimbi
      relation: supports
      locator: Description and Ethnobotany and Maintenance
  - id: diagnostics-shade-cold-rots
    kind: descriptive
    statement: 'Investigate slow stunted growth for insufficient sunlight or cool winter stress (bilimbi is more chill-tender than starfruit) rather than specific pests—none are major constraints—while shielding pollinators (bees, butterflies) feeding on trunk-borne panicles.'
    applicability:
      conditions: 'Contrast with starfruit: bilimbi lacks major reported disease profiles in reviewed monographs, making environment (shade/cold/wet-dry cycle) the primary diagnostic variable.'
    evidence:
    - source_id: morton-bilimbi
      relation: supports
      locator: Climate and Pests and Diseases
    - source_id: icraf-bilimbi
      relation: supports
      locator: Services and Ecology, pp. 2–3
---

# Establish and maintain bilimbi

Applies to [bilimbi](../crops/bilimbi.md) (*Averrhoa bilimbi*).

## 1. Propagation: soaked seed, air-layering, and grafting contrast

<a id="seed-and-clonal-disagreement"></a>
- **From seed (widest baseline route):** Collect ripe berries and remove the 6–7 smooth flattened brown seeds (~6 mm wide).[^morton-bilimbi] Bilimbi seeds display intermediate storage behavior: partially dried to ~70% of fresh harvest weight at 5 °C, they remain viable ~6 months.[^icraf-bilimbi] **Soak seeds in water for 24 hours** before sowing in free-draining seedbed mix; seedlings emerge in **14–21 days**.[^icraf-bilimbi]
- **Regional vegetative propagation contrast:** Traditional Indonesian nurseries maintain selections by **air-layering** (marcottage).[^morton-bilimbi] Note an unresolved source discrepancy on grafting: Morton records most budding and grafting trials as unrewarding (except P.J. Wester's shield-budding with 3.8–5 cm ripe, brown, non-petioled budwood), whereas UH-CTAHR `F_N-49` Table 1 records **grafting (`XX`)** as the commonest Hawaiian propagation technique alongside seed (`X`) and air-layering (`X`).[^morton-bilimbi][^ctahr-fn49] Local nursery budwood trials should guide clonal multiplication of rare sweet-fruited types.[^morton-bilimbi]

## 2. Full sun, cold shelter, and soil moisture

<a id="tropical-climate-and-soil"></a>
- **Light & frost margin:** Give bilimbi **full sun**—young plants and mature trees alike grow noticeably stunted in partial or deep shade.[^morton-bilimbi][^icraf-bilimbi] Protect rigorously from frost and desiccating winds (`Averrhoa bilimbi` is appreciably more cold-tender than [starfruit](../crops/starfruit.md), especially as a sapling).[^morton-bilimbi]
- **Rain & soil:** Bilimbi thrives from 0 to 1,200 m where rain is well-distributed across the year yet breaks for a **2–3 month dry season** (not suited to perpetually drenched equatorial rainforest lowlands).[^morton-bilimbi][^icraf-bilimbi] Plant into rich, moist, slightly acidic, well-drained loam where possible, though trees fruit dependably on coastal sand or limestone.[^icraf-bilimbi][^morton-bilimbi]

## 3. Canopy management and environmental diagnostics

<a id="canopy-and-nutrition"></a>
Trees form a short trunk dividing into upright branches (5–10 m tall) with pinnate 30–60 cm leaves clustered near branch ends.[^morton-bilimbi] Until crop-specific fertilizer curves are studied, Morton advises applying balanced cultural nutrition suited to carambola, mulching cleanly off the trunk flare so trunk-borne flowers and fruit clusters remain accessible and dry cleanly.[^morton-bilimbi]

<a id="diagnostics-shade-cold-rots"></a>
- **Stunted, sparse trunk flowering:** Check canopy shading from taller overstory trees (move or prune neighbors for direct sun) or absence of a mild 2–3 month dry break.[^morton-bilimbi]
- **Leaf collapse after cool fronts:** Suspect chilling damage rather than pest attack—unlike many tropical fruits, standard references note no major specific insect or fungal plagues on bilimbi.[^morton-bilimbi] Welcome bees and butterflies visiting fragrant cauliflorous panicles during the long February–December flowering cycle.[^icraf-bilimbi][^nparks-bilimbi]

[^morton-bilimbi]: [Julia F. Morton — Bilimbi (Averrhoa bilimbi), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/bilimbi.html).
[^nparks-bilimbi]: [Singapore NParks Flora & Fauna Web — Averrhoa bilimbi L.](https://www.nparks.gov.sg/florafaunaweb/flora/2/7/2735).
[^icraf-bilimbi]: [C. Orwa et al. — Agroforestree Database 4.0: Averrhoa bilimbi L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Averrhoa_bilimbi.PDF).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).
