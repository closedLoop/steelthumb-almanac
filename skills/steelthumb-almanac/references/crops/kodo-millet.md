---
type: Crop
title: Kodo millet / varagu
description: Indian field grain guidance with maturity cues and an explicitly incomplete food-processing
  route.
status: draft
sources:
- id: iimr-kodo
  title: 'Recommended package of practices: Kodo millet — ICAR-IIMR, undated'
  resource: https://www.millets.res.in/technologies/3-Recommended_Package_of_Practices-Kodo_Millet.pdf
- id: tnau-kodo
  title: Kodo millet (Varagu) — TNAU, undated
  resource: https://agritech.tnau.ac.in/agriculture/minormillets_varagu.html
- id: kodo-review
  title: 'Kodo poisoning: cause, science and management — Deepika et al., online 2021, journal issue 2022'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9206982/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Kodo millet is Paspalum scrobiculatum.
    applicability:
      conditions: ICAR-IIMR Indian kodo-millet field guidance; undated package, cultivar to be selected
        locally.
    evidence:
    - source_id: iimr-kodo
      relation: supports
      locator: PDF p. 1, title
  - id: name
    kind: descriptive
    statement: TNAU uses Varagu for kodo millet.
    applicability:
      conditions: Tamil Nadu crop terminology.
    evidence:
    - source_id: tnau-kodo
      relation: supports
      locator: Heading
  - id: foods
    kind: descriptive
    statement: The review records kodo grain in idli, dosa, chapathi and pongal.
    applicability:
      conditions: Deepika et al. review of Indian kodo millet; food-use context, not recipes or a processing
        validation.
    evidence:
    - source_id: kodo-review
      relation: supports
      locator: Introduction
---

# Kodo millet / varagu

<a id="identity"></a>
Kodo millet is Paspalum scrobiculatum.[^iimr-kodo]

<a id="name"></a>
TNAU uses Varagu for kodo millet.[^tnau-kodo]

<a id="foods"></a>
The review records kodo grain in idli, dosa, chapathi and pongal.[^kodo-review]

Use labeled cultivated kodo seed and retain the cultivar and supplier. Common names alone are insufficient for seed selection. This collection covers mature grain; forage, wild collection, microgreens and certified seed production require separate evidence.

## Quick reference

| Decision | Scoped guidance |
| --- | --- |
| Season | [Monsoon route](../procedures/sow-and-maintain-kodo-millet.md#season); calendar belongs to the stated Indian regions |
| Site | [Drainage and soil](../procedures/sow-and-maintain-kodo-millet.md#soil); light hours and container geometry unresolved |
| Seed / spacing | [Line rate](../procedures/sow-and-maintain-kodo-millet.md#rate) and [layout](../procedures/sow-and-maintain-kodo-millet.md#layout); retain alternative Tamil Nadu spacing separately |
| Depth | [Manual’s depth](../procedures/sow-and-maintain-kodo-millet.md#depth) |
| Weeds | [Early hand-weeding](../procedures/sow-and-maintain-kodo-millet.md#weed) |
| Water / nutrition | [Drainage response](../procedures/sow-and-maintain-kodo-millet.md#drain); local irrigation amount and nutrient plan required |
| Abnormal panicles | [Smut symptom check](../procedures/sow-and-maintain-kodo-millet.md#smut); seek diagnosis before selecting treatment |
| Harvest | [Brown, drying panicles](../procedures/harvest-kodo-millet.md#ripe), then [cut near ground](../procedures/harvest-kodo-millet.md#cut) |
| Grain use | [Drying, dehulling and contamination decisions](../procedures/harvest-kodo-millet.md#hull) remain incomplete |
| Timing / yield | No universal maturity date or household yield adopted |
| Other systems | Pots, bags, greenhouse, hydroponic, aquaponic, aeroponic and microgreen routes unassessed |

[Establish and maintain](../procedures/sow-and-maintain-kodo-millet.md) · [Harvest](../procedures/harvest-kodo-millet.md) · [Sources](../sources/kodo-millet-research.md).

Food-use history does not resolve an individual harvest’s suitability for eating. Wider regional calendars, cultural preparations and climates remain research targets. No supplied garden outcomes or verified performance exist for this draft.


[^iimr-kodo]: [Recommended package of practices: Kodo millet — ICAR-IIMR, undated](https://www.millets.res.in/technologies/3-Recommended_Package_of_Practices-Kodo_Millet.pdf).
[^tnau-kodo]: [Kodo millet (Varagu) — TNAU, undated](https://agritech.tnau.ac.in/agriculture/minormillets_varagu.html).
[^kodo-review]: [Kodo poisoning: cause, science and management — Deepika et al., online 2021, journal issue 2022](https://pmc.ncbi.nlm.nih.gov/articles/PMC9206982/).
