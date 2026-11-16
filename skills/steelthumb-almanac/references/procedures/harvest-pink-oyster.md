---
type: Procedure
title: 'Harvest and preserve pink oyster mushrooms (Pleurotus djamor)'
description: 'Young pre-spore-drop picking, multi-flush yield expectation, 24-48 hour fresh handling limit, dehydration preservation, and respirator hygiene for fungi fruiting bodies rather than true plants.'
status: draft
sources:
- id: cornell-indoor
  title: 'Indoor Mushroom Production — Cornell Small Farms'
  resource: https://smallfarms.cornell.edu/resources/indoor-production/
- id: ff-pink-spawn
  title: 'Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products'
  resource: https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/
- id: ff-oyster-rtf
  title: 'How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products'
  resource: https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/
- id: mycelia-djamor
  title: 'M2708 Pleurotus djamor — Mycelia'
  resource: https://mycelia.be/m2708-pleurotus-djamor/
- id: mm-pink
  title: 'Pink Oyster (Pleurotus djamor) — Mushroom Mountain'
  resource: https://mushroommountain.com/pink-oyster-pleurotus-djamor-main/
- id: icar-djamor-2022
  title: 'Nayak et al., Economically viable Mushroom (Pleurotus djamor) farming in Uttarakhand — Indian Journal of Agricultural Sciences (ICAR), 2022'
  resource: https://epubs.icar.org.in/index.php/IJAgS/article/view/124628
- id: nayak-2018
  title: 'Nayak et al., Effect of drying parameters on water activity of pink oyster mushroom (Pleurotus djamor) powder — JPP, 2018'
  resource: https://www.phytojournal.com/archives/2018/vol7issue2/PartAG/7-2-261-585.pdf
- id: tijer-morph-2023
  title: 'Mala et al., Morphological characterization of some Pleurotus species — TIJER, 2023'
  resource: https://tijer.org/tijer/papers/TIJER2306261.pdf
- id: freshpoint-pink
  title: 'Pink Oyster Mushroom Produce Sheet — FreshPoint'
  resource: https://www.freshpoint.com/archive/product-379/
- id: ns-pink-grain
  title: 'Pink Oyster Mushroom Grain Spawn — North Spore'
  resource: https://northspore.com/products/pink-oyster-mushroom-grain-spawn
- id: psu-resp
  title: 'Farm Respiratory Hazards — Penn State Extension'
  resource: https://extension.psu.edu/farm-respiratory-hazards
- id: ccohs-hp
  title: 'Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS'
  resource: https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf
- id: rcr-mwl-2018
  title: 'Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018'
  resource: https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: labeled-fungi-only
    kind: descriptive
    statement: 'Harvested pink oyster clusters are edible fruiting bodies of inoculated fungal mycelium (not true plant parts); reject and discard any block colonized by green mold or sour slime.'
    applicability:
      conditions: 'Confirmed labeled Pleurotus djamor blocks rather than wild foraged specimens.'
    evidence:
    - source_id: cornell-indoor
      relation: supports
      locator: 'Cultivated fungal lifecycle verification before consumption'
  - id: pick-young-pre-spore
    kind: recommendation
    statement: 'Twist whole clusters cleanly off side slits while caps remain vibrant coral-pink and slightly inrolled before edges flatten, fade toward pale brown/grey, develop a strong seafood-like odor, and drop heavy light-pink to whitish spore clouds.'
    applicability:
      conditions: 'Warm fruiting rooms where pink oysters expand from pinheads to spore drop within days.'
    evidence:
    - source_id: ff-oyster-rtf
      relation: supports
      locator: 'Pick before cap margins flatten and drop heavy powdery spores'
    - source_id: mm-pink
      relation: supports
      locator: 'Pick young as vibrant pink fades, odor intensifies, and tough woody stems form'
    - source_id: tijer-morph-2023
      relation: supports
      locator: 'Spore print light pink (fading whitish/cream upon drying per Junior et al. 2010)'
  - id: flush-cadence-yield
    kind: descriptive
    statement: 'Colonized straw or supplemented substrate typically yields 2 to 4 flushes spaced 10 to 21 days apart, producing roughly 150 to 200 g per kg fresh substrate per Mycelia flush data or up to 740.6 g/kg across straw trial harvests in India.'
    applicability:
      conditions: 'Unrefrigerated healthy blocks kept warm and humid between flushes (do not cold-shock blocks in a refrigerator to reset).'
    quantity:
      property: interflush_interval
      unit: d
      min: 10
      max: 21
      basis: 'Mycelia reports 2-3 flushes at 10-12 d intervals; Field & Forest reports 2-4 flushes over 2-3 week (14-21 d) intervals.'
    evidence:
    - source_id: mycelia-djamor
      relation: supports
      locator: '2-3 flushes at 10-12 d interval; 150-200 g/kg fresh substrate'
    - source_id: ff-oyster-rtf
      relation: supports
      locator: '2-4 flushes at 2-3 week intervals'
    - source_id: icar-djamor-2022
      relation: supports
      locator: '740.60 g/kg wheat straw trial yield in Uttarakhand'
  - id: ultra-short-shelf-life
    kind: recommendation
    statement: 'Use or cook freshly picked P. djamor immediately within 24 to 48 hours of harvest, or preserve surplus clusters by hot-air dehydration at 60 C for ~8 hours; its 89 to 91 percent water content and active polyphenol oxidase cause rapid fading and spoilage even within 1 day at ambient warmth.'
    applicability:
      conditions: 'Postharvest fresh handling and preservation; avoid misting harvested clusters and trim any fibrous basal butt.'
    quantity:
      property: ambient_fresh_shelf_life
      unit: h
      min: 24
      max: 48
      basis: 'Nayak et al. 2018 reports ~24 h ambient shelf life; Field & Forest specifies fresh use within 48 hours.'
    evidence:
    - source_id: nayak-2018
      relation: supports
      locator: '89-91% moisture, ~24 h ambient shelf life, polyphenol oxidase browning, 60 C dehydration to aw 0.236'
    - source_id: icar-djamor-2022
      relation: supports
      locator: 'Dried at 60 C for 8 h for shelf-stable mushroom powder'
    - source_id: ff-pink-spawn
      relation: supports
      locator: 'Harvested product must be used within 48 hours'
    - source_id: freshpoint-pink
      relation: supports
      locator: 'Coral-pink color fades on cooking; requires air-freight cold handling due to perishability'
    - source_id: ns-pink-grain
      relation: supports
      locator: 'Shorter shelf life; cook thoroughly before consuming'
  - id: harvest-respirator-safety
    kind: recommendation
    statement: 'Keep tent exhaust fans venting filtered air outdoors and wear a fitted NIOSH N95 or N100 particulate respirator when picking mature P. djamor clusters because Pleurotus spore bursts provoke Hypersensitivity Pneumonitis.'
    applicability:
      conditions: 'Any indoor grow tent or warm cropping chamber.'
    evidence:
    - source_id: psu-resp
      relation: supports
      locator: 'Exhaust ventilation and N95/N100 respirator use'
    - source_id: ccohs-hp
      relation: supports
      locator: 'Respirable spore particles <=5 um causing allergic alveolitis'
    - source_id: rcr-mwl-2018
      relation: supports
      locator: 'Oyster mushroom basidiospores drive Mushroom Workers Lung prior to full cap opening'
  relations:
  - predicate: applies_to
    target: /crops/pink-oyster.md
---

# Harvest and preserve pink oyster mushrooms (*Pleurotus djamor*)

Follow this rapid-turnaround procedure for [pink oyster mushroom (*Pleurotus djamor*)](../crops/pink-oyster.md) fruiting blocks grown via [Establish pink oyster blocks](../procedures/establish-pink-oyster.md).

## Identity verification and spore PPE before picking

<a id="labeled-fungi-only"></a>
Harvested pink oyster clusters are edible fruiting bodies of inoculated fungal mycelium (not true plant parts); reject and discard any block colonized by green mold or sour slime.[^cornell-indoor]

<a id="harvest-respirator-safety"></a>
Keep tent exhaust fans venting filtered air outdoors and wear a fitted NIOSH N95 or N100 particulate respirator when picking mature *P. djamor* clusters because *Pleurotus* spore bursts provoke Hypersensitivity Pneumonitis.[^psu-resp][^ccohs-hp][^rcr-mwl-2018]

## Young picking stage and warm multi-flush cadence

<a id="pick-young-pre-spore"></a>
Twist whole clusters cleanly off side slits while caps remain vibrant coral-pink and slightly inrolled before edges flatten, fade toward pale brown/grey, develop a strong seafood-like odor, and drop heavy light-pink to whitish spore clouds.[^ff-oyster-rtf][^mm-pink][^tijer-morph-2023]

<a id="flush-cadence-yield"></a>
Colonized straw or supplemented substrate typically yields 2 to 4 flushes spaced 10 to 21 days apart, producing roughly 150 to 200 g per kg fresh substrate per Mycelia flush data or up to 740.6 g/kg across straw trial harvests in India.[^mycelia-djamor][^ff-oyster-rtf][^icar-djamor-2022]

Keep resting blocks warm (~68–75 °F) and humidified between flushes; never put spent or resting *P. djamor* blocks into a refrigerator to trigger a second flush (unlike temperate strains, cold <46–50 °F kills the remaining mycelium).[^mycelia-djamor][^ff-oyster-rtf]

## Ultra-short 24–48 hour shelf life, cooking, and dehydration

<a id="ultra-short-shelf-life"></a>
Use or cook freshly picked *P. djamor* immediately within 24 to 48 hours of harvest, or preserve surplus clusters by hot-air dehydration at 60 °C for ~8 hours; its 89 to 91 percent water content and active polyphenol oxidase cause rapid fading and spoilage even within 1 day at ambient warmth.[^nayak-2018][^icar-djamor-2022][^ff-pink-spawn][^freshpoint-pink][^ns-pink-grain]

Trim tough basal attachment stems before cooking; cook thoroughly in a hot skillet until crisp to enjoy its savory bacon-like texture, noting that natural coral-pink pigment fades to golden-tan on heating.[^mm-pink][^freshpoint-pink][^ns-pink-grain] Unlike firm [king oyster mushrooms](../crops/king-oyster.md) that hold up to ~12 days at 4 °C, pink oysters should be eaten or dehydrated the same or next day.

For source reconciliation and chill-damage evidence, see [Pink oyster source notes](../sources/pink-oyster-research.md).


[^cornell-indoor]: [Indoor Mushroom Production — Cornell Small Farms](https://smallfarms.cornell.edu/resources/indoor-production/).
[^ff-pink-spawn]: [Pink Oyster (Pleurotus djamor) Grain Spawn — Field & Forest Products](https://fieldforest.net/pink-oyster-pleurotus-djamor-grain-spawn/).
[^ff-oyster-rtf]: [How to Grow Oysters from Ready to Fruit Blocks — Field & Forest Products](https://fieldforest.net/how-to-grow-oysters-from-ready-to-fruit-blocks/).
[^mycelia-djamor]: [M2708 Pleurotus djamor — Mycelia](https://mycelia.be/m2708-pleurotus-djamor/).
[^mm-pink]: [Pink Oyster (Pleurotus djamor) — Mushroom Mountain](https://mushroommountain.com/pink-oyster-pleurotus-djamor-main/).
[^icar-djamor-2022]: [Nayak et al., Economically viable Mushroom (Pleurotus djamor) farming in Uttarakhand — Indian Journal of Agricultural Sciences (ICAR), 2022](https://epubs.icar.org.in/index.php/IJAgS/article/view/124628).
[^nayak-2018]: [Nayak et al., Effect of drying parameters on water activity of pink oyster mushroom (Pleurotus djamor) powder — JPP, 2018](https://www.phytojournal.com/archives/2018/vol7issue2/PartAG/7-2-261-585.pdf).
[^tijer-morph-2023]: [Mala et al., Morphological characterization of some Pleurotus species — TIJER, 2023](https://tijer.org/tijer/papers/TIJER2306261.pdf).
[^freshpoint-pink]: [Pink Oyster Mushroom Produce Sheet — FreshPoint](https://www.freshpoint.com/archive/product-379/).
[^ns-pink-grain]: [Pink Oyster Mushroom Grain Spawn — North Spore](https://northspore.com/products/pink-oyster-mushroom-grain-spawn).
[^psu-resp]: [Farm Respiratory Hazards — Penn State Extension](https://extension.psu.edu/farm-respiratory-hazards).
[^ccohs-hp]: [Hypersensitivity Pneumonitis (Extrinsic Allergic Alveolitis) — CCOHS](https://www.ccohs.ca/oshanswers/diseases/CCOHS_alveolitis.pdf).
[^rcr-mwl-2018]: [Yalçın et al., Hypersensitivity Pneumonitis Caused by Oyster Mushrooms — Respiratory Case Reports, 2018](https://pdf.journalagent.com/respircase/pdfs/RCR_7_1_1_4.pdf).
