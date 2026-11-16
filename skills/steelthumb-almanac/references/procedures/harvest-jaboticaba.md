---
type: Procedure
title: Harvest and handle jaboticaba
description: Rapid ripening cueing, bird/mammal cluster bagging, shallow vented clamshell packing, immediate cold-wash pre-cooling against 1–3 day fermentation, and tannin-safe preparation for Plinia cauliflora.
status: draft
tags:
- procedure
- harvest
- postharvest
- jaboticaba
- food-safety
sources:
- id: morton-jaboticaba
  title: 'Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/jaboticabas.html
- id: uf-hs1519
  title: 'Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)'
  resource: https://ask.ifas.ufl.edu/publication/HS1519/pdf
- id: uf-gs-jaboticaba
  title: 'UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/
- id: ctahr-fn36
  title: 'Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jaboticaba.md
  claims:
  - id: trunk-ripening-window
    kind: recommendation
    statement: 'Monitor trunk and scaffold clusters every 2–3 days starting 25–45 days after flowering and harvest within a few days once tough skins shift from green to glossy maroon-purple, purple-black, or cultivar-specific red/pale green.'
    applicability:
      conditions: 'Rapidly ripening non-uniform flushes across spring peak (February–May in FL) and off-season irrigated waves; vertebrate pests (birds, raccoons, squirrels) raid ripe clusters unless netted or paper-bagged.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Harvest and Use, p. 4
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Characteristics and Planting and Care
    - source_id: morton-jaboticaba
      relation: supports
      locator: Description and Pests and Diseases
    quantity:
      property: bloom_to_ripeness_days
      unit: d
      min: 25
      max: 45
  - id: clamshell-precooling
    kind: recommendation
    statement: 'Pack freshly picked berries immediately in the shade—no deeper than 2–3 layers inside vented blueberry-style clamshells—wash gently in cold water, and field pre-chill promptly to counter 1–3 day ambient fermentation and extend market life beyond 1 week.'
    applicability:
      conditions: 'Dry-refrigerated storage without field pre-cooling lasts ~3–4 days vs. >1 week when field pre-chilled and cold-washed.'
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Jaboticaba, p. 5
    - source_id: uf-hs1519
      relation: supports
      locator: Harvest and Use, p. 4
    - source_id: morton-jaboticaba
      relation: supports
      locator: Keeping Quality
    quantity:
      property: maximum_clamshell_pack_layers
      unit: count
      max: 3
      min: 2
  - id: seed-and-peel-prep
    kind: recommendation
    statement: 'When eating fresh, split the tough skin and discard the 1–5 seeds; when processing juice, jelly, jam, or wine, peel at least half (preferably most) of the fruits and freeze or process surplus immediately to avoid high skin tannin bitterness and anti-nutrient exposure.'
    applicability:
      conditions: 'Frequent heavy ingestion of unpeeled skins carries chronic tannin risks noted by Morton.'
    evidence:
    - source_id: morton-jaboticaba
      relation: supports
      locator: Food Uses and Toxicity
    - source_id: uf-hs1519
      relation: supports
      locator: Harvest and Use, p. 4
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Planting and Care
---

# Harvest and handle jaboticaba

Applies to [jaboticaba](../crops/jaboticaba.md) (*Plinia cauliflora* and allied *Plinia* cultivars).

## 1. Bird protection and color-change picking

<a id="trunk-ripening-window"></a>
Fruits swell quickly—typically 25–45 days after trunk flowers open (though up to 1–3 months in some cool-season conditions).[^uf-gs-jaboticaba][^uf-hs1519][^morton-jaboticaba]
- **Protect ripening clusters:** Exclude birds, squirrels, and nocturnal mammals with fine mesh netting around the trunk or folded paper sleeves tied over fruiting clusters.[^uf-hs1519][^morton-jaboticaba]
- **Pick within a short window:** Watch for full varietal color (glossy dark maroon-purple to black in `'Sabará'`/`'Paulista'`, bright scarlet in `'Red Hybrid'`/`'Escarlate'`, pale green in `'White'`/`'Branca'`) and harvest within a few days before overripe berries split, attract insects, or stain surfaces below.[^uf-hs1519][^uf-gs-jaboticaba][^morton-jaboticaba]

## 2. Immediate shade packing and cold-chain pre-cooling

<a id="clamshell-precooling"></a>
Jaboticabas have one of the shortest ambient shelf lives of any tree fruit: pulp **ferments and spoils in 1–3 days at room temperature**, and dry refrigeration alone preserves quality only 3–4 days.[^uf-gs-jaboticaba][^uf-hs1519][^morton-jaboticaba]
- Pick gently into shaded buckets—avoid crushing under deep bulk loads (even tougher-skinned `'Paulista'` splits once ripe if piled deep).[^morton-jaboticaba][^ctahr-fn36]
- Rinse in clean cold water, drain, and field-pack in **2–3 layers inside vented clamshell containers** (such as blueberry punnets).[^ctahr-fn36][^uf-hs1519]
- Place clamshells straight into field coolers: UH-CTAHR reports immediate cold-water washing and field pre-chilling add **more than one week** to fresh postharvest life.[^ctahr-fn36]

## 3. Freezing, peeling, and seed disposal

<a id="seed-and-peel-prep"></a>
If fresh demand lags within 48 hours of harvest, freeze clean dry berries whole, dehydrate, or process immediately into juice, jam (adding pectin), or wine.[^uf-gs-jaboticaba][^uf-hs1519][^morton-jaboticaba]
- **Out-of-hand eating:** Pinch between thumb and forefinger to pop the sweet white pulp into the mouth and discard the 1–5 seeds plus tough hull.[^morton-jaboticaba]
- **Processing tannin rule:** Remove the astringent, high-tannin skins from at least half—and ideally most—of the fruits before making juice, wine, or preserves, and discourage routine bulk chewing of raw peels.[^morton-jaboticaba]

[^morton-jaboticaba]: [Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/jaboticabas.html).
[^uf-hs1519]: [Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)](https://ask.ifas.ufl.edu/publication/HS1519/pdf).
[^uf-gs-jaboticaba]: [UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)](https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/).
[^ctahr-fn36]: [Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and Longer Postharvest Life, UH-CTAHR F_N-36, July 2014](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
