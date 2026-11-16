---
type: Procedure
title: 'Net, harvest, diagnose, and preserve saskatoon'
description: 'Protect ripening clusters with bird netting, pick cool dry morning pomes at dark purple-blue, distinguish Entomosporium, Microsphaeropsis, juniper rust, fire blight, witches broom, brown rot, and pear sawfly, and preserve safely.'
status: draft
sources:
- id: usu-serviceberry
  title: 'USU Extension — How to Grow Serviceberries in Your Garden'
  resource: https://extension.usu.edu/yardandgarden/research/serviceberry-in-the-garden
- id: psu-serviceberry
  title: 'Penn State Extension — Serviceberry in the Garden and in the Kitchen'
  resource: https://extension.psu.edu/serviceberry-in-the-garden-and-in-the-kitchen
- id: psu-amelanchier-diseases
  title: 'Penn State Extension — Amelanchier Diseases'
  resource: https://extension.psu.edu/amelanchier-diseases
- id: caes-leaf-spot
  title: 'CAES (Rose Hiskes) — Fungal Leaf Spot Diseases of Amelanchier'
  resource: https://portal.ct.gov/-/media/caes/fact-sheets/fungal-leaf-spot-diseases-of-amelanchier-caes.pdf?rev=4f0c625470604ac78ff2179ba2011ebe&hash=66D2E8259D85E4300AA8A3B57837BC21
- id: umn-serviceberry-diag
  title: 'UMN Extension — Serviceberry Spots or Blotches Diagnostics'
  resource: https://apps.extension.umn.edu/garden/diagnose/plant/deciduous/serviceberry/spotsorblotches.html
- id: uaf-serviceberry
  title: 'UAF Alaska Cooperative Extension — Serviceberries (FNH-00122)'
  resource: https://www.uaf.edu/ces/publications/database/food/serviceberries.php
- id: pmc-saskatoon
  title: 'Li et al. 2025/2026 (PMC13022111) — Saskatoon berry (Amelanchier alnifolia) review'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13022111/
- id: ars-monilinia
  title: 'USDA ARS Biocollections — Monilinia amelanchieris'
  resource: https://biocollections.ars.usda.gov/taxa/index.php?tid=198175
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bird-exclusion-morning-harvest
    kind: recommendation
    statement: 'Drape bird netting before berries darken because birds strip un-netted crops rapidly; hand-harvest in cool mornings once dew has dried when roughly two-thirds or more of the cluster turns deep reddish-purple to dark purple-blue, balancing firmer earlier tartness against sweeter but easily crushed full-ripe fruit.'
    applicability:
      conditions: Berries transition from white through red to dark purple-blue and continue ripening slightly after picking; Parkhill extends pick dates while Northline/Smoky concentrate maturity.
    evidence:
    - source_id: usu-serviceberry
      relation: supports
      locator: 'Problems / How to Harvest, Store, and Use Serviceberries'
    - source_id: psu-serviceberry
      relation: supports
      locator: Serviceberry in the Kitchen
    - source_id: pmc-saskatoon
      relation: supports
      locator: Introduction
  - id: investigate
    kind: recommendation
    statement: 'Separate overlapping saskatoon diseases cleanly by visual anatomy before pruning or spraying: identify Entomosporium leaf/berry spot (Entomosporium mespili: angular sunken tan-gray spots with dark margins starting lower canopy in ~70 degrees F springs, white 5-celled conidial tufts, and gray-spotted cracked berries) vs. Microsphaeropsis (black raised pycnidia ringed by green leaf halos) and rake-and-trash fallen leaves rather than composting; separate Juniper/Quince rust (Gymnosporangium clavipes swollen fruit with spiky white spore tubes and powdery orange spores) and Juniper broom rust (G. nidus-avis swollen yellow petioles/twigs) from Fire blight (Erwinia amylovora blackened shepherd-crook shoots with cloudy spring canker ooze pruned only in dry dormancy at least 4 inches below cankers with disinfested shears), Witches-broom black leaf underside coating (Apiosporina), Powdery mildew (Phyllactinia guttata felt-like white-gray patches), brown rot blossom/fruit blight (Monilinia amelanchieris), and Pear sawfly slimy upper-leaf grazing (Caliroa cerasi).'
    applicability:
      conditions: Dry arid summers slow Entomosporium compared with humid New England/Midwest springs; fire blight sanitation fails if cuts happen in wet active sap without blade sterilization.
    evidence:
    - source_id: caes-leaf-spot
      relation: supports
      locator: 'Entomosporium Leaf Spot / Microsphaeropsis Leaf Spot / Management'
    - source_id: umn-serviceberry-diag
      relation: supports
      locator: 'Quince rust / Pear sawfly / Juniper broom rust / Powdery mildew'
    - source_id: psu-amelanchier-diseases
      relation: supports
      locator: 'Fire blight / Rust / Witches broom table'
    - source_id: usu-serviceberry
      relation: supports
      locator: Pests and Diseases
    - source_id: ars-monilinia
      relation: supports
      locator: 'Monilinia amelanchieris (Sclerotiniaceae)'
  - id: cleaning-chill-freeze-dry
    kind: recommendation
    statement: 'Clean picked fruit quickly by rolling berries down a slanted dry terry towel so chaff clings while sound fruit rolls clear, store unwashed/dry fresh berries refrigerated only 1 week (10 to 14 days commercial maximum at cool 4 degrees C before decay), freeze single-layer trays then bag airtight below 0 degrees F (-20 degrees C) up to 9 to 24 months with minimal polyphenol loss, or dehydrate around 140 degrees F after briefly blanching/cracking skins.'
    quantity:
      property: fresh_home_fridge_days
      value: 7
      unit: day
    applicability:
      conditions: Fresh moisture on chilled skins speeds mold; dry-chilling first preserves shelf life.
    evidence:
    - source_id: uaf-serviceberry
      relation: supports
      locator: 'How to Clean and Store / How to Freeze / How to Dry'
    - source_id: pmc-saskatoon
      relation: supports
      locator: 'Shelf-life extension techniques / Low-temperature storage'
    - source_id: usu-serviceberry
      relation: supports
      locator: 'How to Harvest, Store, and Use Serviceberries'
  - id: canning-extension-split
    kind: descriptive
    statement: 'Home-canning policy differs across US Extension publications: Penn State states no research-tested home-canning processes exist for serviceberries and directs home processors exclusively to freezer jam/jelly or frozen sauce, whereas University of Alaska Fairbanks FNH-00122 publishes acidified boiling-water-bath and pressure canning processes for juice, puree, syrup, and citrus-acidified jam.'
    applicability:
      conditions: Preserve regional regulatory guidance explicitly—never can low-acid berry purees outside a current tested local extension formula; freeze or mill out bitter seeds for sauces where local canning guidance is absent.
    evidence:
    - source_id: psu-serviceberry
      relation: supports
      locator: Serviceberry in the Kitchen
    - source_id: uaf-serviceberry
      relation: contradicts
      locator: 'Hot pack for juice / Puree / Serviceberry Jam'
  relations:
  - predicate: applies_to
    target: /crops/saskatoon.md
---

# Net, harvest, diagnose, and preserve saskatoon

Protect maturing [saskatoon](../crops/saskatoon.md) fruit from birds, harvest cool uniform berries, diagnose overlapping Rosaceae leaf/fruit disorders accurately, and reconcile regional canning rules.

## Bird exclusion and morning harvest cues

<a id="bird-exclusion-morning-harvest"></a>
Drape bird netting before berries darken because birds strip un-netted crops rapidly; hand-harvest in cool mornings once dew has dried when roughly two-thirds or more of the cluster turns deep reddish-purple to dark purple-blue, balancing firmer earlier tartness against sweeter but easily crushed full-ripe fruit.[^usu-serviceberry][^psu-serviceberry][^pmc-saskatoon]

## Diagnostics and field investigation

<a id="investigate"></a>
Separate overlapping saskatoon diseases cleanly by visual anatomy before pruning or spraying:

- ***Entomosporium* leaf & berry spot (*Entomosporium mespili*) vs. *Microsphaeropsis* vs. Pear sawfly:** Cool wet ~70°F springs initiate angular sunken tan-to-gray spots with darker borders starting on *lower* leaves, moving up to defoliate shrubs by late summer and disfigure fruit with gray cracked lesions (look for white 5-celled conidial tufts under hand lens).[^caes-leaf-spot][^usu-serviceberry] Distinct *Microsphaeropsis* spots leave surrounding blade tissue **green** studded with dark raised pycnidia.[^caes-leaf-spot] Both differ from slimy olive-green pear sawfly larvae (*Caliroa cerasi*) grazing only *upper* leaf surfaces.[^umn-serviceberry-diag] Rake and municipal-trash or burn diseased fallen leaf litter each autumn rather than home composting.[^caes-leaf-spot][^usu-serviceberry]
- **Juniper/Quince rust (*Gymnosporangium clavipes*, *G. nidus-avis*):** Look for swollen green fruit or yellow petiole/twig swellings erupting with **spiky white tubular fruiting structures** and bright orange powdery spores (usually traced to nearby eastern redcedar/*Juniperus* alternate hosts).[^umn-serviceberry-diag][^usu-serviceberry][^psu-amelanchier-diseases]
- **Fire blight (*Erwinia amylovora*):** Look for scorched dead blossoms clinging to blackened shoots curving into a **shepherd's crook** and sunken cankers oozing cloudy wet liquid in spring; wait for **dry dormancy** and cut **at least 4 inches (or more) below visible canker margins**, sterilizing blades between every single cut.[^psu-amelanchier-diseases][^usu-serviceberry]
- **Witches' broom (*Apiosporina*) vs. Powdery mildew (*Phyllactinia guttata*) vs. Brown rot (*Monilinia amelanchieris*):** *Apiosporina* forms tangled broom shoots with **black fungal coating on leaf undersides** (`Apiosporina` has no routine home chemical control), whereas *Phyllactinia* powdery mildew spreads **white-gray** felt across distorted leaves and blossoms in crowded shade.[^psu-amelanchier-diseases][^umn-serviceberry-diag] *Monilinia amelanchieris* causes spring blossom/fruit brown-rot shriveling distinct from dry orange-spiked rust.[^ars-monilinia]

## Cleaning, cold storage, freezing, and canning caution

<a id="cleaning-chill-freeze-dry"></a>
Clean picked fruit quickly by rolling berries down a slanted dry terry towel so chaff clings while sound fruit rolls clear, store unwashed/dry fresh berries refrigerated only 1 week (10 to 14 days commercial maximum at cool 4°C before decay),[^uaf-serviceberry][^pmc-saskatoon] freeze single-layer trays then bag airtight below 0°F (-20°C) up to 9 to 24 months with minimal polyphenol loss, or dehydrate around 140°F after briefly blanching/cracking skins.[^uaf-serviceberry][^pmc-saskatoon][^usu-serviceberry] Pass cooked fruit through a food mill if removing the small central seeds for smooth jams and sauces.[^psu-serviceberry]

<a id="canning-extension-split"></a>
Home-canning policy differs across US Extension publications: Penn State states no research-tested home-canning processes exist for serviceberries and directs home processors exclusively to freezer jam/jelly (following blueberry proportions) or frozen sauce,[^psu-serviceberry] whereas University of Alaska Fairbanks `FNH-00122` publishes acidified boiling-water-bath and pressure canning processes for juice (`5 min`), puree (`15 min BWB` or `8 min @ 5–6 lb pressure`), syrup (`5 min`), and lemon/orange-acidified jam (`15 min BWB`).[^uaf-serviceberry] Follow only tested, current regional extension formulas; when unverified locally, freeze cleanly instead of improvising water-bath canning.

[^usu-serviceberry]: [USU Extension — How to Grow Serviceberries in Your Garden](https://extension.usu.edu/yardandgarden/research/serviceberry-in-the-garden).
[^psu-serviceberry]: [Penn State Extension — Serviceberry in the Garden and in the Kitchen](https://extension.psu.edu/serviceberry-in-the-garden-and-in-the-kitchen).
[^psu-amelanchier-diseases]: [Penn State Extension — Amelanchier Diseases](https://extension.psu.edu/amelanchier-diseases).
[^caes-leaf-spot]: [CAES (Rose Hiskes) — Fungal Leaf Spot Diseases of Amelanchier](https://portal.ct.gov/-/media/caes/fact-sheets/fungal-leaf-spot-diseases-of-amelanchier-caes.pdf?rev=4f0c625470604ac78ff2179ba2011ebe&hash=66D2E8259D85E4300AA8A3B57837BC21).
[^umn-serviceberry-diag]: [UMN Extension — Serviceberry Spots or Blotches Diagnostics](https://apps.extension.umn.edu/garden/diagnose/plant/deciduous/serviceberry/spotsorblotches.html).
[^uaf-serviceberry]: [UAF Alaska Cooperative Extension — Serviceberries (FNH-00122)](https://www.uaf.edu/ces/publications/database/food/serviceberries.php).
[^pmc-saskatoon]: [Li et al. 2025/2026 (PMC13022111) — Saskatoon berry (Amelanchier alnifolia) review](https://pmc.ncbi.nlm.nih.gov/articles/PMC13022111/).
[^ars-monilinia]: [USDA ARS Biocollections — Monilinia amelanchieris](https://biocollections.ars.usda.gov/taxa/index.php?tid=198175).
