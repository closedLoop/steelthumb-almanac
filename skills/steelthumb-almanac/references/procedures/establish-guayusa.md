---
type: Procedure
title: 'Establish guayusa: clonal stakes, chakra shade, and root spacing'
description: Propagate guayusa exclusively by stem cuttings, suckers, or tissue culture rather than scarce seed; site plants in filtered agroforestry shade with dark organic soil, machete weeding, and room for hard lateral roots.
status: draft
sources:
- id: noriega-2025-guayusa
  title: Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/
- id: espinosa-2026-guayusa
  title: Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/
- id: alvarado-2025-guayusa
  title: Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon
  resource: https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf
- id: carvalho-2021-guayusa
  title: Carvalho et al. (2021 preprint) — In vitro micropropagation of Ilex guayusa under mWPM charcoal and light spectra
  resource: https://www.researchsquare.com/article/rs-478388/v1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clonal-stem-stakes
    kind: recommendation
    statement: "Propagate guayusa vegetatively rather than relying on rare, poorly germinating seed (~14% emergence): plant ~35 cm stem cuttings from healthy branches year-round under moist humid conditions or transplant basal suckers—noting untreated field cuttings average ~50% rooting efficiency, whereas in vitro nodal establishment (ethanol plus sodium hypochlorite surface disinfection on mWPM + activated charcoal with optional IBA and green/far-red light) overcomes woody rooting bottlenecks in clonal nurseries."
    quantity:
      property: field_cutting_length
      value: 35
      unit: cm
    applicability:
      conditions: Field stake propagation in perhumid tropical climates vs. clonal germplasm/micropropagation nurseries.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Traditional propagation practices
    - source_id: alvarado-2025-guayusa
      relation: supports
      locator: Seed vs. clonal germplasm collections
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Propagation efficiency & biotechnological strategies
    - source_id: carvalho-2021-guayusa
      relation: supports
      locator: Abstract (preprint in vitro protocol)
  - id: soil-chakra-siting
    kind: recommendation
    statement: Favor deep dark organic topsoil or well-drained sandy-loam agroforestry sites over heavy yellow clay, test disturbed Amazonian ground for heavy metals beforehand, and set plants near parcel corners or at wide modeled plantation densities (~625 plants/ha) to accommodate large hard spreading lateral roots and keep plantings clear of neighboring agrochemical spray.
    quantity:
      property: plantation_density_benchmark
      value: 625
      unit: plants/ha
    applicability:
      conditions: Kichwa chakra edge siting vs. modeled smallholder monoculture-equivalent density in Napo/Pastaza.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Chakra layout, soils, & chemical avoidance
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Agro-ecological parameters & market supply model
  - id: balanced-partial-shade
    kind: recommendation
    statement: Establish young plants and clonal stock under moderated partial forest/agroforestry shade—since semi-darkness promotes early growth and shoot branching, whereas farmers observe chlorosis in exposed full-sun blocks—while avoiding dense overcast neighbor canopies that trigger epiphytes and moss fouling on stems and leaves.
    applicability:
      conditions: Understory light management inside multi-strata agroforestry systems.
    evidence:
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Shading and branch proliferation
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Sunlight vs. excessive shade management
  - id: manual-weeding-pruning
    kind: recommendation
    statement: Clear competing understory regrowth periodically by machete or hand weeding without applying residual synthetic herbicides around tea roots, and maintain manageable shrub/small-tree height via selective branch pruning because unmanaged trees eventually climb 10 to 15 m or taller.
    applicability:
      conditions: Zero-herbicide chakra weed management and structural plucking-height control.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Weed management and agrochemical exclusion
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Tree dimensions
  relations:
  - predicate: applies_to
    target: /crops/guayusa.md
---

# Establish guayusa: clonal stakes, chakra shade, and root spacing

Establish verified [guayusa](../crops/guayusa.md) exclusively from vigorous clonal stakes, basal suckers, or tissue-cultured plantlets in filtered tropical shade rather than waiting on sparse seed lots.

## Clonal propagation and micropropagation

<a id="clonal-stem-stakes"></a>
Because domesticated *I. guayusa* flowers rarely and seeds exhibit ~14% germination, propagate year-round in perhumid lowlands using **35 cm** woody branch cuttings or basal suckers planted directly into moist soil.[^espinosa-2026-guayusa][^alvarado-2025-guayusa] Expect roughly 50% rooting efficiency with conventional cuttings; clonal germplasm banks and nurseries requiring higher uniformity can multiply sterilized nodal stems on mWPM medium with activated charcoal and IBA under green/far-red light (preprint micropropagation method).[^noriega-2025-guayusa][^carvalho-2021-guayusa]

## Soil choice, root clearance, and balanced shade

<a id="soil-chakra-siting"></a>
Select dark fertile forest soils over infertile compacted yellow clay, screen disturbed ground for heavy-metal contamination prior to food-crop planting,[^noriega-2025-guayusa][^espinosa-2026-guayusa] and allow generous lateral room (home-garden *chakra* corners or modeled field density around **625 plants/ha**, equivalent to ~4 x 4 m) to house large, hard spreading roots safely away from neighboring pesticide drift.[^espinosa-2026-guayusa][^noriega-2025-guayusa]

<a id="balanced-partial-shade"></a>
Provide moderate filtered canopy shade rather than harsh exposed clearcuts or choked closed forest: semi-darkness stimulates branching and establishment,[^noriega-2025-guayusa] whereas Napo growers associate full-sun blocks with slow growth and leaf chlorosis, yet warn that overly dense adjacent tree crowns breed epiphytes and moss fouling on guayusa limbs and leaves.[^espinosa-2026-guayusa]

## Machete weeding and crown management

<a id="manual-weeding-pruning"></a>
Control competing weeds mechanically with regular machete clearing while strictly excluding herbicides, and tip-prune rising trunks/branches as plants mature so productive plucking crowns stay below unmanageable 10–15 m wild-forest heights.[^espinosa-2026-guayusa][^noriega-2025-guayusa]

[^noriega-2025-guayusa]: [Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa](https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/).
[^espinosa-2026-guayusa]: [Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/).
[^alvarado-2025-guayusa]: [Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon](https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf).
[^carvalho-2021-guayusa]: [Carvalho et al. (2021 preprint) — In vitro micropropagation of Ilex guayusa under mWPM charcoal and light spectra](https://www.researchsquare.com/article/rs-478388/v1).
