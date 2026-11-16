---
type: Procedure
title: Establish and maintain Surinam cherry
description: Site biosecurity check, propagation, spacing, irrigation, pruning, and pest diagnostics for Eugenia uniflora.
status: draft
tags:
- procedure
- establishment
- surinam-cherry
- myrtaceae
sources:
- id: morton-surinam
  title: 'Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/surinam_cherry.html
- id: nparks-uniflora
  title: 'Singapore NParks Flora & Fauna Web — Eugenia uniflora L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996
- id: uf-assessment-uniflora
  title: 'UF/IFAS Assessment of Non-Native Plants in Florida''s Natural Areas — Eugenia uniflora'
  resource: https://assessment.ifas.ufl.edu/assessments/eugenia-uniflora/
- id: uf-fp202
  title: 'Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Eugenia uniflora: Surinam Cherry, UF/IFAS Extension FPS-202 (rev. October 2023)'
  resource: https://ask.ifas.ufl.edu/publication/FP202/pdf
- id: icraf-uniflora
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF
- id: ctahr-fn49
  title: 'Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/surinam-cherry.md
  claims:
  - id: site-and-biosecurity
    kind: recommendation
    statement: 'Verify that Eugenia uniflora is permitted locally before planting outdoors; do not plant in South Florida (UF/IFAS Invasive), and manage seedlings/dropped fruit rigorously in Caution zones.'
    applicability:
      conditions: 'Warm humid regions where frugivorous birds spread seeds into native forests.'
    evidence:
    - source_id: uf-assessment-uniflora
      relation: supports
      locator: Conclusions by Zone
    - source_id: uf-fp202
      relation: supports
      locator: Page 1 invasive notice
  - id: propagation-method
    kind: recommendation
    statement: 'Sow recalcitrant seeds fresh (or stored <=6 months partially dried at 5 °C) for 21–28 day germination, or propagate selected sweeter dark-purple clones by air-layering, cuttings, or side-/cleft-grafting while pinching rootstock suckers below the union.'
    applicability:
      conditions: 'Seedlings bear in 2–6 (up to 10) years and vary in resinous bitterness; clones retain parent flavor.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Propagation and Culture
    - source_id: icraf-uniflora
      relation: supports
      locator: Germplasm Management, p. 4
    - source_id: ctahr-fn49
      relation: supports
      locator: Table 1, p. 5 and Recalcitrant seed notes, p. 1
    quantity:
      property: seed_germination_days
      unit: d
      min: 21
      max: 28
  - id: soil-and-salt
    kind: recommendation
    statement: 'Plant in full sun (light shade tolerated) on freely draining soil across acidic, neutral, clay, or soft-limestone textures, avoiding coastal salt spray and saline groundwater.'
    applicability:
      conditions: 'Tolerates temporary waterlogging better than many warm-climate fruits, but fails under salinity.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Climate and Soil
    - source_id: uf-fp202
      relation: supports
      locator: Culture tolerances, p. 3
  - id: spacing-and-planting
    kind: recommendation
    statement: 'Space fruiting trees 3–4 m apart (or space hedge screens 0.6–2 m in-row with 5 m between orchard alleys).'
    applicability:
      conditions: 'Adjusted by whether the planting is managed as unpruned specimen trees or a clipped hedge.'
    evidence:
    - source_id: icraf-uniflora
      relation: supports
      locator: Tree Management, p. 4
    - source_id: uf-fp202
      relation: supports
      locator: Use and Management (2–5 ft hedge), p. 3
    quantity:
      property: orchard_tree_spacing
      unit: m
      min: 3.0
      max: 4.0
  - id: irrigation-and-pruning
    kind: recommendation
    statement: 'Supply regular irrigation during bloom and fruit swell, feed quarterly with a complete balanced fertilizer, leave fruiting bushes unpruned for maximum yield or taper sheared hedges narrower at the top than the base while wearing eye/respiratory protection against volatile oils.'
    applicability:
      conditions: 'Fruit yield drops under hard hedge shearing compared with light thinning, though hedged shrubs still bear.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Culture and Toxicity
    - source_id: uf-fp202
      relation: supports
      locator: Introduction (hedge taper), p. 1
    - source_id: nparks-uniflora
      relation: supports
      locator: Cultivation
  - id: pests-and-rot
    kind: descriptive
    statement: 'Monitor leaning hedges or dieback for white cane grubs chewing roots, Rhizoctonia twig dieback, Armillariella mushroom root rot, Cercospora/Phyllosticta leaf spots, and foliar scale or caterpillars.'
    applicability:
      conditions: 'Warm-climate field and canal-bank hedge observations in Florida and humid subtropics.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Pests and Diseases
    - source_id: uf-fp202
      relation: supports
      locator: Pests and Diseases, p. 3
---

# Establish and maintain Surinam cherry

Applies to [Surinam cherry](../crops/surinam-cherry.md) (*Eugenia uniflora*).

## 1. Site check and biosecurity

<a id="site-and-biosecurity"></a>
Confirm regional weed regulations before ordering or transplanting outdoors: in South Florida, UF/IFAS lists *E. uniflora* as Invasive and Not Recommended (recommending removal of landscape shrubs), while Central and North Florida require escaping-seedling control under Caution status.[^uf-assessment-uniflora][^uf-fp202]

<a id="soil-and-salt"></a>
Where legal and appropriate, choose full sun (partial shade reduces yield) in well-drained sand, loam, clay, or soft limestone.[^morton-surinam][^uf-fp202] Although *E. uniflora* tolerates brief temporary waterlogging, avoid salt-affected coastal exposure and saline irrigation.[^morton-surinam][^uf-fp202]

## 2. Propagation and material selection

<a id="propagation-method"></a>
- **For sweeter dark-fruited ("black") or uniform table clones:** Propagate named mother plants asexually by air-layering (marcottage), leafy cuttings, or side-/cleft-grafting onto seedling rootstocks.[^morton-surinam][^ctahr-fn49] Inspect grafted trunks often and rub out rootstock suckers below the graft union.[^morton-surinam]
- **From seed (variable resinous quality, 2–6+ years to fruit):** Extract seeds from fully overripe berries and sow immediately; seeds are recalcitrant, keeping viability ~1 month open (up to 6 months partially dried at 5 °C) and germinating in 21–28 days.[^morton-surinam][^nparks-uniflora][^icraf-uniflora]

## 3. Planting, spacing, and training

<a id="spacing-and-planting"></a>
In frost-prone Zone 9B, wait until spring warmth; in frost-free Zones 10–11, plant year-round.[^uf-fp202] Space standard fruiting trees 3–4 m apart, or space fruiting screens 0.6–1.5 m (2–5 ft) apart in rows (with 5 m alley width in managed plantings).[^uf-fp202][^icraf-uniflora]

<a id="irrigation-and-pruning"></a>
- **Nutrition and water:** Apply a complete balanced fertilizer four times per year and irrigate regularly during spring and fall fruiting flushes; water responsiveness quickly increases berry size and juiciness.[^morton-surinam][^nparks-uniflora]
- **Pruning trade-off & PPE:** Unpruned bushes produce the heaviest fruit load.[^morton-surinam][^nparks-uniflora] If shaping a hedge, batter the sides so the top stays slightly narrower than the base to preserve lower-canopy fruiting wood, and trim in well-ventilated outdoor air—volatile leaf oils can trigger respiratory irritation in sensitive workers.[^morton-surinam][^uf-fp202]

## 4. Field diagnostics

<a id="pests-and-rot"></a>
- **Sudden lean or blow-over:** Dig around the crown for large white grub larvae chewing structural roots, and distinguish insect severance from wet-soil crown decay caused by *Rhizoctonia solani* or *Armillariella tabescens*.[^morton-surinam]
- **Spotted or blighted leaves:** Separate cosmetic *Cercospora* / *Phyllosticta* leaf spots and *Corticium* thread blight from scale insects and caterpillars.[^morton-surinam][^uf-fp202]
- **Young leaves turning bronze or whole canopy reddening:** Bronze flush is normal new growth; overall winter reddening during cool, dry weather is a benign seasonal pigmentation shift rather than nutrient collapse.[^morton-surinam]

[^morton-surinam]: [Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/surinam_cherry.html).
[^nparks-uniflora]: [Singapore NParks Flora & Fauna Web — Eugenia uniflora L.](https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996).
[^uf-assessment-uniflora]: [UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas — Eugenia uniflora](https://assessment.ifas.ufl.edu/assessments/eugenia-uniflora/).
[^uf-fp202]: [Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Eugenia uniflora: Surinam Cherry, UF/IFAS Extension FPS-202 (rev. October 2023)](https://ask.ifas.ufl.edu/publication/FP202/pdf).
[^icraf-uniflora]: [C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).
