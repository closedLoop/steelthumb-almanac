---
type: Procedure
title: 'Establish, Train, and Prune Slow-Growing Cornelian Cherry'
status: draft
sources:
  - id: wisc_cornus
    title: 'UW-Madison CIAS: Cornelian Cherry'
    resource: https://uncommonfruit.cias.wisc.edu/cornelian-cherry/
  - id: psu_cornus
    title: 'Penn State Extension: When Corneliancherry Dogwood Blooms, Spring Is Not Far Behind'
    resource: https://extension.psu.edu/when-corneliancherry-dogwood-blooms-spring-is-not-far-behind
  - id: cornell_cornus
    title: 'Cornell Small Farms: Uncommon Fruits with Commercial Potential (Cornelian Cherry)'
    resource: https://smallfarms.cornell.edu/2013/03/uncommon-fruits-with-commercial-potential/
  - id: ncsu_cornus
    title: 'NC State Extension Gardener Plant Toolbox: Cornus mas'
    resource: https://plants.ces.ncsu.edu/plants/cornus-mas/
  - id: uf_cornus
    title: 'UF/IFAS Extension ENH352: Cornus mas (Cornelian-Cherry)'
    resource: https://journals.flvc.org/edis/en/article/download/141190/146310/290022
  - id: morton_cornus
    title: 'The Morton Arboretum: Cornelian-cherry dogwood (Cornus mas)'
    resource: https://mortonarb.org/plant-and-protect/trees-and-plants/cornelian-cherry-dogwood/
  - id: philly_cornus
    title: 'Philadelphia Orchard Project: Cornelian Cherry (Cornus mas) Plant Info Sheet'
    resource: https://www.phillyorchards.org/wp-content/uploads/2019/12/Cornelian-Cherry-Plant-Info-Sheet-.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: establish-cornelian-cherry-paired-cultivars
      kind: recommendation
      statement: "Plant at least two distinct fruiting cultivars (such as 'Pioneer', 'Elegant', 'Jolico', 'Bodacious', or 'Yellow') spaced 12 to 24 ft apart for specimen trees or 10 ft apart as fruiting hedges because single cultivars set fruit poorly without cross-pollination."
      quantity:
        property: specimen tree spacing
        unit: ft
        min: 12
        max: 24
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: Two-cultivar cross-pollination & named selections
        - source_id: cornell_cornus
          relation: supports
          locator: Two varieties needed for pollination
        - source_id: ncsu_cornus
          relation: supports
          locator: 12-24 ft spacing
        - source_id: philly_cornus
          relation: supports
          locator: 10 ft hedge spacing
    - id: establish-cornelian-cherry-dormant-bare-root-mulch
      kind: recommendation
      statement: "Purchase dormant bare-root stock rather than leafed-out potted nursery stock to reduce anthracnose/foliar pathogen transfer, plant in full sun to part shade in well-drained loam or clay soil (pH 5.5 to 7.5) away from de-icing salt, mulch to support root establishment during its slow early years, and choose a permanent site (large established specimens transplant poorly)."
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: Dormant bare-root recommendation & pH 5.5-7.5
        - source_id: morton_cornus
          relation: supports
          locator: Slow growth, Transplants well No, urban clay drainage
        - source_id: uf_cornus
          relation: supports
          locator: Mulch for roots & low aerosol salt tolerance
        - source_id: psu_cornus
          relation: supports
          locator: Salt sensitivity & drainage
    - id: establish-cornelian-cherry-postbloom-pruning
      kind: recommendation
      statement: "Expect slow early growth and keep pruning minimal once established; either remove basal suckers gradually to reveal exfoliating single-trunk bark or maintain a multi-stemmed hedge, scheduling structural cuts or shearing immediately after spring yellow blooms fade (note dormant late-winter cuts trim existing flower buds)."
      evidence:
        - source_id: morton_cornus
          relation: supports
          locator: Prune in spring after flowering
        - source_id: psu_cornus
          relation: supports
          locator: Multi-stem vs single-trunk & hedge tolerance
        - source_id: ncsu_cornus
          relation: supports
          locator: Remove suckers for tree form
        - source_id: philly_cornus
          relation: qualifies
          locator: Minimal late-winter dormant pruning option
    - id: establish-cornelian-cherry-seed-vs-cutting-propagation
      kind: recommendation
      statement: "Propagate named fruiting cultivars by July to August greenwood or semi-hardwood cuttings or grafting rather than seed; seedlings take years to bear variable fruit and require 90 to 120 days of warm moist stratification followed by 90 to 120 days of cold stratification to break double dormancy."
      quantity:
        property: warm-plus-cold seed stratification total
        unit: d
        min: 180
        max: 240
      evidence:
        - source_id: philly_cornus
          relation: supports
          locator: Propagation greenwood July/Aug & 90-120 d warm + 90-120 d cold seed stratification
        - source_id: ncsu_cornus
          relation: supports
          locator: Semi-hardwood/hardwood cuttings or grafting
  relations:
    - predicate: applies_to
      target: /crops/cornelian-cherry.md
---

# Establish, Train, and Prune Slow-Growing Cornelian Cherry

This procedure applies to [Cornelian Cherry](../crops/cornelian-cherry.md). Because *Cornus mas* is slow-growing and long-lived (`100+ years`), thoughtful permanent siting, bare-root inspection, and two-cultivar pairing pay dividends over decades.

## 1. Site preparation and cultivar pairing

- <a id="establish-cornelian-cherry-paired-cultivars"></a>Choose **at least two genetically distinct fruiting cultivars**—for instance `'Pioneer'`, `'Elegant'`, `'Jolico'`, `'Bodacious'`, or `'Yellow'`—because solitary shrubs are only partially self-fertile[^wisc_cornus][^cornell_cornus][^philly_cornus]. Space specimens **12 to 24 ft apart** for full canopies (or ~10 ft apart for an edible hedge)[^ncsu_cornus][^philly_cornus]. Avoid planting standard cold-temperate cultivars in freeze-free subtropical lowlands unless using low-chill `'Spring Glow'`[^uf_cornus].
- <a id="establish-cornelian-cherry-dormant-bare-root-mulch"></a>Provide full sun (>=6 h) to light afternoon shade in well-drained loam, sandy, or even clay soil around **pH 5.5 to 7.5**, well away from road or driveway de-icing salt runoff[^wisc_cornus][^psu_cornus][^uf_cornus][^morton_cornus]. Because mature established specimens resent moving (`Transplants well: No` per Morton Arboretum despite young whips moving reasonably well per UF/IFAS), treat the planting hole as permanent[^morton_cornus][^uf_cornus].

## 2. Bare-root planting, slow establishment patience, and moisture

1. **Buy dormant bare-root stock when possible:** Following dark leaf-spot and anthracnose nursery issues noted in upper Midwest trials, UW-Madison advises dormant bare-root stock over foliated summer pots[^wisc_cornus].
2. **Mulch and water steadily during slow early years:** Spread organic mulch over the root zone (off the bark) and irrigate consistently through dry summers so slow-developing woody roots establish without marginal leaf scorch—do not mistake slow first- and second-year shoot extension (~4 years total to first crop) for poor health[^psu_cornus][^uf_cornus][^wisc_cornus][^philly_cornus]. Guard trunks carefully against mower and trimmer wounds that invite trunk canker[^uf_cornus].

## 3. Minimal pruning, form training, and diagnostics

<a id="establish-cornelian-cherry-postbloom-pruning"></a>
- **Multi-stemmed shrub or single trunk:** Leave basal stems for dense fruiting hedges, or cleanly remove basal suckers gradually over early years if training a small single-trunk tree to showcase scaly exfoliating bark[^psu_cornus][^ncsu_cornus][^uf_cornus].
- **When to prune:** Because late-winter dormant cuts remove already-formed yellow flower buds (even though light deadwood cleanup while dormant is benign), time structural shaping or hedge shearing **in early spring right after yellow flowers fade**[^morton_cornus][^philly_cornus].
- **Diagnostic check:** If spring leaves show wet dark blotches after flower drop (*Botrytis* petal blight or leaf spot), rake fallen debris cleanly; if shoot tips swell abnormally into galls (dogwood club gall midge), snip galls out immediately[^uf_cornus].

## 4. Vegetative vs. seed propagation

<a id="establish-cornelian-cherry-seed-vs-cutting-propagation"></a>Named fruiting cultivars do not come true from seed. Root **greenwood or semi-hardwood cuttings in July or August** (which succeed more reliably than dormant hardwood cuttings) or graft onto seedling rootstock[^philly_cornus][^ncsu_cornus]. Only use seed for rootstocks: break double dormancy with **90 to 120 days warm, moist stratification followed by 90 to 120 days cold stratification** (180–240 days total)[^philly_cornus].

## References

[^wisc_cornus]: UW-Madison CIAS: *Cornelian Cherry*, https://uncommonfruit.cias.wisc.edu/cornelian-cherry/
[^psu_cornus]: Penn State Extension: *When Corneliancherry Dogwood Blooms, Spring Is Not Far Behind*, https://extension.psu.edu/when-corneliancherry-dogwood-blooms-spring-is-not-far-behind
[^cornell_cornus]: Cornell Small Farms: *Uncommon Fruits with Commercial Potential*, https://smallfarms.cornell.edu/2013/03/uncommon-fruits-with-commercial-potential/
[^ncsu_cornus]: NC State Extension Gardener Plant Toolbox: *Cornus mas*, https://plants.ces.ncsu.edu/plants/cornus-mas/
[^uf_cornus]: UF/IFAS Extension ENH352: *Cornus mas: Cornelian-Cherry*, https://journals.flvc.org/edis/en/article/download/141190/146310/290022
[^morton_cornus]: The Morton Arboretum: *Cornelian-cherry dogwood (Cornus mas)*, https://mortonarb.org/plant-and-protect/trees-and-plants/cornelian-cherry-dogwood/
[^philly_cornus]: Philadelphia Orchard Project: *Cornelian Cherry Plant Info Sheet*, https://www.phillyorchards.org/wp-content/uploads/2019/12/Cornelian-Cherry-Plant-Info-Sheet-.pdf
