---
type: Procedure
title: 'Establish yaupon holly: propagules, spacing, and tea-safe management'
description: Establish vegetative or container yaupon holly transplants in cool weather, space hedges versus trees cleanly, limit routine fertility, manage flammability and root suckers, and separate tea-grade plots from ornamental pesticide regimes.
status: draft
sources:
- id: usda-fs-yaupon
  title: USDA-NRCS Plant Fact Sheet — Yaupon (Ilex vomitoria Ait.)
  resource: https://plants.sc.egov.usda.gov/DocumentLibrary/factsheet/pdf/fs_ilvo.pdf
- id: ncsu-yaupon
  title: NC State Extension Gardener Plant Toolbox — Ilex vomitoria
  resource: https://plants.ces.ncsu.edu/plants/ilex-vomitoria/
- id: uf-yaupon-orn
  title: UF/IFAS Gardening Solutions — Yaupon Holly
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/shrubs/yaupon-holly/
- id: uf-eny2054
  title: UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use
  resource: https://journals.flvc.org/edis/en/article/download/121727/127435
- id: clemson-holly
  title: Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina
  resource: https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/
- id: biorxiv-2025-yaupon
  title: bioRxiv preprint (2025) — Leaf stage and roasting shape methylxanthine levels, chlorogenic acid, and overall metabolic profile of Ilex vomitoria leaf extracts
  resource: https://www.biorxiv.org/content/10.1101/2025.09.29.679294v1.full
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: propagule-selection
    kind: recommendation
    statement: Establish plantings from containerized nursery stock, stem cuttings (e.g., vegetative clones rooted in 1:1 peat:vermiculite under greenhouse trials), or wild saplings dug during spring or fall rather than summer heat—trimming tops on freshly dug plants to curb moisture loss—because unstratified seed requires cold stratification overwinter and can take up to 18 months to germinate.
    quantity:
      property: seed_germination_delay_max
      value: 18
      unit: mo
    applicability:
      conditions: Comparing vegetative/container establishment against slow sexually propagated seed lots.
    evidence:
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Establishment
    - source_id: ncsu-yaupon
      relation: supports
      locator: Cultural Info / Propagation
    - source_id: biorxiv-2025-yaupon
      relation: supports
      locator: Methods 2.1 (preprint greenhouse cloning)
  - id: cool-season-spacing
    kind: recommendation
    statement: Transplant preferably in the cool season, spacing shrubs 6 to 24 ft apart (6 to 12 ft for clipped tea hedges or screens, and 12 to 24 ft for specimen trees capable of reaching 15 to 25 ft height/spread), and water plants in immediately to establish root-to-soil contact.
    quantity:
      property: plant_spacing
      min: 6
      max: 24
      unit: ft
    applicability:
      conditions: Field and garden layout across dwarf/hedge density versus open tree forms.
    evidence:
    - source_id: uf-eny2054
      relation: supports
      locator: Establishment and cultural management
    - source_id: ncsu-yaupon
      relation: supports
      locator: Dimensions / Spacing
    - source_id: uf-yaupon-orn
      relation: supports
      locator: Planting and Care
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Establishment
  - id: drought-roots-no-excess-n
    kind: recommendation
    statement: During early establishment use longer, less frequent deep irrigations to encourage deep drought-resistant rooting and optionally apply only light balanced nutrition (e.g., 13-13-13 if rapid establishment is wanted); once established in tea plots, withhold routine irrigation and avoid excess nitrogen fertilizer, which risks water pollution and boosts sap-feeding aphids.
    applicability:
      conditions: Separating low-input rainfed tea orchards from manicured irrigated landscape hedges.
    evidence:
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Establishment / Management
    - source_id: uf-eny2054
      relation: supports
      locator: Irrigation and fertilization
  - id: defensible-space-suckers
    kind: recommendation
    statement: Site all plantings outside the home defensible-space perimeter due to high flammability, shear or coppice only when prepared to remove emerging root suckers that build dense thickets, and limb up lower branches if training contoured silvery-bark multi-trunk trees.
    applicability:
      conditions: Wildfire-conscious residential landscapes and thicket vs. specimen training.
    evidence:
    - source_id: ncsu-yaupon
      relation: supports
      locator: Fire Risk / Description
    - source_id: usda-fs-yaupon
      relation: supports
      locator: Management
    - source_id: uf-yaupon-orn
      relation: supports
      locator: Pruning and Training
  - id: food-safe-ipm
    kind: recommendation
    statement: Never apply ornamental-only systemic or contact pesticides to bushes harvested for tea—manage edible plantings pesticide-free or strictly with organic products labeled for tea—and leverage tolerant genetics such as dwarf cultivar Nana where yaupon psyllid (Gyropsylla ilecis) or soil nematodes pressure young growth.
    applicability:
      conditions: Regulatory separation between ornamental landscape yaupon and food/beverage yaupon harvest blocks.
    evidence:
    - source_id: uf-eny2054
      relation: supports
      locator: Pest Management for Tea Production
    - source_id: clemson-holly
      relation: supports
      locator: Nematodes on Holly / Resistant Varieties
  relations:
  - predicate: applies_to
    target: /crops/yaupon-holly.md
---

# Establish yaupon holly: propagules, spacing, and tea-safe management

Establish rooted [yaupon holly](../crops/yaupon-holly.md) stock away from home foundations before building low-input hedges or multi-trunk trees suited to leaf harvest.

## Propagules, cool-season planting, and spacing

<a id="propagule-selection"></a>
Establish plantings from containerized nursery stock, stem cuttings (e.g., vegetative clones rooted in 1:1 peat:vermiculite under greenhouse trials[^biorxiv-2025-yaupon]), or wild saplings dug in spring or fall rather than summer heat—trimming tops of freshly dug stock to reduce transpiration loss—because fall-sown seeds require cold overwinter stratification and can take up to 18 months to germinate.[^usda-fs-yaupon][^ncsu-yaupon]

<a id="cool-season-spacing"></a>
Transplant during the cool season and water deeply immediately after setting roots to settle soil contact.[^uf-eny2054][^usda-fs-yaupon] Allow 6 to 24 ft between plants—6 to 12 ft for compact hedges and leaf-harvest rows, versus 12 to 24 ft for open specimen trees that reach 15 to 25 ft tall and wide.[^ncsu-yaupon][^uf-yaupon-orn]

## Early rooting, suckers, and edible IPM boundaries

<a id="drought-roots-no-excess-n"></a>
While establishing young plants, shift toward deeper, less frequent waterings rather than shallow sprinkles to encourage deep drought-hardy roots; optional light complete fertilizer (such as 13-13-13) speeds early growth,[^usda-fs-yaupon] but established tea plantings need no routine irrigation and must avoid excess nitrogen, which pollutes groundwater and encourages sap-sucking aphids.[^uf-eny2054]

<a id="defensible-space-suckers"></a>
Keep shrubs well outside home defensible fire zones because foliage carries a high flammability rating.[^ncsu-yaupon] Remove emerging root suckers regularly if preserving a discrete specimen instead of a spreading thicket,[^ncsu-yaupon][^usda-fs-yaupon] or remove lower limbs to highlight pale gray mottled trunks.[^uf-yaupon-orn]

<a id="food-safe-ipm"></a>
If harvesting leaves for tea, strictly separate edible blocks from ornamental spray schedules: ornamental holly insecticides (such as neonicotinoid soil drenches or non-food sprays) are illegal on tea crops, so keep tea plots pesticide-free or restricted to tea-labeled organic products and consider dwarf `'Nana'` where yaupon psyllid (*Gyropsylla ilecis*) or nematodes occur.[^uf-eny2054][^clemson-holly]

[^usda-fs-yaupon]: [USDA-NRCS Plant Fact Sheet — Yaupon (Ilex vomitoria Ait.)](https://plants.sc.egov.usda.gov/DocumentLibrary/factsheet/pdf/fs_ilvo.pdf).
[^ncsu-yaupon]: [NC State Extension Gardener Plant Toolbox — Ilex vomitoria](https://plants.ces.ncsu.edu/plants/ilex-vomitoria/).
[^uf-yaupon-orn]: [UF/IFAS Gardening Solutions — Yaupon Holly](https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/shrubs/yaupon-holly/).
[^uf-eny2054]: [UF/IFAS EDIS ENY-2054 — Yaupon Holly Culture and Pest Management for Tea Production and Ornamental Use](https://journals.flvc.org/edis/en/article/download/121727/127435).
[^clemson-holly]: [Clemson HGIC 2055 — Holly Diseases and Insect Pests in South Carolina](https://hgic.clemson.edu/factsheet/holly-diseases-insect-pests/).
[^biorxiv-2025-yaupon]: [bioRxiv preprint (2025) — Leaf stage and roasting shape methylxanthine levels, chlorogenic acid, and overall metabolic profile of Ilex vomitoria leaf extracts](https://www.biorxiv.org/content/10.1101/2025.09.29.679294v1.full).
