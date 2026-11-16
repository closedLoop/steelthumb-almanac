---
type: Crop
title: 'Passionfruit: Purple vs. Yellow Passiflora edulis Selection, Trellising, Pollination, and Drop Harvest'
description: 'Evidence-backed cultivation overview for Passiflora edulis covering purple (f. edulis) vs. yellow (f. flavicarpa) botanical forms, grafted rootstock establishment, heavy 8-10 ft trellising, carpenter-bee/hand cross-pollination, pruning trade-offs, diagnostics, and fallen-fruit safety.'
status: draft
sources:
- id: grin_pf
  title: 'Passiflora edulis Sims - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26962'
- id: nparks_pf
  title: 'Passiflora edulis Sims - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3332'
- id: uh_aec345
  title: 'Passion Fruit Culture in Hawaii (Circular 345, UH Cooperative Extension)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf'
- id: fshs_morton_pf
  title: 'Yellow Passionfruit Ideal for Florida Home Gardens (Proc. Fla. State Hort. Soc. 80:320-330)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/100313/96281'
- id: fshs_knight_pf
  title: 'Characters Needed for Commercially Successful Passion Fruit (Proc. Fla. State Hort. Soc. 105:280-282)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/92925/89114/0'
- id: morton_pf
  title: 'Fruits of Warm Climates: Passionfruit (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/passionfruit.html'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pf-botanical-forms
    kind: descriptive
    statement: 'Passiflora edulis separates commercially into purple passionfruit (P. edulis f. edulis), adapted to cooler subtropics and uplands (400-3,000 ft in Hawaii, 2,000-4,000 ft in India) with green stems, sweeter lower-acid pulp, black seeds, and largely self-fertile morning blooms, versus tropical lowland yellow passionfruit (P. edulis f. flavicarpa), with reddish-purple stems, deep purple corona bases, brown seeds, higher acid and roughly fourfold yield potential, and afternoon blooms.'
    applicability:
      conditions: 'Subtropical highlands vs. tropical lowlands'
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Botanical forms, elevation, and floral opening times'
    - source_id: morton_pf
      relation: supports
      locator: 'Varieties and Climatic Adaptation sections'
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'pp. 320-324 (purple vs. yellow productivity)'
    - source_id: grin_pf
      relation: supports
      locator: 'Taxon details: Passiflora edulis Sims'
  - id: pf-soil-ph
    kind: recommendation
    statement: 'Passionfruit tolerates diverse well-drained soils, with Morton recommending pH 6.5-7.5 and liming strongly acid sites, while sharp drainage is mandatory because waterlogging and puddling drive Pythium root rot and early vine death.'
    applicability:
      conditions: 'Field plantings on mineral soils'
    quantity:
      property: soil_pH
      unit: pH
      min: 6.5
      max: 7.5
    evidence:
    - source_id: morton_pf
      relation: supports
      locator: 'Soil section (pH 6.5-7.5)'
    - source_id: uh_aec345
      relation: qualifies
      locator: 'Soils and drainage section (Pythium root rot)'
    - source_id: nparks_pf
      relation: supports
      locator: 'Culture Requirements (full sun, well-drained)'
  - id: pf-vine-lifespan
    kind: descriptive
    statement: 'Field-grown Passiflora edulis plantations typically remain commercially productive for 3-6 years before viral woodiness, soil-borne wilt, or nematode decline justifies replanting.'
    applicability:
      conditions: 'Warm tropical and subtropical trellised plantings'
    quantity:
      property: productive_lifespan
      unit: yr
      min: 3
      max: 6
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Orchard longevity and disease decline'
    - source_id: fshs_knight_pf
      relation: supports
      locator: 'pp. 280-282 (3-6 yr plantation cycle)'
    - source_id: morton_pf
      relation: supports
      locator: 'Yield and life span section'
  - id: pf-unripe-cyanogenic-safety
    kind: recommendation
    statement: 'Passionfruit pulp contains cyanogenic glycosides at their highest concentration in very young unripe green fruit before declining to safe trace levels as fruit matures and drops; consume only fully ripened fruit and discard unripe green pulp.'
    applicability:
      conditions: 'Human consumption and home extraction'
    evidence:
    - source_id: morton_pf
      relation: supports
      locator: 'Food Uses and Toxicity section'
---
<a id="pf-botanical-forms"></a>**Passionfruit** (*Passiflora edulis* Sims, family Passifloraceae) is a vigorous woody tendril-climbing vine prized for aromatic seed-aril pulp rather than dry sweetness alone.[^grin_pf][^nparks_pf] Growing guides divide *P. edulis* into two distinct botanical forms: cooler-adapted **purple passionfruit** (*P. edulis* f. *edulis*) with clear green stems, black seeds, sweeter lower-acid juice, and dawn-to-noon flowers, and warmer **yellow passionfruit** (*P. edulis* f. *flavicarpa*) with reddish-purple stems, deep purple corona bases, brown seeds, acidic heavy-yielding juice (~4x purple yield under Hawaiian conditions), and afternoon-to-night flowers.[^uh_aec345][^fshs_morton_pf][^morton_pf]

Because yellow passionfruit is strongly self-incompatible while purple cultivars are vulnerable to *Fusarium* wilt and nematodes, getting **botanical form, rootstock/pollination pairing, trellis strength, and drop-harvest hygiene** right decides whether vines stay productive across their typical <a id="pf-vine-lifespan"></a>3–6 year plantation window.[^uh_aec345][^fshs_morton_pf][^fshs_knight_pf][^morton_pf]

## Quick Reference

| Aspect | Summary Guidance | Linked Guides & Primary Anchors |
| :--- | :--- | :--- |
| **Material** | *Passiflora edulis* f. *edulis* (cool subtropical/highland, mostly self-fertile, *Fusarium*/nematode-susceptible) vs. *P. edulis* f. *flavicarpa* (tropical lowland, self-incompatible cross-pollinated, wilt-resistant rootstock); plus self-fertile red/purple hybrids such as `'Possum Purple'` where carpenter bees are scarce.[^uh_aec345][^fshs_morton_pf][^fshs_knight_pf] | [Establish Passionfruit](../procedures/establish-passionfruit.md) |
| **Site, Soil & pH** | Full sun with windbreak protection; <a id="pf-soil-ph"></a>`pH 6.5–7.5` preferred (lime strongly acidic soils); sharp drainage mandatory—standing water triggers *Pythium splendens* root rot; avoid regions >85 in annual rain without raised ridges. Young vines tolerate only brief light frost unless the lower 3 ft stem is insulated.[^morton_pf][^uh_aec345][^fshs_morton_pf][^nparks_pf] | [Establish Passionfruit](../procedures/establish-passionfruit.md) |
| **Planting & Trellis** | Graft purple scions onto *Fusarium*-resistant yellow rootstock with graft union well above soil and mulch; keep vegetative cuttings strictly virus-indexed (PeSV/PaCV/CMV spread by cuttings). Build stout 8–10 ft trellises with braced 10 ft posts buried 3 ft and 8–9 gauge wire carrying >= 300 lb per 20 ft span; space 10–20 ft in-row x 10–11 ft between rows.[^uh_aec345][^fshs_morton_pf][^frontiers_med_2026] | [Establish Passionfruit](../procedures/establish-passionfruit.md) |
| **Pollination & Pruning** | Flowers form singly at terminal current-season leaf axils. Yellow *flavicarpa* blooms ~noon–10 PM and needs compatible cross-pollen delivered by heavy carpenter bees (*Xylocopa* spp.) or hand brushes; purple blooms dawn–noon. Never spray while blooms are open. Renewal-prune post-harvest or early active spring growth—preserving South African data where unpruned vines outyielded pruned vines ~35% in years 3–4.[^uh_aec345][^morton_pf] | [Prune, Pollinate, and Harvest Passionfruit](../procedures/harvest-passionfruit.md) |
| **Diagnostics (`Investigate`)** | Concentric red-brown leaf rings & sunken brown peel lesions -> *Alternaria* brown spot; sudden wilt & rotted feeder roots -> *Pythium*/collar injury or *Fusarium* (own-rooted purple); thick bumpy woody rinds & mottled shoots -> aphid-borne woodiness virus; stunted narrow curled terminal leaves -> broad mites vs. leaf-underside red spider mites; cratered immature peel scars -> fruit fly sting or coreid stinkbug.[^uh_aec345][^fshs_morton_pf] | [Harvest Diagnostics](../procedures/harvest-passionfruit.md#investigate) |
| **Harvest & Storage** | ~70 days bloom-to-drop in warm climates. Gather naturally dropped fruit off weed-free ground 1–2x/week (wrinkled skin = concentrated flavor; 10–20% weight loss + rot if left on soil). Regional contrast: India/Israel often vine-pick purple fruit at full color break to beat ground rot, but never pick green unripe fruit. Hold in ventilated open crates, never sealed bags.[^uh_aec345][^fshs_morton_pf][^morton_pf] | [Prune, Pollinate, and Harvest Passionfruit](../procedures/harvest-passionfruit.md) |
| **Safety & Toxins** | <a id="pf-unripe-cyanogenic-safety"></a>Unripe green pulp contains elevated cyanogenic glycosides that decline to safe trace levels by natural drop/ripeness; eat only fully colored/fallen ripe fruit and discard unripe green arils.[^morton_pf] | [Safety Caution](../procedures/harvest-passionfruit.md#pf-cyanogenic-harvest-safety) |
| **Sources & Gaps** | 7 HTTP 200 primary sources covering Hawaii, Florida, USDA-ARS, NParks, Morton, and 2026 Mediterranean pathology; key open gaps remain cultivar-level *flavicarpa* S-allele incompatibility tables, container root-volume trials, and multi-site pruning-yield reconciliations. | [Passionfruit Research Notes](../sources/passionfruit-research.md) |

## Knowledge Architecture

- **Establishment & Structural Support:** [Establish Passionfruit: Purple vs. Yellow Selection, Rootstock, Drainage, and 8-10 ft Trellising](../procedures/establish-passionfruit.md) covers grafted vs. own-rooted forms, site drainage, collar protection against mechanical mower injury, and high-load post-and-wire construction.
- **Seasonal Management, Diagnostics & Harvest:** [Prune, Pollinate, and Harvest Passionfruit: Renewal Pruning, Carpenter-Bee Cross-Pollination, Diagnostics, and Drop Harvest](../procedures/harvest-passionfruit.md) covers open-flower timing, manual vs. carpenter-bee pollination, the pruning-yield research split, diagnostic symptoms, drop vs. vine-pick rules, and cyanogenic safety.
- **Source Ledger & Evidence Gaps:** [Passionfruit Research and Evidence Notes](../sources/passionfruit-research.md) summarizes primary citations, documented regional/agronomic conflicts, and remaining verification gaps.

[^grin_pf]: USDA-ARS GRIN-Global Taxonomy, *Passiflora edulis* Sims (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=26962`).
[^nparks_pf]: NParks Flora & Fauna Web, *Passiflora edulis* Sims (`https://www.nparks.gov.sg/florafaunaweb/flora/3/3/3332`).
[^uh_aec345]: E. K. Akamine et al., *Passion Fruit Culture in Hawaii* (UH Cooperative Extension Circular 345) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf`).
[^fshs_morton_pf]: Julia F. Morton, *Yellow Passionfruit Ideal for Florida Home Gardens* (*Proc. Fla. State Hort. Soc.* 80:320-330, 1967) (`https://journals.flvc.org/fshs/en/article/download/100313/96281`).
[^fshs_knight_pf]: Robert J. Knight, Jr., *Characters Needed for Commercially Successful Passion Fruit* (*Proc. Fla. State Hort. Soc.* 105:280-282, 1992) (`https://journals.flvc.org/fshs/en/article/download/92925/89114/0`).
[^morton_pf]: Julia F. Morton, *Fruits of Warm Climates: Passionfruit* (Purdue NewCROP) (`https://hort.purdue.edu/newcrop/morton/passionfruit.html`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
