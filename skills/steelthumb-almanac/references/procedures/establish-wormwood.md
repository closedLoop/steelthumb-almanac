---
type: Procedure
title: Establish and Prune Wormwood
description: 'Propagating Artemisia absinthium by surface seed, cuttings, or division into lean dry full-sun beds, executing spring/June cutbacks above woody bases, deadheading, and preventing root rot.'
status: draft
sources:
- id: ncsu-wormwood
  title: Artemisia absinthium (Wormwood / Absinthe) — NC State Extension Gardener Plant Toolbox
  resource: https://plants.ces.ncsu.edu/plants/artemisia-absinthium/
- id: cornell-wormwood
  title: Wormwood (Artemisia absinthium) Growing Guide — Cornell University Home Gardening
  resource: http://www.gardening.cornell.edu/homegardening/scene6b34.html
- id: rhs-wormwood
  title: 'Artemisia absinthium (wormwood) — Royal Horticultural Society'
  resource: https://www.rhs.org.uk/plants/1625/artemisia-absinthium/details
- id: usfs-feis-artabs
  title: 'Artemisia absinthium (Absinth Wormwood) — USDA Forest Service FEIS'
  resource: https://research.fs.usda.gov/feis/species-reviews/artabs
- id: pmc7570121-wormwood
  title: 'Artemisia absinthium L.—Importance in the History of Medicine, Phytochemistry and Culinary Uses (Szopa et al., 2020)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/wormwood.md
  claims:
  - id: lean-sun-bed-and-propagation
    kind: recommendation
    statement: 'Plant wormwood in unfertilized, sharply drained gravel-loam at pH 6.0–7.0 under full sun, spacing plants 2–3 ft (up to 5 ft for vigorous North American clumps) apart via surface-pressed seed, softwood cuttings, or root divisions.'
    quantity:
      property: plant_spacing
      unit: m
      min: 0.6
      max: 1.5
      basis: '2–3 ft (0.6–0.9 m) standard Cornell clump spacing up to 5 ft (1.5 m) vigorous NC State border spacing'
    evidence:
    - source_id: cornell-wormwood
      relation: supports
      locator: Full sun, pH 6.0–7.0, spacing, and seed/division/cutting propagation
    - source_id: ncsu-wormwood
      relation: supports
      locator: Lean well-drained tolerance and 5 ft bed spacing
    - source_id: rhs-wormwood
      relation: supports
      locator: Compact garden dimensions (0.5–1.0 m)
  - id: dry-irrigation-management
    kind: recommendation
    statement: 'Withhold routine supplemental irrigation and heavy nitrogen once established, because excess soil water rapidly induces wormwood root rot and soggy crowns.'
    evidence:
    - source_id: ncsu-wormwood
      relation: supports
      locator: Drought/poor-soil tolerance vs wet-soil root rot susceptibility
    - source_id: pmc7570121-wormwood
      relation: supports
      locator: Section 2 excessive-irrigation root-rotting sensitivity
  - id: spring-cutback-and-seed-containment
    kind: recommendation
    statement: 'Shear overwintered plants back in spring or trim leggy growth by half in June while always retaining live lower buds above older woody stubs, divide thinning centers every 3–4 years, deadhead ripening flowers to curb invasive seeding, and keep modest buffer space around sensitive companion plants without relying on uniform allelopathic weed control.'
    evidence:
    - source_id: cornell-wormwood
      relation: supports
      locator: Spring/June half-cutback avoiding dead wood and 3–4 year division
    - source_id: ncsu-wormwood
      relation: supports
      locator: Spring tip pinching, deadheading, and noxious-weed escape caution
    - source_id: usfs-feis-artabs
      relation: supports
      locator: Species-selective allelopathy evidence (Hoffman & Hazlett 1977)
---

# Establish and Prune Wormwood

This procedure applies to [Wormwood](../crops/wormwood.md) (*Artemisia absinthium* L.) established for garden ornament or legal micro-dosed botanical cultivation.

## Step 1 — Select lean sun-drenched soil and propagate cleanly

<a id="lean-sun-bed-and-propagation"></a>*A. absinthium* collapses in wet, shaded, heavily composted vegetable beds. Choose an open **full-sun** bed (`>=6 h/day`) with porous sandy, gravelly, or loamy-clay soil near **`pH 6.0–7.0`**—skip manure and high-nitrogen fertilizers[^cornell-wormwood][^ncsu-wormwood].
- **Propagation:** Press tiny light-dependent seeds lightly onto moist grit/compost surface without burying (`Cornell`) for spring transplant, or take rooted crowns/divisions and softwood/semi-ripe cuttings when cloning a known chemotype or vigorous plant (`RHS` compact strains vs `NCSU` larger forms)[^cornell-wormwood][^ncsu-wormwood][^rhs-wormwood].
- **Spacing:** Space plants **`2–3 ft` (`0.6–0.9 m`)** on average lean beds, expanding toward **`5 ft` (`1.5 m`)** in long-summer North American soils where sprawling clumps reach `3–5 ft` diameter[^cornell-wormwood][^ncsu-wormwood].

## Step 2 — Water minimally to prevent crown rot

<a id="dry-irrigation-management"></a>Water seedlings just until taproots and woody crown roots anchor during early establishment, then transition to rain-fed dry management:
- Mature *A. absinthium* tolerates prolonged drought via silvery protective foliage hairs, whereas excessive irrigation or poorly drained low spots rapidly rot roots and crowns (`NCSU`, `Szopa et al. 2020`)[^ncsu-wormwood][^pmc7570121-wormwood].
- Check lower foliage wilt carefully before watering: yellowing wilt in damp soil signals **root rot**, not thirst—withhold water immediately and improve surface runoff.

## Step 3 — Spring/June cutback, crown division, and seed deadheading

<a id="spring-cutback-and-seed-containment"></a>Active pruning prevents *Artemisia absinthium* from becoming woody, sprawling, and weedy[^cornell-wormwood][^ncsu-wormwood]:
1. **Spring cleanup & tip pinch:** Wear light gloves (leaves can trigger mild contact dermatitis) and cut dead winter stalks cleanly back to fresh basal silvery buds as spring growth breaks, pinching shooting tips to encourage bushy lateral shoots[^ncsu-wormwood][^cornell-wormwood].
2. **June half-cutback (avoid bare wood):** If stems elongate or get floppy by early summer, shear top growth back by roughly one-half (`Cornell`) **above live green buds**, never cutting flush into bare grey woody stumps at soil level[^cornell-wormwood].
3. **Divide every `3–4 years` & deadhead:** Lift and split old clumps whose centers go bare in early spring, discarding dead core wood and replanting vigorous outer shoots (`Cornell`). Unless saving seed intentionally, shear off nodding yellow flower panicles before achenes ripen (`NCSU` flags self-seeding/noxious weed risk), and keep a practical cultivation gap around sensitive herbs while noting Hoffman & Hazlett's finding that allelopathy differs sharply by target species[^ncsu-wormwood][^usfs-feis-artabs].

[^ncsu-wormwood]: Artemisia absinthium — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/artemisia-absinthium/)
[^cornell-wormwood]: Wormwood (Artemisia absinthium) Growing Guide — Cornell University — [gardening.cornell.edu](http://www.gardening.cornell.edu/homegardening/scene6b34.html)
[^rhs-wormwood]: Artemisia absinthium | wormwood — Royal Horticultural Society — [rhs.org.uk](https://www.rhs.org.uk/plants/1625/artemisia-absinthium/details)
[^usfs-feis-artabs]: Artemisia absinthium FEIS Review — USDA Forest Service — [research.fs.usda.gov](https://research.fs.usda.gov/feis/species-reviews/artabs)
[^pmc7570121-wormwood]: Artemisia absinthium L. Phytochemistry and Culinary Uses — Szopa et al. (2020) — [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7570121/)
