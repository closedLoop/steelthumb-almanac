---
type: Procedure
title: 'Harvest, Dry, and Handle Anise Hyssop Safely'
description: 'Collecting tender anise-scented leaves, edible florets, and baking seeds before stem lignification, plus shaded drying, botulism-safe storage, and estragole/methyleugenol moderation.'
status: draft
sources:
  - id: uw-anise-hyssop
    title: 'UW-Madison Horticulture Extension: Anise Hyssop, Agastache foeniculum'
    resource: https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/
  - id: ncsu-anise-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Agastache foeniculum'
    resource: https://plants.ces.ncsu.edu/plants/agastache-foeniculum/
  - id: pfaf-anise-hyssop
    title: 'Plants For A Future: Agastache foeniculum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: rhs-edible-flowers
    title: 'RHS Gardening: Edible Flowers Harvesting and Safety'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
  - id: pmc-alkenylbenzenes
    title: 'Alkenylbenzenes in Foods: Agastache foeniculum Essential Oil & Toxicology (PMC10255789)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10255789/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/anise-hyssop.md
  claims:
    - id: harvest-fresh-before-lignification
      kind: recommendation
      statement: 'Snip tender upper shoot tips and fresh leaves anytime for fresh teas and garnishes before main stems turn woody, and avoid non-food pesticide residues on edible florets.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Uses section (fresh leaves and flowers for tea and cooking)
        - source_id: pfaf-anise-hyssop
          relation: supports
          locator: Edible Uses section (leaves and flowers raw, cooked, and dried for tea)
        - source_id: rhs-edible-flowers
          relation: supports
          locator: Picking and safety guidance (clean pesticide-free plants, dry morning pick, insect shake/rinse)
    - id: drying-harvest-timing-difference
      kind: descriptive
      statement: 'Extension guides differ slightly on peak cutting stage for dried foliage: UW-Madison specifies cutting anise hyssop leaves just past full bloom when leaf oils peak, whereas general Purdue HO-28 herb guidance recommends cutting just before flowers open on a dry morning and never taking more than one-third of top growth mid-season.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Uses section (leaves to be dried harvested just past full bloom)
        - source_id: purdue-ho28
          relation: qualifies
          locator: Harvesting Perennial Herbs section (just before buds open, max 1/3 foliage removal)
    - id: shaded-air-drying-and-no-oil-storage
      kind: recommendation
      statement: 'Air-dry cut stems or flower spikes out of direct sun in a well-ventilated spot until leaves crackle, strip woody stems, and never pack fresh herbs into oil at room temperature due to Clostridium botulinum toxin risk.'
      evidence:
        - source_id: purdue-ho28
          relation: supports
          locator: Drying and Preserving Herbs section (shade ventilation, airtight dry storage, no unacidified fresh herb oils)
    - id: floret-and-seed-collection
      kind: recommendation
      statement: 'Pull individual lavender florets cleanly from unblemished pesticide-free spikes for garnish or salad use after shaking out pollinators, and enclose late-summer browning spikes in breathable paper bags to catch smooth oval seeds for baking.'
      evidence:
        - source_id: rhs-edible-flowers
          relation: supports
          locator: Harvesting flowers cleanly and removing insects/allergy warning
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Edible parts section (edible seeds for cookies, cakes, and muffins)
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Description and Seed saving notes (bagging drying spikes for nutlets)
    - id: estragole-methyleugenol-dose-caution
      kind: recommendation
      statement: 'Limit intake to moderate culinary seasoning and occasional herbal infusions rather than chronic high doses or distilled essential oil because Agastache foeniculum essential oil concentrates estragole (40-93%) and chemotype-dependent methyleugenol (0.2-44%).'
      evidence:
        - source_id: pmc-alkenylbenzenes
          relation: supports
          locator: Agastache foeniculum alkenylbenzene concentrations and EU Reg 1334/2008 genotoxicity summary
---

# Harvest, Dry, and Handle Anise Hyssop

Use this procedure to gather tender licorice-scented leaves, florets, and seeds from [anise hyssop](../crops/anise-hyssop.md) with peak aroma and clean food handling.

## 1. Fresh leaf and floret picking

<a id="harvest-fresh-before-lignification"></a>1. **Before stems toughen**: Cut upper shoot tips, young leaves, and opening floret spikes on a calm dry morning once dew has dried.[^uw-anise-hyssop][^purdue-ho28][^rhs-edible-flowers] Prioritize succulent upper nodes before summer stems lignify into fibrous wood.
2. **Pesticide-clean edible flowers**: Harvest blossoms only from plants never treated with non-edible ornamental pesticides (RHS recommends at least a 3-month chemical-free wait on purchased nursery stock) and discard any foliage showing powdery mildew or rust lesions.[^rhs-edible-flowers][^uw-anise-hyssop]

<a id="floret-and-seed-collection"></a>3. Gently tap or brush flower spikes outdoors so bees and tiny beetles exit before bringing them inside; if needed for salads, swish briefly in lightly salted cool water, shake gently, and strip individual tubular purple florets from the green calyces rather than serving chewy stem pieces.[^rhs-edible-flowers][^pfaf-anise-hyssop] Remember that edible flowers still carry pollen that can bother pollen-sensitive eaters.[^rhs-edible-flowers]

## 2. Cutting for dried tea and leaf storage

<a id="drying-harvest-timing-difference"></a>1. **Match cut stage to your goal**:
   - **Maximum dried leaf oil (species-specific)**: UW-Madison notes that *A. foeniculum* leaves intended for drying have their strongest aromatic oil **just past full bloom**, right before floral spikes finish shedding petals.[^uw-anise-hyssop]
   - **Peak pre-woody tenderness & multi-cut vigor (general herb practice)**: Purdue HO-28 advises harvesting perennial culinary herbs **just as flower buds form and before they open**, removing no more than **one-third** of active top growth in a single summer cut so crowns regenerate cleanly for a second harvest before autumn frost.[^purdue-ho28]
   Notice the tradeoff: an early pre-bloom trim preserves softest leaf texture and drives compact branching, while a just-past-bloom cut maximizes volatile sweetness at the cost of coarser stems that need thorough stripping after drying.[^uw-anise-hyssop][^purdue-ho28]

<a id="shaded-air-drying-and-no-oil-storage"></a>2. **Dry in shade with airflow**: Tie small loose bundles with string (accounting for stem shrinkage) or lay single stems on mesh screens in a dry, shaded, airy room away from sunlight, which bleaches color and volatilizes essential oil.[^purdue-ho28] Keep dry foliage below full crumbling dust until crisp, then strip brittle leaves cleanly off the coarse woody square stems into airtight glass jars stored cool and dark.[^purdue-ho28]
3. **Never infuse fresh anise hyssop in room-temperature oil**: Unacidified fresh herbs submerged in cooking oil create anaerobic low-acid conditions capable of supporting *Clostridium botulinum* toxin production; keep fresh leaves refrigerated for prompt use or freeze/dry completely instead.[^purdue-ho28]

## 3. Seed harvest and dosing caution

1. **Nutlets for baking**: Slip breathable paper bags over maturing brown spikes in late summer, tie loosely below the head, and hang upside-down inside until crisp nutlets drop cleanly for muffins, cookies, or bread doughs (saving a few spikes outside for goldfinches).[^uw-anise-hyssop][^ncsu-anise-hyssop]

<a id="estragole-methyleugenol-dose-caution"></a>2. **Culinary moderation**: Treat dried or fresh leaves as an occasional culinary sweetener or herbal infusion rather than daily therapeutic dosing or concentrated essential oil supplementation: *A. foeniculum* aerial oil (`0.1–0.3%`) consists largely of **estragole** (`40–93%`) and variable **methyleugenol** (`0.2–44%` across accessions/chemotypes), both bioactivated to genotoxic hepatocarcinogens in rodent models and prohibited as direct food-flavoring additives under EU Regulation 1334/2008.[^pmc-alkenylbenzenes]

## Sources

[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^ncsu-anise-hyssop]: NC State Extension Gardener Plant Toolbox: *Agastache foeniculum* — <https://plants.ces.ncsu.edu/plants/agastache-foeniculum/>
[^pfaf-anise-hyssop]: Plants For A Future: *Agastache foeniculum* — <https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^rhs-edible-flowers]: RHS Gardening: Edible Flowers Harvesting and Safety — <https://www.rhs.org.uk/herbs/edible-flowers>
[^pmc-alkenylbenzenes]: Alkenylbenzenes in Foods: *Agastache foeniculum* Essential Oil & Toxicology (PMC10255789) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10255789/fullTextXML>
