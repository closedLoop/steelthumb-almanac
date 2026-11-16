---
type: Procedure
title: Establish and Train Jackfruit
description: Selecting well-drained frost-free soils, germinating short-lived recalcitrant seeds for taproot preservation, grafting or air-layering clonal cultivars, spacing and topping for cauliflorous scaffold fruit, and preventing Rhizopus artocarpi rot.
status: draft
sources:
- id: elevitch-2006
  title: "Artocarpus heterophyllus (jackfruit) — Elevitch & Manner (2006)"
  resource: https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf
- id: ctahr-fn19
  title: "Jackfruit (F_N-19) — Love & Paull (2011), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf
- id: ctahr-pd29
  title: "Rhizopus Rot of Jackfruit (PD-29) — Nelson (2005), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf
- id: stfc-jackfruit
  title: "Jackfruit (Artocarpus heterophyllus) — Sub-Tropical Fruit Club of Queensland"
  resource: https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jackfruit.md
  claims:
  - id: site-soil-drainage
    kind: recommendation
    statement: 'Site jackfruit below 1,000 m elevation in full sun and wind shelter on deep, well-drained loam or sandy loam at pH 5.0–7.5 (ideal 6.0–6.5), strictly avoiding stagnant water basins where >1–2 days of flooding kills roots.'
    quantity:
      property: soil_ph_target
      unit: pH
      min: 5.0
      max: 7.5
      basis: accepted soil pH tolerance range for tropical orchard soils
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Soils, pH range, drainage sensitivity, and elevation (pp. 5–6)
    - source_id: ctahr-fn19
      relation: supports
      locator: Site and soil drainage guidelines (p. 2)
  - id: recalcitrant-seed-and-cloning
    kind: recommendation
    statement: 'Sow rinsed recalcitrant seeds promptly within ~1 month (24 h soak aids 1–3 week germination) either direct-in-field or in deep containers; clone named cultivars by cleft/side-veneer grafting, patch/chip budding, or IBA/NAA air-layering (~100 days), and transplant seedlings before 3–4 months (~20 cm tall, ~9 mm stem) to prevent taproot damage.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Seed viability, <3–4 mo outplanting limit, grafting, and air-layering (pp. 6–8)
    - source_id: ctahr-fn19
      relation: supports
      locator: Seed germination and vegetative propagation (pp. 2–3)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Rooting hormones (IBA/NAA) and air-layering practice
  - id: spacing-and-canopy-topping
    kind: recommendation
    statement: 'Space standard vigorous trees 7.5–12 m apart (or 4.6–7.6 × 6.1–7.6 m for compact grafted varieties like Black Gold or Gold Nugget), and head back the leader around 3–5 m by Year 2–3 while preserving strong horizontal primary scaffolds for cauliflorous trunk and limb fruiting.'
    quantity:
      property: field_tree_spacing
      unit: m
      min: 4.6
      max: 12.0
      basis: compact grafted row spacing minimum (4.6 m) to wide standard seedling canopy spacing (12.0 m)
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Spacing options, dwarf spacing, and pruning at 3–5 m (pp. 8–9)
    - source_id: ctahr-fn19
      relation: supports
      locator: Spacing and training height control (pp. 2–3)
  - id: pollination-and-crop-load
    kind: recommendation
    statement: 'Retain windbreak shelter while allowing light breezes for pollination (using gentle hand-rubbing of fresh male spikes onto receptive female heads if young solitary trees set poorly), and thin excessive fruitlets early so trunk and scaffold limbs carry evenly spaced syncarps without splitting.'
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Male/female flowering timing, pollination, and fruit thinning (pp. 3–4, 9–10)
    - source_id: ctahr-fn19
      relation: supports
      locator: Pollination and heavy-load management (p. 2)
  - id: rhizopus-rot-diagnostics-ipm
    kind: recommendation
    statement: 'Scout male spikes and developing cauliflorous fruit during warm wet periods for soft brownish-black watery rot covered in coarse dark whiskery Rhizopus artocarpi sporangia; prune dying spent male inflorescences, strip and destroy infected fruit, widen spacing, and prune dense foliage to boost canopy airflow.'
    evidence:
    - source_id: ctahr-pd29
      relation: supports
      locator: Diagnostics and cultural sanitation for Rhizopus artocarpi
    - source_id: elevitch-2006
      relation: supports
      locator: Rhizopus rot control via pruning and sanitation (p. 10)
---

# Establish and Train Jackfruit

Site selection, taproot-safe propagation, scaffold shaping for cauliflorous fruiting, and *Rhizopus* sanitation for [jackfruit](../crops/jackfruit.md).

## Site selection and drainage

<a id="site-soil-drainage"></a>
Plant jackfruit below `1,000 m` elevation in warm frost-free full sun protected from cyclonic winds (`0 °C` freezes scorch leaves and `-2 °C` kills young trees).[^elevitch-2006][^ctahr-fn19] Deep, well-drained alluvial or sandy loams at **`pH 5.0–7.5`** (`6.0–6.5` preferred) work well provided subsoils drain freely—**even `1–2 days` of standing water causes rapid tree death**.[^elevitch-2006]

## Recalcitrant seeds, grafting, and taproot safety

<a id="recalcitrant-seed-and-cloning"></a>
Because jackfruit forms a long, easily bruised taproot and seeds lose viability within roughly `1 month`:
- **Seedlings & rootstocks:** Wash seeds cleanly from fresh fruit, soak in water for `24 h` (or gibberellic acid), and sow shallowly (`1–3 weeks` emergence).[^elevitch-2006] Either sow `2–3` seeds directly at the orchard stake (thinning to the strongest) or grow in tall deep polybags and **transplant before `3–4 months` (`~20 cm` height, `~9 mm` caliper)** before the taproot coils.[^elevitch-2006][^ctahr-fn19]
- **Clonal propagation:** Seedling trees vary widely in flesh texture and smell, so clone prized lines via `cleft` or `side-veneer` grafting, `patch`/`chip` budding onto vigorous young rootstocks, or air-layering ringed shoots treated with `IBA/NAA` hormone (`~100 days` to root).[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit]

## Spacing, canopy topping, and scaffold structure

<a id="spacing-and-canopy-topping"></a>
Match orchard geometry to cultivar vigor and harvest reach:
- **Standard / seedling blocks:** `7.5–12 m` spacing in square grids.[^elevitch-2006]
- **Compact grafted blocks (`'Black Gold'`, `'Gold Nugget'`):** `4.6–7.6 × 6.1–7.6 m`.[^elevitch-2006][^ctahr-fn19]
- **Topping & scaffold pruning:** Head back the dominant leader around **`3–5 m`** in Year `2–3` and maintain annual selective cuts thereafter to keep `4.5–30 kg` trunk- and branch-borne fruit safely reachable, clearing thin interior twigs so cauliflorous cushions on the trunk and sturdy lower limbs receive light and clean airflow.[^elevitch-2006][^ctahr-fn19]

## Flowering, thinning, and Rhizopus IPM

<a id="pollination-and-crop-load"></a>
Young trees commonly produce drooping male spikes `1–2 years` before the first stout cauliflorous female heads appear on the trunk and lower limbs.[^elevitch-2006] Pollination proceeds by wind and small insects/beetles; on isolated young trees with few male flowers, lightly rubbing a pollen-shedding male spike across fresh receptive female spikes can improve symmetrical set.[^elevitch-2006][^ctahr-fn19] Thin overcrowded fruitlets once set holds so heavy developing syncarps remain cleanly spaced rather than crushing or snapping young scaffolds.[^elevitch-2006]

<a id="rhizopus-rot-diagnostics-ipm"></a>
Inspect lower trunk clusters weekly in warm rainy periods for ***Rhizopus artocarpi* rot** (soft watery brown lesions rapidly blackened by coarse whiskery sporangiophores, frequently colonizing dying male spikes first).[^ctahr-pd29] Avoid wounding fruit, prune spent rotting male spikes promptly, pull and bury infected syncarps away from the orchard, and thin dense interior shoots so breezes dry the cauliflorous trunk zone rapidly.[^ctahr-pd29][^elevitch-2006]

[^elevitch-2006]: [Elevitch & Manner (2006) — Artocarpus heterophyllus (jackfruit), Species Profiles for Pacific Island Agroforestry](https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf)
[^ctahr-fn19]: [Love & Paull (2011) — Jackfruit, UH-CTAHR F_N-19](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf)
[^ctahr-pd29]: [Nelson (2005) — Rhizopus Rot of Jackfruit, UH-CTAHR PD-29](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf)
[^stfc-jackfruit]: [Sub-Tropical Fruit Club of Queensland — Jackfruit (Artocarpus heterophyllus)](https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/)
