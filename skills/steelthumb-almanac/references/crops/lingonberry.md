---
type: Crop
title: 'Lingonberry (Vaccinium vitis-idaea)'
description: 'Evergreen rhizomatous Ericaceae groundcover shrub grown in well-drained acidic organic soils; contrasts single-bloom North American plants with twice-bearing European cultivars requiring pollinizer pairing.'
status: draft
sources:
- id: osu-pnw583
  title: 'Oregon State University Extension PNW 583-E — Lingonberry Production Guide for the Pacific Northwest'
  resource: https://extension.oregonstate.edu/sites/extd8/files/documents/pnw583.pdf
- id: umass-lingonberry
  title: 'UMass CAFE — Lingonberry: An Attractive Landscape Plant and a Unique Small Fruit'
  resource: https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/lingonberry-attractive-landscape-plant-unique-small-fruit
- id: mofga-lingonberry
  title: 'MOFGA — Grow Your Own Lingonberries'
  resource: https://www.mofga.org/resources/fruit/lingonberries/
- id: plos-lingonberry
  title: 'Parkinson & Mulder 2020 (PLOS ONE) — Patterns of pollen and resource limitation of fruit production in Vaccinium uliginosum and V. vitis-idaea'
  resource: https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0224056&type=printable
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-two-types
    kind: descriptive
    statement: 'Lingonberry (Vaccinium vitis-idaea, Ericaceae) comprises the short wild North American type (var. minus, under 7 inches tall, blooming once in spring) and taller cultivated European types (often listed as var. majus, 2 to 16 inches tall) that spread by rhizomes and produce two bloom flushes on 1-year branch tips.'
    applicability:
      conditions: Temperate and cool boreal-maritime cultivation; excludes warm alkaline garden soils without bed modification.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 1-3 (Types and Bloom)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Lingonberry types and bloom'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Native vs. European cultivated lingonberries'
  - id: acid-salt-intolerance
    kind: recommendation
    statement: 'Maintain well-drained organic-rich acidic soil between pH 4.3 and 5.5 in Pacific Northwest commercial beds (pH near 5.0, always below 5.8 in New England guidance) and avoid chloride-containing fertilizers, high calcium, and dry soil spikes because lingonberries are acutely salt-sensitive.'
    quantity:
      property: soil_ph
      min: 4.3
      max: 5.5
      unit: pH
    applicability:
      conditions: Acidic ericaceous beds; unlike neutral-tolerant Rosaceae shrubs, high pH or drying salts cause foliar burn and decline.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 6-9 (Cultural management, Fertility, Irrigation)'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Soil pH and organic matter'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Site and Soil'
  - id: cross-pollination-gain
    kind: recommendation
    statement: 'Although lingonberries set some self-pollinated fruit, plant 10 percent pollinizer cultivars (such as Red Pearl or Sussi) flowering across both spring and summer flushes to raise fruit set, berry size, and earlier ripening with bee and fly vectors.'
    quantity:
      property: pollinizer_field_share
      value: 10
      unit: '%'
    applicability:
      conditions: Open sunny plantings accessible to bees, bumblebees, and flies; field data confirm wild V. vitis-idaea frequently suffers pollen limitation (only 40 percent well-pollinated flowers across Alaskan boreal sites).
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, p. 3 (Pollination)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Planting and Culture'
    - source_id: plos-lingonberry
      relation: supports
      locator: 'Introduction and Results (Pollen loads and berry production)'
  - id: seasonal-flush-split
    kind: descriptive
    statement: 'European cultivars generally flower in March-to-April (July to mid-August summer flush) and July-to-August (October autumn flush), where spring blossoms are frost-sensitive above 28 degrees F (-2 degrees C) and autumn berries are usually higher quality, except Erntesegen, Koralle, Linnea, and Sanna produce larger berries in summer and short-season northern beds may ripen only one flush.'
    applicability:
      conditions: Double-bearing European selections versus single-crop cold northern sites.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 3-6 (Bloom, Summer vs. Fall berry weight)'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Spring vs. autumn crops'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Northern single- vs. double-crop harvest'
  - id: lookalike-kinnikinnick
    kind: descriptive
    statement: 'Distinguish wild or naturalized lingonberry from lookalike kinnikinnick (Arctostaphylos uva-ursi): lingonberry leaves have slightly longer blades with a distinct tiny notch at the leaf tip and 7 to 11 mm bright-red juicy berries, whereas kinnikinnick has un-notched rounded leaf tips and 5 to 8 mm red fruit.'
    applicability:
      conditions: Pacific Northwest and boreal wild foraging or groundcover verification.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, p. 2 (Figure 4 comparison)'
---

# Lingonberry (*Vaccinium vitis-idaea*)

<a id="identity-two-types"></a>
Lingonberry (*Vaccinium vitis-idaea*, Ericaceae; also called cowberry or foxberry) comprises the short wild North American type (`var. minus`, under 7 in tall, blooming once in spring) and taller cultivated European types (often listed as `var. majus`, 2 to 16 in tall) that spread slowly by underground rhizomes and produce two bloom flushes on 1-year branch tips.[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry]

<a id="acid-salt-intolerance"></a>
Like cranberry and unlike broadleaf-tolerant Rosaceae berry shrubs (*Aronia*, *Amelanchier*), lingonberry requires well-drained organic-rich acidic soil between pH 4.3 and 5.5 in Pacific Northwest commercial guidance (near pH 5.0 and always below 5.8 in New England), and shows extreme sensitivity to chloride fertilizers, sodium, high calcium, and dry soil spikes that concentrate root-zone salts.[^osu-pnw583][^mofga-lingonberry][^umass-lingonberry]

<a id="cross-pollination-gain"></a>
Although flowers are self-fertile, plant 10% pollinizer cultivars (such as `Red Pearl` or `Sussi`) overlapping both bloom periods so bees, bumblebees, and flies deliver cross-pollen that improves yield, berry size, and earlier ripening.[^osu-pnw583][^umass-lingonberry] Field ecological measurements across Interior Alaska underscore this dependency: only 40% of wild *V. vitis-idaea* flowers achieved adequate pollen loads across boreal habitats, directly limiting berry set especially in lowland sites.[^plos-lingonberry]

<a id="seasonal-flush-split"></a>
European cultivars flower in March–April (summer flush July to mid-August) and July–August (autumn flush October).[^osu-pnw583][^umass-lingonberry] Spring blossoms are damaged even at 28°F (-2°C), making the cool-ripening autumn flush usually higher in quality and volume—except `Erntesegen`, `Koralle`, `Linnea`, and `Sanna` yield heavier individual summer berries in Oregon trials, and cold northern areas may finish only one crop.[^osu-pnw583][^umass-lingonberry][^mofga-lingonberry]

<a id="lookalike-kinnikinnick"></a>
When identifying groundcover mats, separate lingonberry from wild kinnikinnick (*Arctostaphylos uva-ursi*): lingonberry blades show a distinct tiny notch at the leaf tip and produce 7 to 11 mm tart juicy bright-red berries, whereas kinnikinnick leaves end in smooth un-notched rounded tips and carry 5 to 8 mm red fruits.[^osu-pnw583]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Choose twice-bearing European potted/tissue-cultured stock (`Koralle`, `Erntesegen`, `Sanna`, `Linnea`, `Splendor`) paired with 10% pollinizer cultivars (`Red Pearl`, `Sussi`) rather than seedlings; see [Establish and maintain lingonberries](../procedures/establish-lingonberry.md) |
| Site / Soil / pH | Full sun (light partial shade slows yield), raised beds 4–8 in if drainage is marginal, 2–6% organic matter in top 3–6 in, acidic pH 4.3–5.5 (near 5.0 ideal; test irrigation water for Cl/Na/Ca) in [Establish and maintain lingonberries](../procedures/establish-lingonberry.md) |
| Spacing & Mulch | PNW raised rows: 8–18 in in-row on 24–36 in centers with 4–6 in organic mulch; New England beds: 12–18 in in-row by 3–4 ft rows with 2–3+ in untreated sawdust/peat mulch; see [Establish and maintain lingonberries](../procedures/establish-lingonberry.md) |
| Fertility & Pruning | Use chloride-free ammonium-N (20–40 lb N/A Yr 1–5; never >60 lb N/A); wait 4–5 yr before alternating dormant 2–3 in strip mowing every 3–6 yr in [Establish and maintain lingonberries](../procedures/establish-lingonberry.md) |
| Diagnostics / Investigate | Excess N (>60 lb/A) or drying salt stress causes brown/black foliar dieback indistinguishable visually from *Phytophthora* root rot, and *Phomopsis columnaris* ("sunburned" soft drop) overlaps with black/ripe fruit rots—audit fertility, water salinity, drainage, and submit lab samples in [Harvest and diagnose lingonberries](../procedures/harvest-lingonberry.md) |
| Harvest & Storage | Never mix stale summer berries into autumn pick; rake gently at light-to-dark red color (`~30%` less water than cranberry + natural benzoic acid -> 3–5 wk cold storage at 32–45°F or months frozen IQF) in [Harvest and diagnose lingonberries](../procedures/harvest-lingonberry.md) |
| Lookalikes & Cautions | Verify notched leaf tip vs. kinnikinnick (*Arctostaphylos uva-ursi*); note lab susceptibility to sudden oak death (*Phytophthora ramorum*) without field detections in PNW stock; guard bare groundcover against freezing wind below 10°F (-12°C) |
| Sources & Gaps | [Source inspection](../sources/lingonberry-research.md) reconciles Pacific Northwest vs. New England bed spacing, summer vs. fall cultivar weights, and missing Brix harvest-threshold standardization |

No supplied firsthand garden report is attached to this draft profile.

[^osu-pnw583]: [Oregon State University Extension PNW 583-E — Lingonberry Production Guide for the Pacific Northwest](https://extension.oregonstate.edu/sites/extd8/files/documents/pnw583.pdf).
[^umass-lingonberry]: [UMass CAFE — Lingonberry: An Attractive Landscape Plant and a Unique Small Fruit](https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/lingonberry-attractive-landscape-plant-unique-small-fruit).
[^mofga-lingonberry]: [MOFGA — Grow Your Own Lingonberries](https://www.mofga.org/resources/fruit/lingonberries/).
[^plos-lingonberry]: [Parkinson & Mulder 2020 (PLOS ONE) — Patterns of pollen and resource limitation of fruit production in Vaccinium uliginosum and V. vitis-idaea](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0224056&type=printable).
