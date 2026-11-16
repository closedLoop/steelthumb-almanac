---
type: Procedure
title: Three-Stage Tamarind Pod Harvesting, Bruchid Storage Control, and Canine Tartaric Acid Safety
description: 'Harvest, curing, storage-pest management, and dog toxicology procedure for Tamarindus indica: picking green sour vs half-ripe malasebo vs ~245-day brittle cinnamon-brown rattling pods, preventing Caryedon serratus bruchid infestations, and mitigating acute canine tartaric acid renal toxicity.'
status: draft
sources:
- id: nbpgr-tamarind-2002
  title: 'Tamarind (Tamarindus indica): Germplasm, Pod Morphotypes, and Cultivars (Pareek & Awasthi, ICAR-NBPGR, 2002)'
  resource: https://ispgr.nbpgr.ernet.in/Archive/639217252659139507.pdf
- id: purdue-tamarind
  title: 'Famine Foods: Tamarindus indica L. (Purdue University Horticulture)'
  resource: https://www.purdue.edu/hla/sites/famine-foods/famine_food/tamarindus-indica/
- id: growables-tamarind
  title: 'Tamarind Horticultural Compendium (Growables Synthesis Citing Morton, PROSEA, ICRAF & UF)'
  resource: https://www.growables.org/information/TropicalFruit/Tamarind.htm
- id: fao-agris-bruchid
  title: 'Management of Tamarind Bruchid, Caryedon serratus, with Seed Protectants (Patta et al., FAO AGRIS, 2020)'
  resource: https://agris.fao.org/search/en/providers/122648/records/64747360a4e07c0bc4c02483
- id: pmc-bruchid-border
  title: 'Pathway Interception of Plant Pests Including Tamarindus indica Fruit Infestations (Pace et al., PMC9323091, 2022)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9323091/
- id: aspcapro-tartaric
  title: 'Toxic Component in Grapes, Raisins, Cream of Tartar, and Tamarinds Identified as Tartaric Acid (ASPCApro)'
  resource: https://www.aspcapro.org/resource/toxic-component-grapes-and-raisins-identified
- id: merckvet-tamarind
  title: 'Grape, Raisin, and Tamarind (Vitis spp, Tamarindus spp) Toxicosis in Dogs (Merck Veterinary Manual)'
  resource: https://www.merckvetmanual.com/toxicology/food-hazards/grape-raisin-and-tamarind-vitis-spp-tamarindus-spp-toxicosis-in-dogs
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harv-tamarind-pod-stages
    kind: recommendation
    statement: 'Match Tamarindus indica harvest timing to culinary purpose—pull immature green pods for sour sauces, gather half-ripe ''malasebo'' pods for sweet-tart fresh snacks, and harvest full mature dry pods ~245 days from fruit set when the brittle cinnamon-brown exocarp snaps cleanly under thumb pressure and dehydrated sticky pulp detaches enough to rattle when shaken.'
    applicability:
      conditions: 'Dry-season harvest timing and maturity grading for sweet vs sour tamarind cultivars'
    quantity:
      property: days from fruit set to dry rattling cinnamon-brown harvest maturity
      value: 245
      unit: days
      basis: 'Full natural dry-pod curing benchmark (~8 months) vs earlier green or half-ripe stages'
    evidence:
    - source_id: growables-tamarind
      relation: supports
      locator: 'Green sour, half-ripe malasebo, and ~245-day brittle cinnamon-brown rattling pod maturity test'
    - source_id: purdue-tamarind
      relation: supports
      locator: 'Immature acid cooking vs dry mature brown pulp preservation'
    - source_id: nbpgr-tamarind-2002
      relation: supports
      locator: 'Pulp tartaric acid vs reducing sugar profile across sweet and sour cultivars'
  - id: harv-tamarind-bruchid-storage
    kind: recommendation
    statement: 'Inspect dried pods closely after curing and reject bored, webbed, or perforated pods infested by the tamarind bruchid (Caryedon serratus) or pantry pests—protecting clean dry seed lots and stored pulp via airtight dry storage and phytosanitary discipline.'
    applicability:
      conditions: 'Ambient curing, seed-lot banking, and household dry pod storage'
    evidence:
    - source_id: fao-agris-bruchid
      relation: supports
      locator: 'Caryedon serratus beetle biology and ambient storage seed/pod protection'
    - source_id: pmc-bruchid-border
      relation: supports
      locator: 'Border biosecurity interceptions of insect pests inside untreated Tamarindus indica pods'
    - source_id: growables-tamarind
      relation: supports
      locator: 'Dry-pod shelling, seed removal, and pest-free dry storage handling'
  - id: harv-tamarind-dog-emergency
    kind: recommendation
    statement: 'Sweep fallen tamarind pods daily out of yards accessible to dogs and lock away processed tamarind pulp/paste; if a dog ingests tamarind (which causes 6-12 hour vomiting/diarrhea followed within 24-72 hours by tartaric acid-mediated oliguric/anuric kidney failure), seek immediate emergency veterinary GI decontamination and at least 48 hours of aggressive IV fluid diuresis.'
    applicability:
      conditions: 'Residential fruit drop zones, drying patios, and kitchens with companion dogs'
    quantity:
      property: minimum recommended veterinary IV fluid diuresis window after large tamarind ingestion in dogs
      value: 48
      unit: hours
      basis: 'Merck Veterinary Manual standard diuresis protocol preventing acute tubular necrosis progression'
    evidence:
    - source_id: aspcapro-tartaric
      relation: supports
      locator: 'Tartaric acid identified as canine nephrotoxin in tamarind paste and pods'
    - source_id: merckvet-tamarind
      relation: supports
      locator: '6-12 h GI signs, 24-72 h renal failure, emesis induction, and >=48 h IV fluid diuresis'
  relations:
  - predicate: applies_to
    target: /crops/tamarind.md
---

This procedure executes stage-selected harvesting, *Caryedon serratus* bruchid inspection during pod curing, and canine tartaric acid emergency safeguards for [tamarind](../crops/tamarind.md).

## 1. Harvesting Across Green, Half-Ripe, and Dry Cinnamon-Brown Pod Stages

<a id="harv-tamarind-pod-stages"></a>
1. **Immature green stage**: Pick plump bright-green pods early while shells stay leathery and acid dominates—slice and cook whole or scrape immature sour pulp for curries, savory seasonings, and green chutneys[^growables-tamarind][^purdue-tamarind].
2. **Half-ripe (`'malasebo'`) stage**: Collect transitional pods when acidity mellows slightly before full drying where sweeter table varieties allow balanced sweet-sour snacking[^growables-tamarind].
3. **Fully mature dry rattling stage (`~245 days` from fruit set)**: Wait until dry weather finishes curing pods on the tree (`~8 months` after fruit set)[^growables-tamarind]. Test maturity by two physical cues:
   - **Snap test**: The outer hull turns matte cinnamon-brown and cracks brittle under light finger pressure rather than bending rubbery[^growables-tamarind].
   - **Rattle test**: Internal brown pulp shrinks slightly from the pod wall so shaking a dry pod produces a faint rattle[^growables-tamarind]. Harvest carefully using hooked poles onto tarps rather than shaking unripe crops violently[^growables-tamarind][^nbpgr-tamarind-2002].

## 2. Shelling, *Caryedon serratus* Bruchid Inspection, and Dry Storage

<a id="harv-tamarind-bruchid-storage"></a>
1. Dry intact or cracked pods briefly in clean, rodent-screened sunlight before bulk storage[^growables-tamarind].
2. **Cull tamarind bruchid (*Caryedon serratus*) infestations immediately**: Inspect pods carefully for tiny circular beetle emergence holes, larval frass inside seeds, or moth webbing (`Caryedon serratus` completes larvae inside pods/seeds and spreads rapidly in ambient storage and border baggage shipments)[^fao-agris-bruchid][^pmc-bruchid-border]. Freeze or hermetically seal clean shelled sticky blocks (`'imli'`) and quarantine clean seed lots separately from peanuts or legumes[^fao-agris-bruchid][^growables-tamarind].

## 3. Companion Dog Exclusion & Tartaric Acid Renal Emergency Protocol

<a id="harv-tamarind-dog-emergency"></a>
1. **Daily dog-yard pod cleanup**: Rake fallen dry pods off lawns and patios every day before pets chew dropped fruit; never compost accessible sticky pulp or leave sweet tamarind candy/paste on low counters[^aspcapro-tartaric][^merckvet-tamarind].
2. **Treat ingestion as acute grape/raisin-equivalent poisoning**: Because **tartaric acid** in *Tamarindus indica* cannot be cleared efficiently by canine renal organic acid transporters, ingestion causes vomiting/diarrhea inside **6–12 hours** and oliguric/anuric acute renal failure inside **24–72 hours**[^aspcapro-tartaric][^merckvet-tamarind]. Contact a veterinarian immediately for timely GI decontamination and **>=48 hours of aggressive IV fluid diuresis**[^merckvet-tamarind].

[^nbpgr-tamarind-2002]: [Tamarind (Tamarindus indica): Germplasm, Pod Morphotypes, and Cultivars (Pareek & Awasthi, ICAR-NBPGR, 2002)](https://ispgr.nbpgr.ernet.in/Archive/639217252659139507.pdf)
[^purdue-tamarind]: [Famine Foods: Tamarindus indica L. (Purdue University Horticulture)](https://www.purdue.edu/hla/sites/famine-foods/famine_food/tamarindus-indica/)
[^growables-tamarind]: [Tamarind Horticultural Compendium (Growables Synthesis Citing Morton, PROSEA, ICRAF & UF)](https://www.growables.org/information/TropicalFruit/Tamarind.htm)
[^fao-agris-bruchid]: [Management of Tamarind Bruchid, Caryedon serratus, with Seed Protectants (Patta et al., FAO AGRIS, 2020)](https://agris.fao.org/search/en/providers/122648/records/64747360a4e07c0bc4c02483)
[^pmc-bruchid-border]: [Pathway Interception of Plant Pests Including Tamarindus indica Fruit Infestations (Pace et al., PMC9323091, 2022)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9323091/)
[^aspcapro-tartaric]: [Toxic Component in Grapes, Raisins, Cream of Tartar, and Tamarinds Identified as Tartaric Acid (ASPCApro)](https://www.aspcapro.org/resource/toxic-component-grapes-and-raisins-identified)
[^merckvet-tamarind]: [Grape, Raisin, and Tamarind (Vitis spp, Tamarindus spp) Toxicosis in Dogs (Merck Veterinary Manual)](https://www.merckvetmanual.com/toxicology/food-hazards/grape-raisin-and-tamarind-vitis-spp-tamarindus-spp-toxicosis-in-dogs)
