---
title: 'Harvest, Cure, and Store Chestnuts'
type: Procedure
status: draft
summary: 'Postharvest workflow for Castanea chestnuts covering every-1-to-2-day spiny bur gathering, optional weevil/brown-rot water treatments, and immediate cold-humid storage at 32 to 40 F.'
tags:
  - harvest
  - postharvest
  - storage
  - chestnut
  - food-safety
sources:
  - id: mu_af1007
    title: 'Growing Chinese Chestnuts in Missouri (AF1007-2022)'
    resource: 'https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1007.pdf'
    publisher: University of Missouri Center for Agroforestry
    year: 2022
  - id: ucanr_8010
    title: 'Chestnut Culture in California (Publication 8010)'
    resource: 'https://ucanr.edu/sites/default/files/2010-06/18994.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2000
  - id: ucfs_8406
    title: 'Nuts: Safe Methods for Consumers to Handle, Store, and Enjoy (ANR Publication 8406)'
    resource: 'https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf'
    publisher: University of California Agriculture and Natural Resources
    year: 2010
  - id: tacf_brownrot
    title: "Impact of 'brown rot' caused by Gnomoniopsis castanea on chestnut fruits during the post-harvest process: critical phases and proposed solutions"
    resource: 'https://tacf.org/wp-content/uploads/2021/07/PostHarvestSterilizationToControlChestnutBrownRot.pdf'
    publisher: 'Journal of the Science of Food and Agriculture (archived by The American Chestnut Foundation)'
    year: 2021
  - id: rhs_check
    title: 'Check a sweet chestnut'
    resource: 'https://www.rhs.org.uk/science/help-our-research/check-a-sweet-chestnut'
    publisher: Royal Horticultural Society
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/chestnut.md
  claims:
    - id: harvest-frequent-bur-pickup
      kind: recommendation
      statement: 'Gather fallen chestnuts every 1 to 2 days across the September-October harvest window using thick leather gloves or wire nut-roller baskets to prevent rapid desiccation, fungal molding, and wildlife loss.'
      quantity:
        property: harvest_collection_interval
        min: 1
        max: 2
        unit: d
      evidence:
        - source_id: mu_af1007
          relation: supports
        - source_id: ucanr_8010
          relation: supports
          note: 'Warns chestnuts lose >1% weight per day in hot windy orchards if left uncollected'
        - source_id: rhs_check
          relation: supports
          note: 'Dense bristly burs require hand protection and verification against smooth-seed Aesculus'
    - id: harvest-cold-humid-storage
      kind: recommendation
      statement: 'Because fresh chestnuts hold ~44% water and minimal fat, chill cleaned nuts within 1 to 2 days of harvest at 32 to 40 F (0 to 4 C) and >= 90% relative humidity in perforated or sealed breathable plastic bags for 1 to 3 months.'
      quantity:
        property: cold_storage_temperature
        min: 32
        max: 40
        unit: degF
      evidence:
        - source_id: ucfs_8406
          relation: supports
        - source_id: ucanr_8010
          relation: supports
          note: 'Commercial fresh target 32 to 33 F (0 to 0.5 C) without dropping below raw freezing point (~28 F)'
        - source_id: mu_af1007
          relation: supports
    - id: harvest-water-cure-and-heat-limits
      kind: recommendation
      statement: 'Optional weevil and brown-rot (Gnomoniopsis castanea) sanitation uses either a 7 to 9 day cool-water cure (curatura) or a controlled 48 to 50 C (118 to 122 F) warm-water bath for 20 to 45 minutes followed by rapid cool quenching and surface drying, avoiding >50 C baths that spoil flavor.'
      quantity:
        property: warm_bath_temperature
        min: 48
        max: 50
        unit: degC
      evidence:
        - source_id: tacf_brownrot
          relation: supports
          note: '50 C for 45 min completely inactivated internal G. castanea inoculum in lab tests without cooking starch, whereas >50 C degraded crispness and sweetness'
        - source_id: mu_af1007
          relation: qualifies
          note: 'Recommends 122 F (50 C) for 20 min where chestnut weevil eggs are present'
        - source_id: ucanr_8010
          relation: supports
          note: 'Describes 7 to 9 day cool water immersion followed by careful drying and 28-33 F storage'
    - id: harvest-longterm-freezer-or-dry
      kind: recommendation
      statement: 'For storage beyond 3 months, freeze shelled or intact chestnuts at 0 F (-18 C) for 1 year or longer, or dehydrate kernels below 8% moisture for flour and cold-water rehydration before cooking.'
      quantity:
        property: frozen_storage_temperature
        value: 0
        unit: degF
      evidence:
        - source_id: ucfs_8406
          relation: supports
        - source_id: mu_af1007
          relation: supports
---

# Harvest, Cure, and Store Chestnuts

This procedure covers field collection, weevil/brown-rot sanitation, and cold-humid storage for [Chestnut (*Castanea* spp.)](../crops/chestnut.md). Treat fresh chestnuts like crisp produce rather than dry oilseeds[^ucfs_8406].

## 1. Clear Orchard Floor & Gather Every 1–2 Days

1. **Prepare clean ground before drop:** Mow weeds and remove old debris beneath trees shortly before late-summer/early-autumn bur opening so nuts are easy to spot and pick cleanly[^mu_af1007][^ucanr_8010].
2. **Collect frequently (`1–2 day` interval):** <a id="harvest-frequent-bur-pickup"></a>Across September–October (exact timing varies by cultivar and elevation), wear **heavy leather gloves** or use rolling wire nut-gatherer baskets (such as Nut Wizard tools) to separate nuts from densely spined, four-valved burs every `1–2 days`[^mu_af1007]. In hot, dry weather, uncollected nuts lose over `1%` of their moisture per day and quickly become tough, while damp ground invites soil molds[^ucanr_8010]. (Ensure any forage-site pickers distinguish densely spined *Castanea* burs from toxic *Aesculus* horse chestnuts[^rhs_check].)

## 2. Cull, Float-Sort & Optional Sanitation Bath

1. **Sort damaged nuts immediately:** Discard split shells, moldy kernels, and obvious weevil exit holes (float sorting in cool water separates hollow or badly insect-damaged floaters from dense, sinkable nuts)[^mu_af1007][^tacf_brownrot].
2. **Choose optional weevil / brown-rot treatment:** <a id="harvest-water-cure-and-heat-limits"></a>Where *Curculio* chestnut weevils or *Gnomoniopsis castanea* brown rot occur:
   - **Cool-water cure (*curatura*):** Submerge sound nuts in clean cool water for **7–9 days** (traditional *novena*, changing water or using flowing troughs to prevent stagnation), drain, and surface-dry thoroughly on slotted racks without drying the kernel out[^ucanr_8010][^tacf_brownrot].
   - **Controlled warm-water bath:** Submerge nuts in tightly thermostated **`48–50 °C` (`118–122 °F`)** water for **`20–45 minutes`** (`20 min` at `122 °F` targets weevil eggs/larvae[^mu_af1007]; `50 °C` up to `45 min` inactivated internal *G. castanea* brown-rot inoculum in laboratory trials[^tacf_brownrot]), then quench immediately in clean cold water (`~4 °C`) and surface-dry back to starting weight. Do **not** exceed `50 °C` or `45 min`, which cooks starch, softens crispness, and spikes free sugars; note also that `50 °C` baths do not eliminate external *Penicillium*/*Fusarium* mold spores, so prompt cold storage remains mandatory[^tacf_brownrot].

## 3. Refrigerate Promptly in High Humidity

1. **Chill within `1–2 days` of harvest:** <a id="harvest-cold-humid-storage"></a>Room-temperature chestnuts (`> 50 °F` / `10 °C`) lose crisp moisture and typically mold within `2 weeks`[^ucfs_8406]. Move clean, surface-dry nuts immediately to **`32–40 °F` (`0–4 °C`)** refrigeration (commercial target `32–33 °F`, staying safely above freezing injury below `28 °F`) at **`>= 90%` relative humidity** inside perforated or unsealed polyethylene bags/closed bins (`1–3 months` in-shell fresh life)[^ucfs_8406][^ucanr_8010].
2. **Prevent anoxia and condensation:** Avoid warm-to-cold condensation or completely gas-tight sealing of warm, wet nuts, which triggers anaerobic souring/fermentation; allow initial respiratory cooling before closing vented liners[^mu_af1007]. Notice that stored chestnuts gradually sweeten over the first few weeks in cold storage as starches convert slightly to sugars (`~7–10 days` gentle curing improves eating sweetness when kept cold)[^ucanr_8010].

## 4. Long-Term Freezing or Dehydration

1. **Freeze for `> 3 months`:** <a id="harvest-longterm-freezer-or-dry"></a>For storage of **`1 year or longer`**, peel and blanch/freeze kernels (or freeze sorted dry-surfaced in-shell nuts) in airtight freezer containers at **`0 °F` (`-18 °C`)** or colder[^ucfs_8406].
2. **Dehydrate only for milling or stews:** Drying kernels below `8%` moisture keeps shelf-stable or cold-stored chestnuts for `>= 1 year` and suits chestnut flour, but dried nuts lose fresh roasting texture and must be soaked in cold water for `3–4 hours` prior to boiling or braising[^ucfs_8406][^mu_af1007].

[^mu_af1007]: University of Missouri Center for Agroforestry, AF1007-2022: <https://extension.missouri.edu/media/wysiwyg/Extensiondata/Pub/pdf/agguides/agroforestry/af1007.pdf>
[^ucanr_8010]: UC ANR Publication 8010: <https://ucanr.edu/sites/default/files/2010-06/18994.pdf>
[^ucfs_8406]: UC ANR Publication 8406: <https://ucfoodsafety.ucdavis.edu/sites/g/files/dgvnsk7366/files/inline-files/44384.pdf>
[^tacf_brownrot]: Morales-Rodriguez et al. (2021) / TACF *Gnomoniopsis* Brown Rot: <https://tacf.org/wp-content/uploads/2021/07/PostHarvestSterilizationToControlChestnutBrownRot.pdf>
[^rhs_check]: RHS Check a sweet chestnut: <https://www.rhs.org.uk/science/help-our-research/check-a-sweet-chestnut>
