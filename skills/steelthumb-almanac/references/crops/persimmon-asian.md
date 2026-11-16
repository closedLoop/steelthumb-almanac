---
type: Crop
title: Asian Persimmon
status: draft
sources:
  - id: grin_kaki
    title: "USDA-ARS GRIN-Global: Diospyros kaki Thunb."
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14293
  - id: uf_persimmon
    title: "UF/IFAS Gardening Solutions: Japanese Persimmon"
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/japanese-persimmon/
  - id: uf_nfrec_persimmon
    title: "UF/IFAS NFREC: Persimmon, a Profitable Alternative Tree Fruit Crop for Florida and the Southeast"
    resource: https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/
  - id: ucdavis_persimmon
    title: "UC Davis Fruit & Nut Research: Persimmon Crop Profile"
    resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf
  - id: tamu_persimmon
    title: "Texas A&M AgriLife Extension: Persimmons"
    resource: https://aggie-horticulture.tamu.edu/fruit-nut/wp-content/uploads/sites/6/2015/04/persimmons_2015.pdf
  - id: ucce_stanislaus_persimmon
    title: "UCCE Stanislaus County: Persimmon Care"
    resource: https://ucanr.edu/sites/default/files/2011-06/111656.pdf
  - id: ctahr_persimmon
    title: "University of Hawaii CTAHR: Persimmon (CFS-PERS-3A)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-PERS-3A.pdf
  - id: ucce_pruning_2021
    title: "UCCE Master Gardeners: Fruit Trees Care and Maintenance - Winter Pruning"
    resource: https://ucanr.edu/sites/default/files/2021-03/346105.pdf
  - id: uada_persimmon
    title: "University of Arkansas Division of Agriculture: Persimmon"
    resource: https://www.uaex.uada.edu/yard-garden/in-the-garden/reference-desk/fruits/persimmon.aspx
  - id: ncsu_kaki
    title: "NC State Extension Plant Toolbox: Diospyros kaki"
    resource: https://plants.ces.ncsu.edu/plants/diospyros-kaki/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: fruit-and-nut
  taxon: Diospyros kaki
  notes: "Cultivars divide sharply between crisp-eating PCNA types (e.g., Fuyu, Jiro) and astringent PCA types (e.g., Hachiya, Tanenashi, Saijo) that require full softening or curing before eating."
  claims:
    - id: kaki-taxonomy-zone
      kind: descriptive
      statement: Asian persimmon (Diospyros kaki) is a subtropical to warm-temperate deciduous tree native to East Asia that performs across USDA Hardiness Zones 7 to 10.
      quantity:
        property: hardiness zone range
        min: 7
        max: 10
        unit: USDA zone
      evidence:
        - source_id: grin_kaki
          relation: supports
          locator: Taxon detail and native distribution
        - source_id: uf_persimmon
          relation: supports
          locator: Growing Zones 7-10 overview
        - source_id: ncsu_kaki
          relation: supports
          locator: Hardiness Zones 7a-10b profile
    - id: kaki-low-chill-cold
      kind: descriptive
      statement: Asian persimmon requires fewer than 100 winter chilling hours and tolerates dormant winter temperatures down to roughly 10 F (-12 C).
      quantity:
        property: chilling requirement upper bound
        value: 100
        unit: hours
      evidence:
        - source_id: uf_persimmon
          relation: supports
          locator: Chill requirement under 100 hours
        - source_id: tamu_persimmon
          relation: supports
          locator: Cold hardiness to ~10 F
    - id: kaki-soil-ph
      kind: recommendation
      statement: Plant Asian persimmon in full sun on fertile, well-drained loam or sandy loam with soil pH between 6.0 and 6.5.
      quantity:
        property: soil pH
        min: 6.0
        max: 6.5
        unit: pH
      evidence:
        - source_id: uf_persimmon
          relation: supports
          locator: Site and soil pH 6.0-6.5
        - source_id: tamu_persimmon
          relation: supports
          locator: Well-drained pH 6.0-6.5 guidance
        - source_id: uada_persimmon
          relation: supports
          locator: Soil pH 6.0-6.5 recommendation
    - id: kaki-spacing-range
      kind: recommendation
      statement: Space standard orchard and yard Asian persimmon trees 15 to 20 ft (4.5 to 6 m) apart to admit canopy light and manage vigorous spreading cultivars.
      quantity:
        property: tree spacing
        min: 15
        max: 20
        unit: ft
      evidence:
        - source_id: tamu_persimmon
          relation: supports
          locator: Orchard and yard spacing 15-20 ft
        - source_id: uada_persimmon
          relation: supports
          locator: Tree spacing 15-20 ft
        - source_id: uf_nfrec_persimmon
          relation: qualifies
          locator: Commercial 15x20 to 20x20 ft layout
    - id: kaki-astringency-classification
      kind: descriptive
      statement: Asian persimmon cultivars fall into four physiological groups based on tannin loss and pollination response, led in cultivation by Pollination-Constant Non-Astringent (PCNA, crisp when firm) and Pollination-Constant Astringent (PCA, edible only when fully soft or cured), alongside PVNA and PVA types.
      evidence:
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Four astringency groups PCNA, PVNA, PVA, PCA
        - source_id: uf_persimmon
          relation: supports
          locator: Astringent vs non-astringent cultivar separation
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: Cultivar table separating PCNA and PCA
    - id: kaki-rootstock-tradeoffs
      kind: descriptive
      statement: Rootstock choice alters regional survival and graft compatibility because Diospyros virginiana resists wet root rot and suckers heavily, D. lotus resists sucking but fails with Fuyu and is prone to crown gall, and D. kaki seedlings are preferred in California orchards.
      evidence:
        - source_id: ucdavis_persimmon
          relation: supports
          locator: D. kaki, D. lotus, and D. virginiana rootstock comparison
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: D. virginiana wet-soil adaptation and heavy suckering
        - source_id: tamu_persimmon
          relation: supports
          locator: Fuyu incompatibility on D. lotus
    - id: kaki-brittle-wood-thinning
      kind: recommendation
      statement: Train strong wide-angle open-center scaffolds, prune in winter on 1-year-old fruiting wood, and thin excess fruit or prop loaded limbs because persimmon wood is brittle and overcropping drives alternate bearing and limb breakage.
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Open-center training, wide scaffold angles >45 deg
        - source_id: ucce_pruning_2021
          relation: supports
          locator: Winter-only pruning and 1-year-old fruiting wood
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: Thinning and limb breakage prevention
        - source_id: ctahr_persimmon
          relation: supports
          locator: Alternate bearing and branch propping
    - id: kaki-calyx-clip-harvest
      kind: recommendation
      statement: Harvest mature fruit by clipping cleanly with hand shears above the 4-lobed green calyx so a short T-stem and intact calyx remain on every persimmon without tearing skin or bruising adjacent spurs.
      evidence:
        - source_id: ctahr_persimmon
          relation: supports
          locator: Clipping with short stem and intact calyx
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Harvest handling by calyx clipping
    - id: kaki-diagnostic-drop-pests
      kind: recommendation
      statement: Distinguish physiological fruit drop caused by excessive nitrogen, moisture fluctuations, or lack of pollination from biotic damage such as Botryosphaeria canker dieback, Cercospora angular leaf spot, or ant-protected mealybugs and scale beneath the calyx.
      evidence:
        - source_id: tamu_persimmon
          relation: supports
          locator: Premature drop linked to nitrogen excess and drought stress
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Botryosphaeria, Cercospora, mealybug, and scale symptoms
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Ant farming of mealybugs and scale
    - id: kaki-unripe-astringency-caution
      kind: descriptive
      statement: Unripe PCA and unpollinated PVNA fruits contain high levels of water-soluble tannins that cause severe oral astringency and must be ripened until soft or treated before raw consumption.
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Unripe astringency warning and Hachiya softening
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Soluble tannin loss only on softening or CO2/ethanol curing
---

# Asian Persimmon

Asian persimmon (*Diospyros kaki* Thunb.) is a deciduous subtropical-to-warm-temperate fruit tree managed differently by cultivar astringency group, rootstock compatibility, and brittle limb load. <a id="kaki-taxonomy-zone"></a>Native to East Asia and cultivated widely across warm climates, *D. kaki* performs best in USDA Hardiness Zones 7 to 10 [^grin_kaki] [^uf_persimmon] [^ncsu_kaki].

<a id="kaki-astringency-classification"></a>Cultivars fall into four physiological classes based on soluble tannin behavior and seed/pollination response [^ucdavis_persimmon] [^uf_persimmon] [^uf_nfrec_persimmon]:

- **PCNA (Pollination-Constant Non-Astringent):** Fruit lose astringency on the tree and are eaten crisp while still firm and orange (`Fuyu`, `Jiro`, `Izu`, `Ichikikei Jiro`, `Suruga`) [^uf_nfrec_persimmon].
- **PCA (Pollination-Constant Astringent):** Fruit remain strongly puckering until soft-ripe on or off the tree, cured chemically/by freezing, or peeled and dried (`Hachiya`, `Tanenashi`, `Saijo`, `Eureka`, `Tamopan`) [^uf_nfrec_persimmon] [^ucce_stanislaus_persimmon].
- **PVNA & PVA (Pollination-Variant types):** In PVNA (`Maru`, `Hyakume`), dark seeded flesh loses astringency around seeds when pollinated, whereas seedless fruit stay astringent; PVA cultivars only lose astringency directly adjacent to seeds [^ucdavis_persimmon].

## Quick reference

| Facet | Summary | Details |
| :--- | :--- | :--- |
| **Material** | Deciduous *Diospyros kaki* scion grafted to regionally adapted rootstock | [Classification](#kaki-astringency-classification), [Rootstocks](#kaki-rootstock-tradeoffs) |
| **Site, soil, and pH** | Full sun; well-drained loam or sandy loam at pH 6.0-6.5; Zones 7-10 (<100 chill hr) | [Zones](#kaki-taxonomy-zone), [Chill & Cold](#kaki-low-chill-cold), [Soil pH](#kaki-soil-ph) |
| **Planting, spacing, and propagules** | 15-20 ft apart; match rootstock to soil drainage and scion compatibility | [Spacing](#kaki-spacing-range), [Establish procedure](../procedures/establish-persimmon-asian.md) |
| **Care, pruning, and training** | Open-center 3-4 wide-angle scaffolds; prune in winter only on 1-yr wood; thin fruit & prop limbs | [Training & Thinning](#kaki-brittle-wood-thinning), [Establish procedure](../procedures/establish-persimmon-asian.md) |
| **Diagnostics & Investigate** | Separate drought/excess-N/no-pollination fruit drop from ant-tended calyx mealybugs, scale, *Cercospora* spots, or *Botryosphaeria* canker | [Diagnostics](#kaki-diagnostic-drop-pests) |
| **Harvest & Postharvest** | Clip T-stem leaving 4-lobed calyx attached; eat PCNA crisp or cure/soften PCA | [Calyx Clip](#kaki-calyx-clip-harvest), [Harvest procedure](../procedures/harvest-persimmon-asian.md) |
| **Safety & Handling** | Never eat firm unripe PCA fruit raw (intense soluble-tannin puckering); respect brittle wood & limb snap during thinning/harvest | [Unripe Caution](#kaki-unripe-astringency-caution), [Thinning](#kaki-brittle-wood-thinning) |
| **Sources & Gaps** | 10 USDA/university extension sources verified; cultivar-specific numeric thinning spacing and commercial CA postharvest CO2/ethanol chamber protocols remain unverified locally | [Research notes](../sources/persimmon-asian-research.md) |

## Climate, soil, and rootstocks

<a id="kaki-low-chill-cold"></a>Most cultivars require fewer than 100 winter chilling hours below 45°F and survive dormant temperatures down to roughly 10°F (-12°C), though late spring freezes after budbreak still kill emerging shoots [^uf_persimmon] [^tamu_persimmon]. <a id="kaki-soil-ph"></a>Trees prefer full sun in fertile, well-drained soil adjusted to pH 6.0–6.5 [^uf_persimmon] [^tamu_persimmon] [^uada_persimmon].

<a id="kaki-rootstock-tradeoffs"></a>Rootstock choice must follow regional moisture and cultivar compatibility rather than convenience [^ucdavis_persimmon] [^uf_nfrec_persimmon] [^tamu_persimmon]:

- ***Diospyros virginiana* (American persimmon):** Preferred in the humid southeastern U.S. for tolerance of heavy/wet soils, root rot, and cold, but suckers heavily from shallow roots and gives uneven scion vigor [^uf_nfrec_persimmon].
- ***Diospyros kaki* (Oriental seedling):** Standard in California for broad compatibility and low suckering, though less flood-tolerant than *D. virginiana* [^ucdavis_persimmon].
- ***Diospyros lotus* (Date-plum):** Non-suckering and vigorous in dry California sites, but susceptible to crown gall and **incompatible with `Fuyu` and several non-astringent cultivars** [^ucdavis_persimmon] [^tamu_persimmon].

## Canopy management, harvest, and diagnostics

<a id="kaki-spacing-range"></a>Plant trees 15–20 ft apart to maintain airflow and light across the canopy [^tamu_persimmon] [^uada_persimmon] [^uf_nfrec_persimmon]. <a id="kaki-brittle-wood-thinning"></a>Because persimmon bears on current-season shoots arising from 1-year-old wood and has brittle limbs, train an open-center vase with 3–4 wide-angled scaffolds (>45°), restrict structural cuts to winter dormancy, and thin excess fruit or brace loaded branches to curb alternate bearing and snap damage [^ucce_stanislaus_persimmon] [^ucce_pruning_2021] [^uf_nfrec_persimmon] [^ctahr_persimmon]. See [Establish and prune Asian persimmon](../procedures/establish-persimmon-asian.md).

<a id="kaki-calyx-clip-harvest"></a>At full cultivar color, harvest with clean hand clippers by cutting the twig cleanly above the 4-lobed green calyx so the intact calyx remains seated on the shoulder without tearing the skin [^ctahr_persimmon] [^ucdavis_persimmon]. See [Thin, harvest, and cure Asian persimmon](../procedures/harvest-persimmon-asian.md).

<a id="kaki-diagnostic-drop-pests"></a>Check premature June/summer fruit drop against soil moisture swings, excess nitrogen fertilization, or unpollinated seedless fruit in pollination-dependent clones before blaming pests [^tamu_persimmon]. Inspect under the persistent green calyx for honeydew, mealybugs, and scale farmed by ants, watch leaves for angular *Cercospora* spots in humid summers, and remove dead twigs showing *Botryosphaeria* cankers [^ucdavis_persimmon] [^ucce_stanislaus_persimmon].

<a id="kaki-unripe-astringency-caution"></a>Never eat unripe PCA (e.g., `Hachiya`, `Tanenashi`, `Saijo`) or unpollinated PVNA fruit while firm because high water-soluble tannins trigger immediate intense mouth puckering until fully softened, frozen-thawed, or cured [^ucce_stanislaus_persimmon] [^ucdavis_persimmon].

[^grin_kaki]: USDA-ARS GRIN-Global taxon detail for *Diospyros kaki* Thunb. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=14293)
[^uf_persimmon]: UF/IFAS Gardening Solutions: *Japanese Persimmon* (https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/japanese-persimmon/)
[^uf_nfrec_persimmon]: UF/IFAS NFREC: *Persimmon: A Profitable Alternative Tree Fruit Crop for Florida and the Southeast* (https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/)
[^ucdavis_persimmon]: UC Davis Fruit & Nut Research and Information Center: *Persimmon Crop Profile* (https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf)
[^tamu_persimmon]: Texas A&M AgriLife Extension: *Persimmons* (https://aggie-horticulture.tamu.edu/fruit-nut/wp-content/uploads/sites/6/2015/04/persimmons_2015.pdf)
[^ucce_stanislaus_persimmon]: UCCE Stanislaus County: *Persimmon Care* (https://ucanr.edu/sites/default/files/2011-06/111656.pdf)
[^ctahr_persimmon]: University of Hawaii CTAHR: *Persimmon (CFS-PERS-3A)* (https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-PERS-3A.pdf)
[^ucce_pruning_2021]: UCCE Master Gardeners: *Fruit Trees: Care and Maintenance - Winter Pruning* (https://ucanr.edu/sites/default/files/2021-03/346105.pdf)
[^uada_persimmon]: University of Arkansas Division of Agriculture: *Persimmon* (https://www.uaex.uada.edu/yard-garden/in-the-garden/reference-desk/fruits/persimmon.aspx)
[^ncsu_kaki]: NC State Extension Plant Toolbox: *Diospyros kaki* (https://plants.ces.ncsu.edu/plants/diospyros-kaki/)
