---
type: Procedure
title: 'Harvest and store King oyster mushrooms (Pleurotus eryngii)'
description: 'Pre-spore-drop picking stage, single-flush block sanitation, cold storage handling, cooking safety, and respirator protection for fungi fruiting bodies rather than true plants.'
status: draft
sources:
- id: cornell-indoor
  title: 'Indoor Mushroom Production — Cornell Small Farms'
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: ff-king-rtf
  title: 'How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products'
  resource: https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/
- id: ff-king-tabletop
  title: 'King Oyster Table Top Farm — Field & Forest Products'
  resource: https://fieldforest.net/king-oyster-table-top-farm/
- id: ns-king-kit
  title: 'Grow Your Own King Trumpets — North Spore'
  resource: https://northspore.com/products/grow-your-own-king-trumpets
- id: mycelia-eryngii
  title: 'How to grow Pleurotus eryngii – cardoncello? — Mycelia'
  resource: https://mycelia.be/blog/how-to-grow-pleurotus-eryngii-cardoncello/
- id: schill-2021
  title: 'Schill et al., Microbiological Safety and Sensory Quality of Cultivated Mushrooms — Foods (PMC8070540), 2021'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8070540/
- id: psu-blotch
  title: 'Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms — Penn State Extension'
  resource: https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms
- id: psu-resp
  title: 'Farm Respiratory Hazards — Penn State Extension'
  resource: https://extension.psu.edu/farm-respiratory-hazards
- id: rcr-mwl-2018
  title: 'Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018'
  resource: https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf
- id: ccohs-hp
  title: 'Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS'
  resource: https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: crop-identity-scope
    kind: descriptive
    statement: 'Harvested King oyster fruiting bodies come from established, labeled fungal blocks (not true plants); discard contaminated blocks rather than eating unknown molds or bacterial slime.'
    applicability:
      conditions: 'Confirmed labeled Pleurotus eryngii cultivation only, excluding wild foraging identification.'
    evidence:
    - source_id: cornell-indoor
      relation: supports
      locator: 'Saprotrophic fungi biology and clean substrate verification'
  - id: cap-margin-stage
    kind: recommendation
    statement: 'Harvest entire King oyster clusters around 14 to 21 days from fruiting start, just as stems finish swelling and before cap margins flatten, turn wavy, and release heavy spores.'
    applicability:
      conditions: 'Cool fruiting blocks (~50-65 F); watch cap margin geometry rather than relying solely on calendar day.'
    quantity:
      property: fruiting_to_harvest_duration
      unit: d
      min: 14
      max: 21
      basis: 'Field & Forest table-top guide lists 14-21 d cycle from opening/initiation to harvest.'
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 'Harvest before cap edges wave and spores drop'
    - source_id: ff-king-tabletop
      relation: supports
      locator: '14-21 day total cycle'
    - source_id: psu-blotch
      relation: supports
      locator: 'Harvest before caps open fully and release spores to reduce blotch and room spore inoculum'
  - id: single-flush-sanitation
    kind: recommendation
    statement: 'Treat supplemented indoor P. eryngii blocks as a single-flush crop (yielding ~0.5 to 2 lb per kit block or ~20 percent biological efficiency) and discard spent blocks promptly to break Pseudomonas bacterial blotch cycles.'
    applicability:
      conditions: 'Supplemented indoor sawdust blocks where Pseudomonas tolaasii multiplies rapidly on distressed second-flush surfaces.'
    quantity:
      property: first_flush_yield
      unit: lb
      min: 0.5
      max: 2.0
      basis: 'North Spore cites 0.5-2 lb first flush; Field & Forest cites 1-1.75 lb; Mycelia cites ~20 percent BE on 2 kg single-flush blocks.'
    evidence:
    - source_id: ff-king-rtf
      relation: supports
      locator: 'Single-time fruiting variety warning'
    - source_id: mycelia-eryngii
      relation: supports
      locator: '20 percent BE in one high-hygiene flush; discard to prevent Pseudomonas tolaasii vicious cycle'
    - source_id: ns-king-kit
      relation: supports
      locator: '0.5-2 lb first flush range'
    - source_id: ff-king-tabletop
      relation: supports
      locator: '1-1.75 lb block yield'
  - id: cold-storage-and-cooking
    kind: recommendation
    statement: 'Refrigerate dry, unwashed fruiting bodies promptly at ~4 C (up to ~12 days retail shelf-life benchmark under cold chain) and cook thoroughly before eating rather than serving raw.'
    applicability:
      conditions: 'Healthy, firm fruiting bodies free of sticky bacterial blotch slime; do not wash prior to storage.'
    quantity:
      property: refrigerated_shelf_life
      unit: d
      value: 12
      basis: 'Retail cold-storage sensory/microbiological benchmark at 4 C for P. eryngii in Schill et al. 2021.'
    evidence:
    - source_id: schill-2021
      relation: supports
      locator: '12 d average storage at 4 C for P. eryngii vs 7 d for P. ostreatus, plus retail bacterial spoilage and pathogen surveillance notes'
  - id: harvest-ppe-ventilation
    kind: recommendation
    statement: 'Run vented tent exhaust before and during harvesting and wear a fitted NIOSH N95 or N100 particulate respirator when twisting mature clusters loose to limit airborne basidiospore exposure.'
    applicability:
      conditions: 'Enclosed indoor grow tents or poorly ventilated rooms containing fruiting Pleurotus eryngii.'
    evidence:
    - source_id: psu-resp
      relation: supports
      locator: 'Mechanical exhaust ventilation and N95/N100 respirator guidance'
    - source_id: rcr-mwl-2018
      relation: supports
      locator: 'Pleurotus spores 1-5 um released before marketable cap expansion cause Hypersensitivity Pneumonitis'
    - source_id: ccohs-hp
      relation: supports
      locator: 'Engineering ventilation + respirator program'
  relations:
  - predicate: applies_to
    target: /crops/king-oyster.md
---

# Harvest and store King oyster mushrooms (*Pleurotus eryngii*)

Follow this procedure for picking, handling, and post-flush sanitation of an established [King oyster mushroom (*Pleurotus eryngii*)](../crops/king-oyster.md) block set up via [Establish King oyster blocks](../procedures/establish-king-oyster.md).

## Identity check and respiratory protection before opening tent

<a id="crop-identity-scope"></a>
Harvested King oyster fruiting bodies come from established, labeled fungal blocks (not true plants); discard contaminated blocks rather than eating unknown molds or bacterial slime.[^cornell-indoor]

<a id="harvest-ppe-ventilation"></a>
Run vented tent exhaust before and during harvesting and wear a fitted NIOSH N95 or N100 particulate respirator when twisting mature clusters loose to limit airborne basidiospore exposure.[^psu-resp][^rcr-mwl-2018][^ccohs-hp]

## Stage-based picking and single-flush sanitation

<a id="cap-margin-stage"></a>
Harvest entire King oyster clusters around 14 to 21 days from fruiting start, just as stems finish swelling and before cap margins flatten, turn wavy, and release heavy spores.[^ff-king-rtf][^ff-king-tabletop][^psu-blotch]

Rock and twist the basal cluster cleanly away from the sawdust top rather than leaving ragged stem stubs that rot. Discard any fruiting bodies showing sunken rust-brown wet blotches (*Pseudomonas* spp.).[^psu-blotch]

<a id="single-flush-sanitation"></a>
Treat supplemented indoor *P. eryngii* blocks as a single-flush crop (yielding ~0.5 to 2 lb per kit block or ~20 percent biological efficiency) and discard spent blocks promptly to break *Pseudomonas* bacterial blotch cycles.[^ff-king-rtf][^mycelia-eryngii][^ns-king-kit][^ff-king-tabletop]

## Postharvest cold storage and cooking

<a id="cold-storage-and-cooking"></a>
Refrigerate dry, unwashed fruiting bodies promptly at ~4 °C (up to ~12 days retail shelf-life benchmark under cold chain) and cook thoroughly before eating rather than serving raw.[^schill-2021]

Note that dense-fleshed *P. eryngii* stores roughly twice as long under 4 °C refrigeration as delicate thin-walled [oyster mushrooms](../crops/oyster-mushroom.md) (~7 d) or extremely perishable [pink oyster](../crops/pink-oyster.md) (~1–2 d ambient); store in breathable paper or vented containers so trapped moisture does not accelerate *Pseudomonas fluorescens* slime.[^schill-2021]

For biological context and conflicting supplier humidity notes, see [King oyster source notes](../sources/king-oyster-research.md).


[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).
[^ff-king-rtf]: [How to Grow King Oyster from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-king-oyster-from-ready-to-fruit-blocks/).
[^ff-king-tabletop]: [King Oyster Table Top Farm — Field & Forest Products](https://fieldforest.net/king-oyster-table-top-farm/).
[^ns-king-kit]: [Grow Your Own King Trumpets — North Spore](https://northspore.com/products/grow-your-own-king-trumpets).
[^mycelia-eryngii]: [How to grow Pleurotus eryngii – cardoncello? — Mycelia](https://mycelia.be/blog/how-to-grow-pleurotus-eryngii-cardoncello/).
[^schill-2021]: [Schill et al., Microbiological Safety and Sensory Quality of Cultivated Mushrooms — Foods (PMC8070540), 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8070540/).
[^psu-blotch]: [Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms — Penn State Extension](https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms).
[^psu-resp]: [Farm Respiratory Hazards — Penn State Extension](https://extension.psu.edu/farm-respiratory-hazards).
[^rcr-mwl-2018]: [Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018](https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf).
[^ccohs-hp]: [Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS](https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf).
