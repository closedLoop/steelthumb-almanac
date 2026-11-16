---
type: Procedure
title: 'Harvest and Prepare Sweet Cicely (Myrrhis odorata)'
description: Pre-harvest hemlock lookalike check, foliage picking with umbel deadheading for continuous tender leaves, sweet green 12–25 mm spindle seed harvesting, and culinary anethole use.
status: draft
sources:
  - id: cornell_myrrhis
    title: 'Cornell Home Gardening — Sweet Cicely (Myrrhis odorata)'
    resource: 'http://www.gardening.cornell.edu/homegardening/sceneb847.html'
  - id: mu_g6470
    title: 'University of Missouri Extension G6470 — Growing Herbs at Home'
    resource: 'https://extension.missouri.edu/publications/g6470'
  - id: gobotany_myrrhis
    title: 'Native Plant Trust Go Botany — Myrrhis odorata (L.) Scop.'
    resource: 'https://gobotany.nativeplanttrust.org/species/myrrhis/odorata/'
  - id: botsoc_scot
    title: 'Botanical Society of Scotland — Myrrhis odorata (Sweet Cicely)'
    resource: 'https://botsoc.scot/2022/04/10/plant-of-the-week-11th-april-2022-sweet-cicely-myrrhis-odorata/'
  - id: foraging_sweet_cicely
    title: 'Foraging Course Company — Sweet Cicely (Myrrhis odorata) Identification'
    resource: 'https://www.foragingcoursecompany.co.uk/post/foraging-guide-sweet-cicely'
  - id: ncsu_conium
    title: 'NC State Extension Plant Toolbox — Poison Hemlock (Conium maculatum)'
    resource: 'https://plants.ces.ncsu.edu/plants/conium-maculatum/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sweet-cicely.md
  claims:
    - id: harvest-sweet-cicely-leaf-deadhead
      kind: recommendation
      statement: 'Snip soft ferny sweet cicely leaves from early spring through frost—pre-bloom spring leaves hold peak sweet flavor—and deadhead flower umbels promptly after ornamental bloom or green seed harvest to sustain fresh basal foliage and limit prolific self-seeding.'
      evidence:
        - source_id: cornell_myrrhis
          relation: supports
        - source_id: foraging_sweet_cicely
          relation: supports
        - source_id: mu_g6470
          relation: supports
    - id: harvest-sweet-cicely-green-seeds-roots
      kind: recommendation
      statement: 'Verify sweet aniseed scent, hairy unspotted green stems, and white leaf splodges before any harvest (excluding smooth purple-spotted Conium maculatum); pick crisp, deeply ridged 12–25 mm unripe green spindle fruits for sweet salads, syrups, or stewed tart fruits, harvest young crisp roots similarly, or direct-sow dark brown dry autumn seed fresh.'
      quantity:
        property: spindle_fruit_length
        unit: mm
        min: 12
        max: 25
      evidence:
        - source_id: gobotany_myrrhis
          relation: supports
        - source_id: foraging_sweet_cicely
          relation: supports
        - source_id: mu_g6470
          relation: supports
        - source_id: botsoc_scot
          relation: supports
        - source_id: cornell_myrrhis
          relation: supports
        - source_id: ncsu_conium
          relation: qualifies
---

This harvest and preparation procedure covers safe lookalike verification, leaf cutting and flower deadheading, green spindle-pod picking, and anethole culinary sweetening for [Sweet cicely](../crops/sweet-cicely.md) (*Myrrhis odorata*).

## Mandatory Pre-Harvest Safety Check

Never harvest naturalized or volunteer umbels near field margins or ditches without verifying all four traits against poison hemlock (*Conium maculatum*)[^ncsu_conium][^foraging_sweet_cicely]:
- **Odor:** Unmistakably sweet aniseed (never foul/mousy).
- **Stems:** Circular, hollow, green, covered in downy hairs (`zero` smooth purple blotches).
- **Leaves:** Soft hairy 2–3× pinnate triangles often bearing irregular whitish/grey splodges (`never` glossy hairless uniform dark green).
- **Fruits:** Elongated `12–25 mm` grooved spindle mericarps with persistent apical styles (`never` small knobby ovoid hemlock seeds).

## Harvest & Culinary Preparation

<a id="harvest-sweet-cicely-leaf-deadhead"></a>
1. **Cut leaves anytime; deadhead spent umbels for summer regrowth:** Harvest tender leaves lightly from first spring flush onwards—Foraging Course Company notes foliage flavor peaks cleanly *before* flowering spikes elongate[^foraging_sweet_cicely][^mu_g6470]. Once early white spring umbels fade (or right after stripping green unripe pods), shear stalks low cleanly; Cornell emphasizes that **deadheading flowers encourages continuous fresh tender leaves** and keeps aggressive autumn self-seeding within bounds[^cornell_myrrhis]. Add finely chopped fresh leaves strictly at the end of gentle cooking or toss raw in mixed spring salads, avoiding prolonged vigorous boiling that mutes aroma[^foraging_sweet_cicely].

<a id="harvest-sweet-cicely-green-seeds-roots"></a>
2. **Pick green `12–25 mm` spindle fruits crisp in early summer:** Before `12–25 mm` deeply grooved pods harden and darken into winter-black woody seeds, snap vivid green crunchy "seeds" right off the umbels[^gobotany_myrrhis][^mu_g6470][^foraging_sweet_cicely]. Chop or bruise bright green pods and fresh leaves directly into stewing rhubarb, gooseberries, currants, or sharp apples to sweeten acidity naturally (`BotSoc Scot`, `Foraging Course Company`), infuse sweet syrups, creams, or liqueurs, or nibble one or two crisp green pods raw like natural anise candy[^botsoc_scot][^foraging_sweet_cicely].
3. **Young roots & autumn propagation seed:** Thin young side crowns for sweet crunchy anise-flavored roots eaten raw or braised lightly[^foraging_sweet_cicely]. Reserve only one or two healthy umbels on wanted beds if collecting hard dark brown-black autumn seeds for immediate outdoor replanting[^cornell_myrrhis].

---
[^cornell_myrrhis]: [Cornell Home Gardening — Sweet Cicely](http://www.gardening.cornell.edu/homegardening/sceneb847.html)
[^mu_g6470]: [MU Extension G6470 — Growing Herbs at Home](https://extension.missouri.edu/publications/g6470)
[^gobotany_myrrhis]: [Native Plant Trust Go Botany — *Myrrhis odorata*](https://gobotany.nativeplanttrust.org/species/myrrhis/odorata/)
[^botsoc_scot]: [Botanical Society of Scotland — Sweet Cicely](https://botsoc.scot/2022/04/10/plant-of-the-week-11th-april-2022-sweet-cicely-myrrhis-odorata/)
[^foraging_sweet_cicely]: [Foraging Course Company — Sweet Cicely Identification](https://www.foragingcoursecompany.co.uk/post/foraging-guide-sweet-cicely)
[^ncsu_conium]: [NC State Extension Plant Toolbox — Poison Hemlock (*Conium maculatum*)](https://plants.ces.ncsu.edu/plants/conium-maculatum/)
