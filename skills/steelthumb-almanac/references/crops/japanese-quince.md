---
type: Crop
title: 'Japanese Quince (Chaenomeles spp.)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: jq-taxonomy-separation
      kind: descriptive
      statement: >-
        Japanese and flowering quinces (genus Chaenomeles: low-spreading C. japonica, upright
        C. speciosa, hybrid C. x superba, and taller C. cathayensis) are deciduous, usually thorny
        East Asian shrubs in Rosaceae with stamens in two rows and small (usually <=50-100 g),
        hard, stem-hugging pomes, botanically distinct from single-trunked common tree quince
        (Cydonia oblonga, stamens in one row) and thornless bark-exfoliating Pseudocydonia sinensis.
      evidence:
        - source_id: usda-grin-chaenomeles
          relation: supports
        - source_id: mizzou-quince
          relation: supports
        - source_id: pmc-10812678
          relation: supports
        - source_id: rhs-quince
          relation: supports
    - id: jq-cultivar-fruiting-groups
      kind: descriptive
      statement: >-
        Separate Chaenomeles cultivars by utility before planting: Baltic thornless fruiting
        selections ('Cido', 'Rasa', 'Darius', 'Rondo') were bred specifically for high-yield,
        spineless orchard harvest; traditional ornamental shrubs ('Rubra', 'Jet Trail', 'Toyo-Nishiki')
        bear spiny branches and sparser fruit; and modern 'Double Take' hybrids ('Scarlet Storm',
        'Orange Storm', 'Pink Storm') are thornless and double-flowered but intentionally fruitless.
      evidence:
        - source_id: rhs-cido
          relation: supports
        - source_id: intechopen-chaenomeles
          relation: supports
        - source_id: mizzou-quince
          relation: supports
        - source_id: ncsu-cspeciosa
          relation: supports
    - id: jq-cross-pollination-rule
      kind: recommendation
      statement: >-
        Plant at least three distinct genetically compatible fruiting Chaenomeles cultivars
        together in the same garden or orchard block, because fruiting Chaenomeles japonica
        genotypes are self-incompatible and require insect cross-pollination for full fruit set.
      quantity:
        property: minimum_distinct_cultivars
        unit: count
        value: 3
      evidence:
        - source_id: intechopen-chaenomeles
          relation: supports
    - id: jq-old-wood-postbloom-pruning
      kind: recommendation
      statement: >-
        Because Chaenomeles flowers in late winter to early spring on previous season old wood
        before leaf emergence (RHS Pruning Group 2 freestanding; Group 13 wall-trained), prune
        only lightly immediately after flowering rather than cutting dormant shoots in winter,
        and remove unwanted root suckers to contain colony spread.
      evidence:
        - source_id: rhs-pruning
          relation: supports
        - source_id: ncsu-cjaponica
          relation: supports
        - source_id: ncsu-cspeciosa
          relation: supports
    - id: jq-cooked-only-acidity
      kind: descriptive
      statement: >-
        Chaenomeles pomes are rock-hard, astringent, and extremely acidic (juice pH 2.4 to 2.9
        and 2.6 to 5.6% organic acids dominated by malic acid, alongside high soluble pectin and
        45 to 92 mg/100 g vitamin C), making them unpalatable raw and suited to cooked jellies,
        jams, syrups, marmalades, and concentrated acidifying juice substitutes for lemon.
      quantity:
        property: juice_ph
        unit: pH
        min: 2.4
        max: 2.9
      evidence:
        - source_id: ejfa-2021
          relation: supports
        - source_id: ftb-2025
          relation: supports
        - source_id: ncsu-chaenomeles
          relation: supports
    - id: jq-seed-amygdalin-thorns
      kind: descriptive
      statement: >-
        Remove the 50 to 80 seeds before blending or juicing Chaenomeles fruit because raw seeds
        contain cyanogenic glycosides (amygdalin yielding 0.3 to 0.7 mg HCN/g seed) hazardous
        if consumed raw without pretreatment, and wear sturdy gloves and eye protection when
        pruning or picking spiny cultivars.
      evidence:
        - source_id: pmc-10812678
          relation: supports
        - source_id: rhs-cido
          relation: qualifies
          note: RHS plant profiles direct fruit processors to check toxicity guidance before use.
        - source_id: ejfa-2021
          relation: qualifies
sources:
  - id: usda-grin-chaenomeles
    title: 'GRIN-Global Taxon Profile: Chaenomeles japonica (Thunb.) Lindl. ex Spach'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10007'
  - id: rhs-cjaponica
    title: 'Chaenomeles japonica | Japanese quince — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/plants/3461/chaenomeles-japonica/details'
  - id: rhs-cido
    title: "Chaenomeles japonica 'Cido' — Royal Horticultural Society"
    resource: 'https://www.rhs.org.uk/plants/205680/chaenomeles-japonica-cido/details'
  - id: rhs-quince
    title: 'How to grow quinces — Royal Horticultural Society'
    resource: 'https://www.rhs.org.uk/fruit/quince/grow-your-own'
  - id: rhs-pruning
    title: 'RHS Pruning Groups 1-13'
    resource: 'https://www.rhs.org.uk/pruning/rhs-pruning-groups'
  - id: ncsu-chaenomeles
    title: 'Chaenomeles — NC State Extension Gardener Plant Toolbox'
    resource: 'https://plants.ces.ncsu.edu/plants/chaenomeles/'
  - id: ncsu-cspeciosa
    title: 'Chaenomeles speciosa — NC State Extension Gardener Plant Toolbox'
    resource: 'https://plants.ces.ncsu.edu/plants/chaenomeles-speciosa/'
  - id: ncsu-cjaponica
    title: 'Chaenomeles japonica — NC State Extension Gardener Plant Toolbox'
    resource: 'https://plants.ces.ncsu.edu/plants/chaenomeles-japonica/'
  - id: mizzou-quince
    title: 'Common Quince, Cydonia versus Flowering Quince, Chaenomeles — University of Missouri IPM'
    resource: 'https://ipm.missouri.edu/MEG/2018/9/quince/'
  - id: pmc-10812678
    title: 'Kostecka-Gugala (2024): Quinces (Cydonia oblonga, Chaenomeles sp., and Pseudocydonia sinensis)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10812678/'
  - id: intechopen-chaenomeles
    title: "Urbanaviciute & Viskelis: Biochemical Composition of Japanese Quince Cultivars 'Rasa', 'Darius', and 'Rondo'"
    resource: 'https://api.intechopen.com/chapter/pdf-download/80539.pdf'
  - id: ftb-2025
    title: 'Seglina et al. (2025): Quality Indices in Japanese Quince Juice and Concentrate (Food Technol. Biotechnol. 63:437-448)'
    resource: 'https://ftb.com.hr/images/pdfarticles/2025/October-December/FTB-63-437.pdf'
  - id: ejfa-2021
    title: "Byczkiewicz et al. (2021): Bioactive Phytochemicals in 'Cido' and Hybrid Chaenomeles Fruits (Emir. J. Food Agric. 33:293-302)"
    resource: 'https://ejfa.me/index.php/journal/article/download/2667/1453'
---

<a id="jq-taxonomy-separation"></a>Japanese quince (*Chaenomeles* spp., frequently called flowering quince or historically misnamed "japonica") comprises deciduous, typically spiny East Asian rosaceous shrubs—chiefly dwarf spreading *Chaenomeles japonica* (0.5–1 m tall), upright *C. speciosa* (2–3+ m tall), garden hybrid *C. x superba*, and upright *C. cathayensis*—botanically separate from the orchard [quince](./quince.md) tree (*Cydonia oblonga*) and Chinese tree quince (*Pseudocydonia sinensis*).[^usda-grin-chaenomeles][^mizzou-quince][^pmc-10812678][^rhs-quince] *Chaenomeles* flowers carry stamens arranged in **two rows** (vs. one row in *Cydonia*) along bare twigs before leaves unfold, yielding stem-hugging, smaller (usually <=50–100 g), intensely sour aromatic pomes rather than the larger solitary down-covered fruits of *Cydonia oblonga*.[^mizzou-quince][^pmc-10812678]

<a id="jq-cultivar-fruiting-groups"></a>Cultivar selection dictates whether a planting harvests culinary fruit or serves purely ornamental hedging: Baltic bred thornless *C. japonica* selections (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`) were selected for upright spineless stems and large uniform fruits, traditional spiny ornamentals (`'Rubra'`, `'Jet Trail'`, `'Toyo-Nishiki'`) carry hazardous thorns with variable fruit set, and modern ornamental `'Double Take'` cultivars (`'Scarlet Storm'`, `'Orange Storm'`, `'Pink Storm'`) are sterile double-flowered selections bred intentionally to set zero fruit.[^rhs-cido][^intechopen-chaenomeles][^mizzou-quince][^ncsu-cspeciosa] <a id="jq-cross-pollination-rule"></a>Because fruiting *C. japonica* is strongly cross-pollinated, plant at least **three genetically distinct cultivars** together for reliable yields.[^intechopen-chaenomeles]

<a id="jq-old-wood-postbloom-pruning"></a>Flowers form on previous season old wood (RHS Pruning Group 2 freestanding; Group 13 wall-trained), so prune lightly straight after spring bloom and remove unwanted root suckers rather than cutting dormant winter wood.[^rhs-pruning][^ncsu-cjaponica][^ncsu-cspeciosa] <a id="jq-cooked-only-acidity"></a>At harvest, the yellow aromatic pomes are rock-hard and extremely acidic (juice pH 2.4–2.9, 2.6–5.6% organic acids, high pectin, 45–92 mg/100 g vitamin C), unsuitable for biting raw and valued specifically for cooked jellies, jams, marmalades, syrups, candied slices, and natural lemon-substitute acidifying juice.[^ejfa-2021][^ftb-2025][^ncsu-chaenomeles] <a id="jq-seed-amygdalin-thorns"></a>Core and discard the 50–80 seeds before processing because raw *C. japonica* seeds contain cyanogenic glycosides (0.3–0.7 mg HCN/g seed), and wear heavy gloves when handling thorny shrubs.[^pmc-10812678][^rhs-cido][^ejfa-2021]

## Lifecycle procedures

- [Establish and prune Japanese quince](../procedures/establish-japanese-quince.md): full sun, acid-to-neutral pH against high-pH chlorosis, 3-cultivar layout, Group 2/13 post-bloom pruning, sucker control, and disease diagnostics.
- [Harvest and process Japanese quince](../procedures/harvest-japanese-quince.md): late-summer/autumn yellow-skin & dark-seed maturity cues, cold storage, and high-pectin cooked processing + seed safety.
- [Japanese quince research synthesis](../sources/japanese-quince-research.md): Baltic orchard, RHS, University extension, and phytochemical safety literature.

## Quick reference

| Dimension | Practical summary |
| --- | --- |
| Material & cultivars | Shrub genus *Chaenomeles* (NOT tree quince *Cydonia oblonga*). Fruit crops: thornless Baltic *C. japonica* `'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`. Ornamentals with thorny stems & sparse fruit: `'Toyo-Nishiki'`, `'Jet Trail'`, `'Rubra'`. Fruitless ornamentals: `'Double Take'` series.[^intechopen-chaenomeles][^rhs-cido][^mizzou-quince] |
| Site, soil & pH | Full sun (>=6 hr) for heaviest flower and fruit set; tolerates loam, sand, clay, and drought once established; **prefers acid to neutral soil**—high-pH / alkaline soils trigger iron chlorosis in *C. speciosa*. Hardy roughly USDA Zones 4–9 depending on species.[^ncsu-chaenomeles][^ncsu-cspeciosa][^ncsu-cjaponica] |
| Planting & layout | Clonal rooted cuttings, layers, or grafted plants (avoid seedling orchards due to extreme variation); plant **>=3 distinct compatible cultivars** together to ensure cross-pollination; allow 3–6 ft spread for *C. japonica* (6–10+ ft for vigorous *C. speciosa*).[^intechopen-chaenomeles][^ncsu-cjaponica][^ncsu-cspeciosa] |
| Training & pruning | Prune **immediately after spring bloom** (RHS Group 2 freestanding / Group 13 wall-trained spurs); never prune dormant winter wood if fruit is desired; remove 1-in-5 oldest basal canes cleanly to thin congestion and curb spreading root suckers.[^rhs-pruning][^ncsu-cjaponica][^ncsu-cspeciosa] |
| Diagnostics & investigate | **Yellow interveinal leaves:** alkaline/high-pH iron chlorosis (common in *C. speciosa*).[^ncsu-cspeciosa] **Zero flowers after pruning:** pruned in late summer/winter instead of immediately post-bloom.[^rhs-pruning] **Zero fruit despite heavy bloom:** planted single clone without cross-pollinizer or sterile double-flowered cultivar.[^intechopen-chaenomeles][^mizzou-quince] **Blackened tips or wet-year leaf drop:** fire blight, apple scab, or fungal leaf spot.[^ncsu-chaenomeles][^ncsu-cjaponica] |
| Harvest & postharvest | Pick in late August–October when skins turn full yellow and seeds inside cut test fruit turn dark brown (50 g *C. japonica* to >100 g hybrids); store fresh at **1 °C and 85% RH** or freeze at **-18 °C** until juicing/cooking.[^ftb-2025][^intechopen-chaenomeles][^ejfa-2021] |
| Culinary & safety | **Inedible/unpalatable raw** due to extreme hardness and sourness (pH 2.4–2.9); slice/core out **all 50–80 seeds** (contain cyanogenic glycosides / 0.3–0.7 mg HCN/g seed) before cooking into jelly, jam, paste, syrup, or lemon-substitute acidifier juice. Wear thick gloves around thorny branches.[^ejfa-2021][^pmc-10812678][^ftb-2025] |
| Sources & gaps | Strong Baltic horticultural chemistry (`intechopen`, `ftb`, `ejfa`), RHS, and US Extension (NC State, Mizzou) backing. Open gaps: North American orchard spacing/yield trials for Baltic thornless cultivars and pollination-compatibility matrices across hybrids.[^intechopen-chaenomeles][^ftb-2025] |

[^usda-grin-chaenomeles]: USDA-ARS GRIN-Global. Chaenomeles japonica Taxon Profile. https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10007
[^rhs-cjaponica]: Royal Horticultural Society. Chaenomeles japonica plant details. https://www.rhs.org.uk/plants/3461/chaenomeles-japonica/details
[^rhs-cido]: Royal Horticultural Society. Chaenomeles japonica 'Cido' plant details. https://www.rhs.org.uk/plants/205680/chaenomeles-japonica-cido/details
[^rhs-quince]: Royal Horticultural Society. How to grow quinces. https://www.rhs.org.uk/fruit/quince/grow-your-own
[^rhs-pruning]: Royal Horticultural Society. RHS Pruning Groups 1-13. https://www.rhs.org.uk/pruning/rhs-pruning-groups
[^ncsu-chaenomeles]: NC State Extension Gardener Plant Toolbox. Chaenomeles genus profile. https://plants.ces.ncsu.edu/plants/chaenomeles/
[^ncsu-cspeciosa]: NC State Extension Gardener Plant Toolbox. Chaenomeles speciosa. https://plants.ces.ncsu.edu/plants/chaenomeles-speciosa/
[^ncsu-cjaponica]: NC State Extension Gardener Plant Toolbox. Chaenomeles japonica. https://plants.ces.ncsu.edu/plants/chaenomeles-japonica/
[^mizzou-quince]: Warmund, M. (2018). Common Quince, Cydonia versus Flowering Quince, Chaenomeles. University of Missouri IPM. https://ipm.missouri.edu/MEG/2018/9/quince/
[^pmc-10812678]: Kostecka-Gugala, A. (2024). Quinces (Cydonia oblonga, Chaenomeles sp., and Pseudocydonia sinensis) as Medicinal Fruits. PMC10812678. https://pmc.ncbi.nlm.nih.gov/articles/PMC10812678/
[^intechopen-chaenomeles]: Urbanaviciute, I. & Viskelis, P. Biochemical Composition of Japanese Quince (Chaenomeles japonica). IntechOpen. https://api.intechopen.com/chapter/pdf-download/80539.pdf
[^ftb-2025]: Seglina, D. et al. (2025). Quality Indices in Japanese Quince Juice and Concentrate. Food Technol. Biotechnol. 63(4):437-448. https://ftb.com.hr/images/pdfarticles/2025/October-December/FTB-63-437.pdf
[^ejfa-2021]: Byczkiewicz, S. et al. (2021). Bioactive phytochemicals in Chaenomeles fruits. Emir. J. Food Agric. 33(4):293-302. https://ejfa.me/index.php/journal/article/download/2667/1453
