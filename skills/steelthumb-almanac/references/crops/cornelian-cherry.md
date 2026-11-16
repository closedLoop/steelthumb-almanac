---
type: Crop
title: Cornelian Cherry
status: draft
sources:
  - id: grin_cornus
    title: 'USDA ARS GRIN-Global Taxon: Cornus mas L.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11563
  - id: rhs_cornus
    title: 'RHS Plant Selector: Cornus mas'
    resource: https://www.rhs.org.uk/plants/4399/cornus-mas/details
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
    - id: cornelian-cherry-winter-yellow-bloom-hardiness
      kind: descriptive
      statement: "Cornus mas blooms in late winter to very early spring (often March to early April) with tight clusters of bright yellow flowers emerging before foliage in USDA Zones 4 to 8; dormant flower buds endure down to -20°F and open blooms tolerate freezes to about 18°F, while specialized Andrena mining bees and honeybees pollinate."
      quantity:
        property: open bloom freeze tolerance
        unit: degF
        value: 18
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: Hardiness -20°F bud / 18°F open bloom & Zones 4-8
        - source_id: ncsu_cornus
          relation: supports
          locator: Late March-April bloom before foliage & Andrena bees
        - source_id: cornell_cornus
          relation: supports
          locator: Zones 4-8 and 2012 late-frost resilience
        - source_id: uf_cornus
          relation: qualifies
          locator: Chilling failure in mild Deep South except 'Spring Glow'
    - id: cornelian-cherry-slow-establishment-spacing
      kind: descriptive
      statement: "Cornelian cherry establishes and grows slowly as a multi-stemmed shrub or trained small tree taking roughly 4 years to begin yielding fruit; North American institutions report mature sizes of 15 to 25 ft tall by 12 to 20 ft wide (spacing specimens 12 to 24 ft apart or hedges at 10 ft), whereas UK RHS records a smaller 2.5 to 4 m garden spread."
      quantity:
        property: typical years to initial harvest
        unit: yr
        value: 4
      evidence:
        - source_id: psu_cornus
          relation: supports
          locator: Slow-growing 15-25 ft H x 15-20 ft W
        - source_id: morton_cornus
          relation: supports
          locator: Slow growth rate, Transplants well No, 20-25 x 15-20 ft
        - source_id: wisc_cornus
          relation: supports
          locator: "~4 years to fruit harvest"
        - source_id: ncsu_cornus
          relation: supports
          locator: 12-24 ft spacing
        - source_id: philly_cornus
          relation: supports
          locator: 10 ft hedge spacing & >=4 yr fruiting
        - source_id: rhs_cornus
          relation: qualifies
          locator: UK garden 2.5-4 m H x W
    - id: cornelian-cherry-two-cultivar-cross-pollination
      kind: recommendation
      statement: "Plant at least two genetically distinct fruiting cultivars (such as 'Pioneer', 'Elegant', 'Jolico', 'Bodacious', or 'Yellow') for reliable cross-pollination and heavier fruit set, because single Cornus mas trees are only partially self-fertile."
      quantity:
        property: minimum distinct fruiting cultivars
        unit: cultivars
        value: 2
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: Partial self-fertility & named fruiting cultivars
        - source_id: cornell_cornus
          relation: supports
          locator: Plant two varieties for pollination
        - source_id: philly_cornus
          relation: supports
          locator: Cross-pollination yield boost
    - id: cornelian-cherry-bare-root-vs-transplant-tension
      kind: recommendation
      statement: "Source dormant bare-root Cornus mas rather than leafed-out potted nursery stock to minimize transport foliar disease and transplant stress, keep young trees evenly mulched and watered in well-drained pH 5.5 to 7.5 soil away from de-icing salt, and expect settled mature specimens to resist moving poorly (despite UF/IFAS noting young plants transplant easily)."
      quantity:
        property: target soil pH
        unit: pH
        min: 5.5
        max: 7.5
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: pH 5.5-7.5 and bare-root preference
        - source_id: morton_cornus
          relation: qualifies
          locator: Transplants well No for established plants
        - source_id: uf_cornus
          relation: qualifies
          locator: Young plants transplant easily & low salt tolerance
        - source_id: psu_cornus
          relation: supports
          locator: Salt sensitivity & mulch drainage
    - id: cornelian-cherry-disease-diagnostic-tension
      kind: descriptive
      statement: "Monitor damp spring canopies for anthracnose-like dark leaf blotches, Botrytis cinerea blight on fading flowers, or swollen dogwood club gall midge shoot tips: while Penn State and Morton Arboretum rate Cornus mas strongly resistant to dogwood anthracnose and borers compared to C. florida, UW-Madison observed anthracnose losses on foliated potted stock and UF/IFAS advises cleaning fallen foliage and removing galls."
      evidence:
        - source_id: psu_cornus
          relation: supports
          locator: Strong dogwood anthracnose & borer tolerance
        - source_id: morton_cornus
          relation: supports
          locator: No serious pest/disease problems
        - source_id: wisc_cornus
          relation: contradicts
          locator: Dark leaf spots & Carandale anthracnose warning
        - source_id: uf_cornus
          relation: qualifies
          locator: Botrytis fading flower blight & club gall midge
    - id: cornelian-cherry-deep-maroon-softening-harvest
      kind: recommendation
      statement: "Leave dessert Cornelian cherries on the tree past the bright-red firm stage (when fruit stays tart and astringent—useful mainly for olive-style brining) until late summer when drupes turn deep dark-red or maroon and soften slightly, detaching easily onto spread ground sheets; pit elongated seeds cleanly before fresh eating, drying, preserves, or syrups."
      evidence:
        - source_id: wisc_cornus
          relation: supports
          locator: Firm bright-red vs deep-red softening aromatic stage
        - source_id: psu_cornus
          relation: supports
          locator: Astringent off tree vs sweetest just before/at drop
        - source_id: cornell_cornus
          relation: supports
          locator: Branch shaking onto ground sheets
        - source_id: philly_cornus
          relation: supports
          locator: Olive brining unripe vs falling/soft ripe & uses
---

# Cornelian Cherry

Cornelian cherry (*Cornus mas* L., syn. *C. mascula*, Cornaceae) is a slow-growing, exceptionally long-lived deciduous shrub or small tree native to central and southern Europe into western Asia and prized across USDA Zones 4–8 for heavy crops of cherry-like edible drupes[^grin_cornus][^philly_cornus][^wisc_cornus]. <a id="cornelian-cherry-winter-yellow-bloom-hardiness"></a>Before leaves emerge in late winter to early spring (often March to early April), bare branches erupt in showy yellow umbels[^ncsu_cornus][^philly_cornus]; dormant buds survive winters to **-20°F** and open blossoms endure **18°F** snaps while feeding early *Andrena* mining bees and honeybees[^wisc_cornus][^ncsu_cornus]. In mild Deep South Zone 8b+ winters lacking chilling hours, flowering fails except on low-chill cultivar `'Spring Glow'`[^uf_cornus].

## Key growing, pollination, diagnostic, and harvest guidance

- **Slow establishment & sizing:** <a id="cornelian-cherry-slow-establishment-spacing"></a>*Cornus mas* settles and expands slowly after planting, typically requiring about **4 years** before meaningful fruiting[^psu_cornus][^wisc_cornus][^philly_cornus]. Unpruned North American trees eventually reach 15–25 ft tall by 12–20 ft wide (space 12–24 ft apart as specimens, `'Golden Glory'` 8–10 ft upright, or 10 ft apart as dense hedges), whereas UK RHS lists compact garden dimensions of 2.5–4 m[^psu_cornus][^ncsu_cornus][^morton_cornus][^philly_cornus][^rhs_cornus].
- **Two-cultivar cross-pollination:** <a id="cornelian-cherry-two-cultivar-cross-pollination"></a>Single plants are only partially self-fertile; always plant **at least two genetically distinct fruiting cultivars** (e.g., `'Pioneer'`, `'Elegant'`, `'Jolico'`, `'Bodacious'`, or yellow-fruited `'Yellow'`/`'Flava'`) to achieve full fruit set[^wisc_cornus][^cornell_cornus][^philly_cornus].
- **Establishment & salt/transplant cautions:** <a id="cornelian-cherry-bare-root-vs-transplant-tension"></a>Plant in full sun to light shade on well-drained loam, clay, or sandy soils (`pH 5.5–7.5`, though alkaline clay is also tolerated), well clear of winter road/sidewalk salt spray[^wisc_cornus][^uf_cornus][^psu_cornus]. Order dormant bare-root stock or young container plants—while UF/IFAS remarks young nursery stock moves easily, Morton Arboretum flags *C. mas* as `Transplants well: No` once established, and UW-Madison recommends dormant bare-root plants over leafed-out potted stock[^wisc_cornus][^uf_cornus][^morton_cornus]. See [Establish Cornelian Cherry](../procedures/establish-cornelian-cherry.md).
- **Diagnostics — anthracnose vs. *Botrytis* & galls:** <a id="cornelian-cherry-disease-diagnostic-tension"></a>Penn State and Morton report strong resistance to dogwood anthracnose and borers compared with flowering dogwood (*Cornus florida*)[^psu_cornus][^morton_cornus], yet UW-Madison recorded anthracnose-like dark leaf spots and plant loss from foliated potted stock[^wisc_cornus], and UF/IFAS warns humid springs allow *Botrytis cinerea* to rot fading blooms onto leaves alongside crown canker in soggy ground and twig-tip dogwood club gall midge[^uf_cornus]. Prune out swollen shoot-tip galls promptly and avoid trunk mower wounds[^uf_cornus].
- **Deep dark-red/maroon softening harvest cue:** <a id="cornelian-cherry-deep-maroon-softening-harvest"></a>Do not eat fresh drupes when merely bright red and firm—at that stage they are sharply tart and astringent (suited to Mediterranean olive-style brining)[^psu_cornus][^wisc_cornus][^philly_cornus]. Wait until late summer when fruits deepen to **dark crimson-maroon and soften noticeably to gentle touch or start dropping**, then shake limbs onto clean sheets and extract the elongated single stone before eating fresh or making jams, syrups, sauces, wine, or dried fruit[^wisc_cornus][^psu_cornus][^cornell_cornus][^philly_cornus]. See [Harvest and Prepare Cornelian Cherry](../procedures/harvest-cornelian-cherry.md) and [Cornelian Cherry Research Sources](../sources/cornelian-cherry-research.md).

## Quick reference

| Field | Guidance |
| :--- | :--- |
| Material | Named fruiting cultivars in >=2 distinct clones (`'Pioneer'`, `'Elegant'`, `'Jolico'`, `'Bodacious'`, `'Yellow'`, narrow `'Golden Glory'`, low-chill `'Spring Glow'`)[^wisc_cornus][^morton_cornus][^uf_cornus] |
| Site / Soil / pH | Full sun to part shade; Zones 4–8 (dormant buds -20°F, bloom tolerates 18°F); well-drained loam/clay/sand, pH 5.5–7.5 (tolerates alkaline if drained); salt-sensitive[^wisc_cornus][^psu_cornus][^uf_cornus] |
| Planting / Spacing / Propagules | Order dormant bare-root plants (transplant poorly once large); space 12–24 ft specimen (10 ft hedge); slow woody start (~4 yr to first crop); propagate June–Aug greenwood cuttings or graft; seed needs 90–120 d warm + 90–120 d cold stratification[^wisc_cornus][^ncsu_cornus][^morton_cornus][^philly_cornus] |
| Care / Pruning / Training & Sanitation | Mulch shallowly to moderate drought; train single trunk (gradually clear basal suckers) or leave natural multi-stem; prune minimal deadwood or shear hedge right after yellow bloom finishes (late-winter severe pruning reduces flower display)[^psu_cornus][^ncsu_cornus][^uf_cornus][^morton_cornus] |
| Diagnostics / Investigate | Wet-spring dark flower/leaf spots = *Botrytis* or nursery anthracnose (avoid leafed-out wet stock, rake fallen leaves); swollen terminal shoot tips = club gall midge (prune immediately); soggy crown decline = wet-soil crown canker[^wisc_cornus][^uf_cornus][^psu_cornus] |
| Harvest & Postharvest / Preparation | Late-summer harvest: firm bright-red = sour/astringent (olive-brining only); wait for deep dark-red/maroon + softening/drop and shake onto tarps/sheets; chill/dry/process quickly and remove single tight stone[^wisc_cornus][^psu_cornus][^cornell_cornus][^philly_cornus] |
| Safety / Toxins / Lookalikes | Fruit flesh non-toxic; remove hard elongated pit before processing/serving; distinguish early yellow winter flowers from non-edible *Forsythia* (opposite hollow/chambered pith, dry capsules) and *Cornus florida*[^uf_cornus][^psu_cornus] |
| Sources / Gaps | Verified across GRIN, RHS, UW-Madison CIAS, Penn State, Cornell Small Farms, NC State, UF/IFAS ENH352, Morton Arboretum, and POP. Gap: controlled Brix/titratable acidity harvest metrics and cold-storage days by cultivar. |

## References

[^grin_cornus]: USDA ARS GRIN-Global Taxon: *Cornus mas* L., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11563
[^rhs_cornus]: RHS Plant Selector: *Cornus mas*, https://www.rhs.org.uk/plants/4399/cornus-mas/details
[^wisc_cornus]: UW-Madison CIAS: *Cornelian Cherry*, https://uncommonfruit.cias.wisc.edu/cornelian-cherry/
[^psu_cornus]: Penn State Extension: *When Corneliancherry Dogwood Blooms, Spring Is Not Far Behind*, https://extension.psu.edu/when-corneliancherry-dogwood-blooms-spring-is-not-far-behind
[^cornell_cornus]: Cornell Small Farms: *Uncommon Fruits with Commercial Potential*, https://smallfarms.cornell.edu/2013/03/uncommon-fruits-with-commercial-potential/
[^ncsu_cornus]: NC State Extension Gardener Plant Toolbox: *Cornus mas*, https://plants.ces.ncsu.edu/plants/cornus-mas/
[^uf_cornus]: UF/IFAS Extension ENH352: *Cornus mas: Cornelian-Cherry*, https://journals.flvc.org/edis/en/article/download/141190/146310/290022
[^morton_cornus]: The Morton Arboretum: *Cornelian-cherry dogwood (Cornus mas)*, https://mortonarb.org/plant-and-protect/trees-and-plants/cornelian-cherry-dogwood/
[^philly_cornus]: Philadelphia Orchard Project: *Cornelian Cherry Plant Info Sheet*, https://www.phillyorchards.org/wp-content/uploads/2019/12/Cornelian-Cherry-Plant-Info-Sheet-.pdf
