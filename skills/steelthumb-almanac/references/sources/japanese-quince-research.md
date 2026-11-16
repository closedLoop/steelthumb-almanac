---
type: Source
title: 'Japanese Quince (Chaenomeles spp.) Research Register'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: src-jq-cultivar-divergence
      kind: descriptive
      statement: >-
        Horticultural and Extension sources reflect a sharp divergence in Chaenomeles selection:
        North American ornamental breeding prioritizes sterile fruitless thornless cultivars
        ('Double Take' series), whereas Northern European and Baltic orchard breeding selects
        thornless cross-pollinated fruiting cultivars ('Cido', 'Rasa', 'Darius', 'Rondo').
      evidence:
        - source_id: mizzou-quince
          relation: supports
        - source_id: intechopen-chaenomeles
          relation: supports
        - source_id: rhs-cido
          relation: supports
    - id: src-jq-open-gaps
      kind: descriptive
      statement: >-
        Current primary evidence robustly resolves Chaenomeles vs Cydonia taxonomy, post-bloom
        old-wood pruning, organic acid/pectin juice chemistry, and seed amygdalin hazard, but
        lacks North American regional orchard yield trials for Baltic thornless cultivars and
        published interspecific cross-pollination compatibility tables.
      evidence:
        - source_id: intechopen-chaenomeles
          relation: supports
        - source_id: ftb-2025
          relation: supports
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

Source catalog backing [Japanese quince](../crops/japanese-quince.md) (*Chaenomeles* spp.), its [establishment and post-bloom pruning](../procedures/establish-japanese-quince.md), and [harvest and high-acid processing](../procedures/harvest-japanese-quince.md) procedures.

## Inspected primary sources

- **University of Missouri IPM** (M. Warmund, 2018) & **RHS Quince Guide**: Clarify floral stamen arrangement (2 rows vs. 1 row), shrub vs. single-stem tree architecture, and culinary distinction between *Chaenomeles*, *Cydonia oblonga*, and *Pseudocydonia sinensis*, plus sterile `'Double Take'` ornamentals.[^mizzou-quince][^rhs-quince]
- **NC State Extension Plant Toolbox** (`chaenomeles`, `chaenomeles-speciosa`, `chaenomeles-japonica`) & **RHS Profiles / Pruning Groups**: Specify hardiness (Zones 4–9), alkaline-soil iron chlorosis in *C. speciosa*, Group 2 freestanding and Group 13 wall-trained post-bloom old-wood pruning, sucker control, aphids/scale/scab/fire blight/leaf spot diagnostics, and Baltic `'Cido'` recognition.[^ncsu-chaenomeles][^ncsu-cspeciosa][^ncsu-cjaponica][^rhs-cjaponica][^rhs-cido][^rhs-pruning]
- **Kostecka-Gugala (2024, PMC10812678)**, **Urbanaviciute & Viskelis (IntechOpen)**, **Seglina et al. (2025, FTB)**, **Byczkiewicz et al. (2021, EJFA)**: Quantify Baltic thornless cultivars (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`), self-incompatibility requiring >=3 cultivars, LatHort yellow-skin/brown-seed ripeness scale, 1 °C / 85% RH storage and -18 °C freezing before pressing, pH 2.4–2.9 organic acid/vitamin C lemon-substitute juice, and **0.3–0.7 mg HCN/g seed amygdalin** toxicity risk requiring deseeding.[^pmc-10812678][^intechopen-chaenomeles][^ftb-2025][^ejfa-2021]
- **USDA-ARS GRIN-Global**: Botanical synonymy and native Japanese range of *C. japonica*.[^usda-grin-chaenomeles]

## Regional purpose split and gaps

- <a id="src-jq-cultivar-divergence"></a>US extension sources often focus on sterile ornamental landscape cultivars (`'Double Take'`), while Baltic horticulture manuals develop thornless *C. japonica* (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`) as dedicated high-acid food crops.[^mizzou-quince][^intechopen-chaenomeles][^rhs-cido]
- <a id="src-jq-open-gaps"></a>North American orchard yield data for Baltic fruiting selections and formal cross-pollination compatibility tables across hybrid *Chaenomeles* species remain unverified gaps.[^intechopen-chaenomeles][^ftb-2025]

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
