---
type: Procedure
title: 'Harvest, Store, and Cook Japanese Quince (Chaenomeles spp.)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/japanese-quince.md
  claims:
    - id: hrv-jq-ripeness-seed-skin
      kind: recommendation
      statement: >-
        Harvest Chaenomeles pomes once firm skins shift fully from green to aromatic golden-yellow
        (typically late August to October depending on latitude and cultivar) and sliced sample
        fruits show dark brown mature seeds rather than immature white seeds.
      evidence:
        - source_id: ftb-2025
          relation: supports
        - source_id: intechopen-chaenomeles
          relation: supports
        - source_id: ncsu-cjaponica
          relation: supports
    - id: hrv-jq-cold-store-freeze
      kind: recommendation
      statement: >-
        Hold firm intact Japanese quince pomes in cold storage at 1 C and 85% relative humidity
        for up to several months with minimal biochemical loss, or wash, dry, and freeze whole
        fruits at -18 C prior to pressing juice or cooking.
      quantity:
        property: cold_storage_temperature
        unit: degC
        value: 1
      evidence:
        - source_id: intechopen-chaenomeles
          relation: supports
        - source_id: ftb-2025
          relation: supports
        - source_id: ejfa-2021
          relation: supports
    - id: hrv-jq-high-acid-pectin-cooking
      kind: recommendation
      statement: >-
        Process hard, intensely sour Chaenomeles fruits exclusively through cooking, juicing,
        drying, or sugar curing—such as jellies, jams, marmalades, syrups, candied slices,
        or concentrated acidifying juice (45 to 92 mg/100 g vitamin C; 2.6 to 5.6% organic acids)
        replacing lemon juice—rather than serving raw.
      evidence:
        - source_id: ftb-2025
          relation: supports
        - source_id: ejfa-2021
          relation: supports
        - source_id: pmc-10812678
          relation: supports
        - source_id: ncsu-chaenomeles
          relation: supports
    - id: hrv-jq-deseed-amygdalin-safety
      kind: recommendation
      statement: >-
        Core out and discard the seed chamber (50 to 80 brown seeds per fruit) before grinding,
        pureeing, or prolonged extraction, because raw C. japonica seeds contain cyanogenic
        amygdalin (0.3 to 0.7 mg HCN/g seed) capable of releasing hazardous hydrogen cyanide if
        macerated or ingested unpretreated.
      evidence:
        - source_id: pmc-10812678
          relation: supports
        - source_id: ejfa-2021
          relation: supports
        - source_id: rhs-cido
          relation: qualifies
          note: RHS directs handlers of Chaenomeles fruits to toxicity precautions despite safe jam/jelly culinary history.
sources:
  - id: rhs-cido
    title: "Chaenomeles japonica 'Cido' — Royal Horticultural Society"
    resource: 'https://www.rhs.org.uk/plants/205680/chaenomeles-japonica-cido/details'
  - id: ncsu-chaenomeles
    title: 'Chaenomeles — NC State Extension Gardener Plant Toolbox'
    resource: 'https://plants.ces.ncsu.edu/plants/chaenomeles/'
  - id: ncsu-cjaponica
    title: 'Chaenomeles japonica — NC State Extension Gardener Plant Toolbox'
    resource: 'https://plants.ces.ncsu.edu/plants/chaenomeles-japonica/'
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

Harvesting and kitchen processing of [Japanese quince](../crops/japanese-quince.md) (*Chaenomeles* spp.) center on full aromatic skin-and-seed maturity, safe deseeding, and harnessing extreme natural malic acidity and soluble pectin for cooked preserves or acidifying juice.

## Step 1: Harvest at yellow skin and dark-brown seed stage

<a id="hrv-jq-ripeness-seed-skin"></a>Pick pomes in late summer through autumn (late August to mid-September in Baltic trials; autumn in UK/North America) once two visual checks align:
- **Skin and aroma:** Firm skins shift completely from dull green to bright fragrant yellow (sometimes with a red blush or waxy-sticky cuticle).[^ftb-2025][^ejfa-2021][^ncsu-cjaponica]
- **Seed test:** Cut one fruit open cleanly—**dark brown seeds** signal physiological maturity (LatHort ripeness stage 5), whereas white seeds indicate underripe, lower-aroma fruit.[^ftb-2025]
- **Glove protection:** On spiny ornamental bushes rather than thornless cultivars (`'Cido'`, `'Rasa'`, `'Darius'`, `'Rondo'`), wear puncture-resistant gloves when reaching inside branches.[^intechopen-chaenomeles][^ncsu-chaenomeles]

## Step 2: Store firm or freeze whole before processing

<a id="hrv-jq-cold-store-freeze"></a>Despite thin skin, sound *Chaenomeles* fruits tolerate transport and chilling exceptionally well:
- **Cool fresh holding:** Store clean dry pomes at **1 °C and 85% RH** for several months before processing without major aroma or bioactive loss.[^intechopen-chaenomeles][^ejfa-2021]
- **Freezing whole:** Wash, dry, pack in airtight moisture-proof freezer bags, and freeze at **-18 °C**; thawing frozen whole fruit ruptures cell walls and dramatically increases juice yield upon pressing.[^ftb-2025]

## Step 3: Core out seeds safely (cyanogenic glycoside caution)

<a id="hrv-jq-deseed-amygdalin-safety"></a>Each small *Chaenomeles* pome carries a dense central chamber packed with **50 to 80 brown seeds**.[^ejfa-2021] Before grinding, blending, or boiling whole fruit pulp for direct consumption, halve or quarter pomes and **scoop/core out all seeds and papery carpel cores**: raw *C. japonica* seeds contain cyanogenic glycosides (amygdalin equivalent to **0.3 to 0.7 mg HCN/g seed**—comparable to apple seeds), making raw masticated or blended seeds potentially hazardous.[^pmc-10812678][^rhs-cido] Deseeded pulp contains only negligible trace amounts (`~18–39 ug/100 g` reported in Baltic analyses).[^ejfa-2021]

## Step 4: Cook high-acid, high-pectin preparations (never serve raw)

<a id="hrv-jq-high-acid-pectin-cooking"></a>With juice pH **2.4 to 2.9** and 2.6–5.6% organic acids (predominantly malic acid alongside high vitamin C of 45–92 mg/100 g), cut *Chaenomeles* flesh refuses enzymatic browning long after slicing, yet remains hard, puckering, and unpalatable raw:[^ejfa-2021][^ftb-2025][^pmc-10812678]
- **Natural lemon-substitute juice & concentrate:** Press thawed, deseeded halves (or treat strained cloudy juice gently or heat at 90 °C briefly to stabilize); the tart golden juice serves as a high-antioxidant, high-vitamin-C substitute for lemon juice in dressings, drinks, herbal teas, and sauces.[^ftb-2025][^ncsu-chaenomeles]
- **High-pectin jellies, jams, and fruit blends:** Simmer deseeded chopped fruit or clear extracted juice with sugar (typically blended 1:3 or 1:4 with milder low-pectin fruits such as pumpkin, pear, or sweet apple), leveraging natural fruit pectin to set jewel-bright jellies, marmalades, candied peel slices, and syrups.[^pmc-10812678][^ejfa-2021][^rhs-cido]

[^rhs-cido]: Royal Horticultural Society. Chaenomeles japonica 'Cido' plant details. https://www.rhs.org.uk/plants/205680/chaenomeles-japonica-cido/details
[^ncsu-chaenomeles]: NC State Extension Gardener Plant Toolbox. Chaenomeles genus profile. https://plants.ces.ncsu.edu/plants/chaenomeles/
[^ncsu-cjaponica]: NC State Extension Gardener Plant Toolbox. Chaenomeles japonica. https://plants.ces.ncsu.edu/plants/chaenomeles-japonica/
[^pmc-10812678]: Kostecka-Gugala, A. (2024). Quinces (Cydonia oblonga, Chaenomeles sp., and Pseudocydonia sinensis) as Medicinal Fruits. PMC10812678. https://pmc.ncbi.nlm.nih.gov/articles/PMC10812678/
[^intechopen-chaenomeles]: Urbanaviciute, I. & Viskelis, P. Biochemical Composition of Japanese Quince (Chaenomeles japonica). IntechOpen. https://api.intechopen.com/chapter/pdf-download/80539.pdf
[^ftb-2025]: Seglina, D. et al. (2025). Quality Indices in Japanese Quince Juice and Concentrate. Food Technol. Biotechnol. 63(4):437-448. https://ftb.com.hr/images/pdfarticles/2025/October-December/FTB-63-437.pdf
[^ejfa-2021]: Byczkiewicz, S. et al. (2021). Bioactive phytochemicals in Chaenomeles fruits. Emir. J. Food Agric. 33(4):293-302. https://ejfa.me/index.php/journal/article/download/2667/1453
