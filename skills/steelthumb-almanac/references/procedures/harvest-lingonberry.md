---
type: Procedure
title: 'Harvest, diagnose, and store lingonberries'
description: 'Separate summer and autumn flushes cleanly, comb at light-to-dark red color, distinguish salt/nitrogen dieback from Phytophthora and Phomopsis columnaris twig blight, and refrigerate or IQF freeze.'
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
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: flush-separation-ripeness
    kind: recommendation
    statement: 'Harvest berries by hand or with lowbush blueberry/dryland cranberry rakes when light red to dark red rather than unripe green-bitter; clear summer-crop berries before fall so overripe summer fruit never spoils the October fresh-pack batch.'
    applicability:
      conditions: Twice-bearing cultivars; commercial standardized Brix maturity thresholds remain under study (trial cultivars ranged 10.2 to 13.9 Brix in Oregon).
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 6, 10 (Harvesting, Soluble solids)'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Harvesting fruit'
  - id: benzoic-acid-storage
    kind: recommendation
    statement: 'De-stem fresh-pack berries cleanly, refrigerate immediately at 32 to 45 degrees F (0 to 7 degrees C) for up to 3 to 5 weeks (light-red sound berries darken further in cold storage, whereas overripe berries must be processed at once), or IQF freeze for long-term jam, juice, and puree use.'
    quantity:
      property: fresh_storage_days_max
      min: 21
      max: 35
      unit: day
    applicability:
      conditions: Natural high benzoic acid and roughly 30 percent lower water content than cranberry extend chilled fresh shelf life and concentrate juice.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 10-11 (Postharvest and Marketing)'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Storage and processing'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Fresh fruit handling'
  - id: investigate
    kind: recommendation
    statement: 'When lingonberry foliage turns brown or black and shoots die back, do not apply extra nitrogen: check applied N history (>60 lb N/A or late summer feeding), irrigation water Cl/Na/Ca and drought-salt concentration alongside drainage wetness, because fertilizer/salt toxicity mimics Phytophthora root rot, and submit symptomatic twigs/berries ("sunburned" soft drop vs. black/ripe rots) to a diagnostic lab because Allantophomopsis, Phomopsis columnaris, Coleophoma, and Rhizoctonia symptoms overlap visually.'
    applicability:
      conditions: Diagnostic triage; also exclude vertebrate mole/vole root tunneling and keep birds netted particularly during the autumn crop.
    evidence:
    - source_id: osu-pnw583
      relation: supports
      locator: 'PNW 583-E, pp. 8-10 (Fertility, Diseases, Vertebrate pests)'
    - source_id: mofga-lingonberry
      relation: supports
      locator: 'Fertilizer dieback and Phytophthora'
    - source_id: umass-lingonberry
      relation: supports
      locator: 'Maintenance'
  relations:
  - predicate: applies_to
    target: /crops/lingonberry.md
---

# Harvest, diagnose, and store lingonberries

Follow this procedure to pick clean fresh-keeping flushes, diagnose leaf/twig dieback accurately, and store [lingonberry](../crops/lingonberry.md) harvests.

## Ripeness, raking, and keeping two flushes separate

<a id="flush-separation-ripeness"></a>
Harvest berries by hand or gently with a lowbush blueberry or dryland cranberry hand rake when fruit turns light red to dark red, avoiding greenish-white fruit that tastes bitter.[^osu-pnw583][^mofga-lingonberry] On twice-bearing European cultivars, strip remaining summer-flush berries completely before autumn ripening: late-hanging summer berries left on the bush turn overripe and spoil the October storage lot if raked together.[^osu-pnw583] Named cultivars ranged from 10.2 to 13.9 °Brix in Oregon trials (`Erntesegen` highest, `Erntekrone` lowest), though formal harvest Brix cutoffs are not yet standardized.[^osu-pnw583]

## De-stemming, cold storage, and freezing

<a id="benzoic-acid-storage"></a>
Remove leaves and flower stems with a blower/winnow or blueberry stemmer before packing fresh berries.[^osu-pnw583][^mofga-lingonberry] Because lingonberries contain abundant natural benzoic acid and roughly 30% less water than cranberries, clean unbruised fruit stored promptly at 32 to 45°F (0 to 7°C) keeps 3 to 5 weeks fresh (roughly 3 weeks in home refrigerators), during which light-red sound fruit continues coloring to dark red.[^osu-pnw583][^mofga-lingonberry][^umass-lingonberry] Process overripe fruit immediately or individually quick freeze (IQF) sound berries for multi-month sauce, jam, dried, and juice storage.[^osu-pnw583]

## Diagnostics and field investigation

<a id="investigate"></a>
Browning foliage and dying shoots on lingonberry beds have overlapping field appearances that require structured checks before acting:

- **Fertilizer/salt toxicity vs. *Phytophthora* root rot:** Leaves browning or blackening shortly after feeding (>60 lb N/A or chloride-containing fertilizer), late-season soft growth, or hot dry soil intervals points to salt/nitrogen burn (`Koralle` and `Red Pearl` are especially sensitive), whereas poorly drained pockets with saturated soil indicate *Phytophthora citricola* / *P. cinnamomi* root rot.[^osu-pnw583][^mofga-lingonberry] Never dump additional nitrogen onto browning plants.
- **Overlapping twig blights & fruit rots requiring lab confirmation:** *Phomopsis columnaris* twig dieback produces soft light-brown "sunburned" berries and premature fruit drop, *Allantophomopsis lycopodina* causes black rot, *Coleophoma empetri* causes ripe rot, and *Rhizoctonia* blights twigs; send symptomatic wood and fruit to an extension pathology lab rather than guessing a fungicide.[^osu-pnw583] Note that lingonberry tested positive experimentally for *Phytophthora ramorum* (sudden oak death) even though field nursery detections have not been reported, so start strictly with clean certified stock.[^osu-pnw583]
- **Soil/root & bird checks:** Inspect beneath wilted patches for mole tunnels drying shallow roots, mow grass alleys short to suppress harvest-time voles/mice, and deploy netting especially before the October crop when competing summer blackberry/blueberry food sources are gone.[^osu-pnw583]

[^osu-pnw583]: [Oregon State University Extension PNW 583-E — Lingonberry Production Guide for the Pacific Northwest](https://extension.oregonstate.edu/sites/extd8/files/documents/pnw583.pdf).
[^umass-lingonberry]: [UMass CAFE — Lingonberry: An Attractive Landscape Plant and a Unique Small Fruit](https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/lingonberry-attractive-landscape-plant-unique-small-fruit).
[^mofga-lingonberry]: [MOFGA — Grow Your Own Lingonberries](https://www.mofga.org/resources/fruit/lingonberries/).
