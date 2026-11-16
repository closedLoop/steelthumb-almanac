---
type: Procedure
title: 'Establish and Maintain American Persimmon (Diospyros virginiana)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/persimmon-american.md
  claims:
    - id: est-pa-taproot-planting
      kind: recommendation
      statement: >-
        Establish American persimmon using 1- to 2-year-old grafted bare-root liners or tall
        deep-pot nursery stock (or direct-seeded nuts stratified moist for 60 to 90 days)
        into a deep, narrow planting hole that accommodates the straight taproot vertically
        without bending, circling, or drying out.
      evidence:
        - source_id: psu-persimmon
          relation: supports
        - source_id: uky-ccd-cp1
          relation: supports
        - source_id: purdue-ho108
          relation: supports
    - id: est-pa-spacing-pollination
      kind: recommendation
      statement: >-
        Space trees 6.1 x 6.1 m (20 x 20 ft) in home orchards to 6.1 x 8.2 m (20 x 27 ft)
        in commercial rows; include 1 male per 20 to 23 females when growing seeded or dioecious
        lines, whereas grafted 90-chromosome self-fruitful/parthenocarpic selections ('Meader',
        'Prok') crop seedlessly on isolated trees.
      quantity:
        property: tree_in_row_spacing
        unit: m
        value: 6.1
      evidence:
        - source_id: purdue-ho108
          relation: supports
        - source_id: uky-ccd-cp1
          relation: supports
        - source_id: kysu-aps
          relation: supports
    - id: est-pa-wilt-twig-girdler-sanitation
      kind: recommendation
      statement: >-
        Guard against persimmon wilt (Cephalosporium diospyri) and twig girdler (Oncideres
        cingulata) by burning wilted trees (death usually follows 1 to 2 years after symptoms)
        and sealing fresh trunk bruises or pruning wounds with grafting wax or tree pitch in
        endemic southern stands; monitor borers, psyllids, and ambrosia beetles.
      evidence:
        - source_id: usda-nrcs-pg
          relation: supports
        - source_id: kysu-aps
          relation: supports
    - id: est-pa-minimal-pruning-biennial-thin
      kind: recommendation
      statement: >-
        Minimize routine pruning and heavy fertilization once the tree forms a central scaffold;
        on young grafted trees carrying excessive fruit load in heavy "on" years, thin off
        half or more of developing fruitlets within 1 month after June bloom to curb alternate-year
        bearing.
      evidence:
        - source_id: purdue-ho108
          relation: supports
sources:
  - id: usda-nrcs-pg
    title: 'USDA NRCS Plant Guide: Common Persimmon (Diospyros virginiana L.)'
    resource: 'https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf'
  - id: purdue-ho108
    title: 'Purdue University Extension (HO-108): Persimmons'
    resource: 'https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html'
  - id: kysu-aps
    title: 'Pomper et al. (KSU/ASHS): Pawpaw and the American Persimmon'
    resource: 'https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf'
  - id: uky-ccd-cp1
    title: 'University of Kentucky Center for Crop Diversification (CCD-CP-1): American Persimmon'
    resource: 'https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf'
  - id: psu-persimmon
    title: 'Penn State Extension: Native Persimmon in the Garden and the Kitchen'
    resource: 'https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen'
---

Successfully establishing [American persimmon](../crops/persimmon-american.md) (*Diospyros virginiana*) hinges on respecting its long, fragile taproot at planting, matching cultivar ploidy to pollination conditions, and keeping equine pastures separate from fruiting sites.

## Site selection, cultivar choice, and equine exclusion

1. **Full sun and drainage:** Select a full-sun site on moist, well-drained loam or heavy terrace soil where fruit ripens prior to hard autumn freezes; while wild trees tolerate rocky, droughty, or periodically wet bottomlands, good drainage speeds early establishment.[^usda-nrcs-pg][^psu-persimmon]
2. **Grafted vs. seedling stock:** Because seedlings require **4 to 9 years** to fruit (up to 10+ years in the wild) and roughly half emerge as non-fruiting males, plant **grafted clonal cultivars** which begin fruiting in **2 to 5 years** and preserve reliable size, flavor, and ripeness timing (`'Early Golden'`, `'Prok'`, `'Meader'`, `'Yates'`, `'John Rick'`, `'Morris Burton'`, `'Killen'`).[^kysu-aps][^purdue-ho108][^uky-ccd-cp1]
3. **Pasture safety:** Do NOT plant persimmon trees inside or overhanging horse paddocks—fallen persimmons trigger gastric phytobezoar impactions in equids *(see [crop safety notes](../crops/persimmon-american.md))*.

## Deep taproot planting and orchard spacing

1. **Handle the taproot delicately:** <a id="est-pa-taproot-planting"></a>Order vigorous **1- to 2-year-old trees** from nurseries specializing in tall tree pots or careful bare-root lifting (never attempt to spade-transplant established wild trees).[^psu-persimmon][^uky-ccd-cp1][^usda-nrcs-pg] Keep bare roots wrapped in wet burlap until the exact moment of planting. Dig a deep, vertical hole exceeding the full length of the unbent taproot; lower the taproot straight downward without folding or J-rooting, backfill firmly to remove air pockets, and water thoroughly immediately after planting.[^psu-persimmon][^uky-ccd-cp1]
2. **Direct seed stratification (for rootstock production):** Clean seeds of juicy pulp and chill-stratify in damp sand or media for **60 to 90 days** (~33–40 °F cited in forest silvics; ~50 °F cited in Purdue HO-108—both avoid desiccation), or sow fresh in a mulched autumn nursery bed for spring emergence before bench- or bark-grafting desired clones.[^purdue-ho108][^usda-nrcs-pg]
3. **Orchard spacing and pollination layout:** <a id="est-pa-spacing-pollination"></a>Space trees **6.1 × 6.1 m (20 × 20 ft)** in gardens or **6.1 × 8.2 m (20 × 27 ft)** in commercial rows.[^purdue-ho108][^uky-ccd-cp1] For dioecious seeded orchards, plant **1 male per 20 to 23 females**, whereas isolated gardens can rely on parthenocarpic 90-chromosome cultivars (`'Meader'`, `'Prok'`)—noting that cross-pollination of 90-chromosome females by wild 60-chromosome males typically causes seed abortion and seedless berries.[^kysu-aps][^uky-ccd-cp1]

## Canopy care, fertility, and biennial thinning

- <a id="est-pa-minimal-pruning-biennial-thin"></a>Mulch young root zones organically while keeping grass/sod competition away during years 1–3, and avoid disturbing surface roots with rotary tillers which provoke thickets of root suckers.[^usda-nrcs-pg][^psu-persimmon]
- Keep nitrogen light—established trees on healthy soils normally need zero supplemental fertilizer beyond light grass-edge feeding, and require minimal pruning beyond removing damaged, crossed, or overly low limbs to preserve a strong central framework (or maintaining multi-stem landscape form where desired).[^purdue-ho108]
- In heavy crop ("on") years on accessible young trees, thin off **50% or more of tiny fruitlets within 1 month after June bloom** to improve fruit size and smooth out biennial bearing cycles.[^purdue-ho108]

## Persimmon wilt and insect diagnostics

<a id="est-pa-wilt-twig-girdler-sanitation"></a>Monitor southern and midwestern blocks for two signature issues:
- **Persimmon wilt (*Cephalosporium diospyri*):** Leaves droop suddenly and trees decline to death within **1 to 2 years**; wind-borne spores invade bark bruises and cuts chewed by **twig girdlers** (*Oncideres cingulata*, which saw around small branches causing twigs to drop cleanly on the ground). Promptly **cut and burn diseased wilt trees**, gather/destroy girdled fallen twigs containing beetle eggs, and coat unavoidable trunk/limb bruises on healthy southern trees with tree pitch or grafting wax.[^usda-nrcs-pg]
- **Borers, psyllids, ambrosia beetles, webworms:** Inspect trunks for frass/sawdust holes from persimmon borers or ambrosia beetles (signaling stress), and physically remove silk webs of fall webworm or large hickory horned devil caterpillars if defoliation threatens young trees.[^usda-nrcs-pg][^kysu-aps]

[^usda-nrcs-pg]: USDA NRCS. Common Persimmon Plant Guide (pg_divi5.pdf). https://plants.sc.egov.usda.gov/DocumentLibrary/plantguide/pdf/pg_divi5.pdf
[^purdue-ho108]: Hayden, R.A. (2001). HO-108: Persimmons. Purdue University Extension. https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-108-w.html
[^kysu-aps]: Pomper, K., Crabtree, S., Lowe, J., & Lehman, J. Pawpaw and the American Persimmon (KSU/ASHS Workshop). https://kysu.edu/wp-content/uploads/2017/07/PomperAPSfin2.pdf
[^uky-ccd-cp1]: University of Kentucky Center for Crop Diversification. American Persimmon Crop Profile (CCD-CP-001). https://ccd.uky.edu/sites/default/files/2024-11/ccd-cp-001_american-persimmon.pdf
[^psu-persimmon]: Penn State Extension. Native Persimmon in the Garden and the Kitchen. https://extension.psu.edu/native-persimmon-in-the-garden-and-the-kitchen
