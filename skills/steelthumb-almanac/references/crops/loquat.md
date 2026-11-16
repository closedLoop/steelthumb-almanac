---
type: Crop
title: Loquat
status: draft
sources:
  - id: grin_loquat
    title: 'USDA ARS GRIN-Global Taxon: Eriobotrya japonica (Thunb.) Lindl.'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=15602
  - id: uf_mg050
    title: 'UF/IFAS Extension MG050: Loquat Growing in the Florida Home Landscape'
    resource: https://ask.ifas.ufl.edu/publication/MG050/pdf
  - id: morton_loquat
    title: 'Purdue NewCROP / Morton: Fruits of Warm Climates - Loquat (Eriobotrya japonica)'
    resource: https://hort.purdue.edu/newcrop/morton/loquat.html
  - id: ncsu_loquat
    title: 'NC State Extension Gardener Plant Toolbox: Eriobotrya japonica'
    resource: https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
  - id: uf_nassau_fireblight
    title: 'UF/IFAS Nassau Extension: Loquat Fire Blight Diagnostics and Management'
    resource: https://blogs.ifas.ufl.edu/nassauco/2017/07/13/q-wrong-loquat/
  - id: lsu_fireblight
    title: 'LSU AgCenter Pub 3054: Fire Blight (Erwinia amylovora)'
    resource: https://www.lsuagcenter.com/profiles/bneely/articles/page1588789771065
  - id: ucipm_fireblight
    title: 'UC IPM: Fire Blight Management Guidelines'
    resource: https://ipm.ucanr.edu/home-and-landscape/fire-blight/
  - id: icraf_loquat
    title: 'CIFOR-ICRAF Agroforestree Database: Eriobotrya japonica'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: loquat-tree-vs-bloom-cold-split
      kind: descriptive
      statement: "Eriobotrya japonica wood survives winter drops to 8 to 12°F (-11 to -13°C), whereas fall-to-winter open flowers and developing fruitlets are killed below 26.6 to 28°F (-3 to -2°C; seeds die around 25°F causing fruit drop), so fruiting fails outside subtropical Zone 8b-10 warm-winter microclimates."
      quantity:
        property: flower and fruit freeze injury threshold
        unit: degF
        min: 26.6
        max: 28
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Climate mature 8-10°F vs flowers/fruit <27°F
        - source_id: morton_loquat
          relation: supports
          locator: Climate flower 26.6°F, seed 25°F, tree 12°F
        - source_id: ncsu_loquat
          relation: supports
          locator: Description 10°F tree vs <28°F flowers/fruit
    - id: loquat-pollination-group-variation
      kind: descriptive
      statement: "Many loquat cultivars are self-compatible (such as 'Mogi', 'Thales', and 'Akko 1'), while others ('Advance', 'Champagne', 'Akko 13', 'Golden Yellow') are self-infertile or gametophytically self-incompatible; even partially self-fertile trees gain higher fruit set and size with cross-pollination from compatible cultivars."
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Pollination self-compatible with cross-pollination benefit
        - source_id: morton_loquat
          relation: qualifies
          locator: Varieties & Pollination self-infertile cultivars & 10-17% cross gain
        - source_id: icraf_loquat
          relation: qualifies
          locator: Biology gametophytic self-incompatibility
    - id: loquat-spacing-mounding-no-late-n
      kind: recommendation
      statement: "Plant standard loquat trees 25 to 30 ft apart on well-drained soil (mounding 2 to 3 ft high where drainage is poor or water tables sit high), tip young vigorous shoots above 2 to 3 ft in years 1 and 2 to cap mature height around 6 to 12 ft, and withhold nitrogen fertilizer after August so lush shoots do not suppress fall bloom or invite fire blight."
      quantity:
        property: standard tree spacing
        unit: ft
        min: 25
        max: 30
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Planting spacing, mounding, tipping, and post-August N cutoff
        - source_id: morton_loquat
          relation: supports
          locator: Culture 25-30 ft standard vs quince dwarfing
    - id: loquat-cluster-thinning-size-boost
      kind: recommendation
      statement: "Hand-thin overly crowded terminal panicles from 20 to 30+ fruitlets down to 4 to 10 fruits per cluster (or 1 to 2 per cluster for extra-large Japanese selections such as 'Tanaka' and 'Mogi') early in fruit growth, increasing remaining individual fruit size by 25 to 100%."
      quantity:
        property: target fruits retained per panicle
        unit: fruits
        min: 4
        max: 10
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Thinning to 4-10 per terminal (+25-100% size)
        - source_id: morton_loquat
          relation: qualifies
          locator: Culture thinning ('Tanaka' 1, 'Mogi' 2 per cluster)
        - source_id: icraf_loquat
          relation: supports
          locator: Tree Management overbearing thinning
    - id: loquat-fire-blight-diagnosis-pruning
      kind: recommendation
      statement: "Inspect scorched blackened panicles, 'shepherd's crook' wilted twigs, clinging dead leaves, and sunken bark cankers oozing sticky droplets or reddish-brown internal bark streaking for Erwinia amylovora fire blight; avoid excess nitrogen and prune cleanly during dry weather back to a healthy branch junction 12 to 18 in (6 to 8+ in beyond internal bark flecking per UC IPM), disinfecting tools with 10% bleach during active spring blight cuts."
      evidence:
        - source_id: uf_nassau_fireblight
          relation: supports
          locator: Symptoms >60°F, 12-18 in cut, and 1:9 bleach
        - source_id: lsu_fireblight
          relation: supports
          locator: Fire Blight hosts (loquat), internal streaks, avoid excess N
        - source_id: ucipm_fireblight
          relation: qualifies
          locator: Branch-juncture cuts 6-8+ in below flecking & seasonal tool sterilization
        - source_id: ncsu_loquat
          relation: supports
          locator: Erwinia amylovora rain/insect vectoring
    - id: loquat-pick-tree-ripe-clip-clusters
      kind: recommendation
      statement: "Harvest loquats strictly after reaching nearly full to full cultivar color and sweetness on the tree (confirm by tasting one sample fruit)—green unripe loquats stay excessively acidic off-tree—and clip whole panicles first before individually trimming thick stalks so skin does not tear and rot."
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Harvesting color, taste test, and two-step clipping
        - source_id: morton_loquat
          relation: supports
          locator: Harvesting ~90 d from bloom, acid unripe fruit, tough stalk clipping
    - id: loquat-cold-storage-bagging-conflict
      kind: descriptive
      statement: "Refrigerate tree-ripe loquats promptly rather than storing at ambient temperatures (roughly 10 days ambient); UF/IFAS recommends ventilated plastic bags for several weeks of chilled home keeping, whereas Morton warns sealed polyethylene bags in prolonged cool storage can alter flavor and promote internal browning and fungal decay."
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Refrigerate in plastic bags several weeks
        - source_id: morton_loquat
          relation: contradicts
          locator: Keeping Quality polyethylene bag off-flavor & browning warning
    - id: loquat-amygdalin-seed-peel-caution
      kind: recommendation
      statement: "Always peel or cleanly pit loquats before eating or cooking and keep unripe fruit and seeds away from children and poultry: seeds and fruit skin contain cyanogenic glycoside amygdalin (hydrolyzing to hydrogen cyanide), linked to drowsiness in children eating unripe fruits and lethal poultry poisonings."
      evidence:
        - source_id: morton_loquat
          relation: supports
          locator: Toxicity child unripe ingestion, poultry seed poisoning, amygdalin
        - source_id: ncsu_loquat
          relation: supports
          locator: Low cyanogenic glycoside toxicity on cracked seeds
        - source_id: icraf_loquat
          relation: supports
          locator: Products Poison remove toxic seeds before cooking
---

# Loquat

Loquat (*Eriobotrya japonica* (Thunb.) Lindl.) is an evergreen subtropical pome-fruit tree in the Rosaceae native to southeastern China and long cultivated in Japan[^grin_loquat][^morton_loquat]. <a id="loquat-tree-vs-bloom-cold-split"></a>Its defining limitation is phenological frost mismatch: established foliage and woody trunks survive hard freezes down to **8–12°F (-11 to -13°C)**, yet woolly terminal panicles emerge in autumn and flower in winter, so blossoms and tiny fruitlets perish below **26.6–28°F (-3 to -2°C)** and young seeds die near **25°F**, dropping the crop outside mild-winter microclimates (USDA Zones 8b–10+)[^uf_mg050][^morton_loquat][^ncsu_loquat].

## Key growing, thinning, disease, harvest, and toxin guidance

- **Cultivar & pollination pairing:** <a id="loquat-pollination-group-variation"></a>Cultivars fall broadly into Chinese groups (thick orange skin/flesh, mid-to-late, shipping well, e.g., `'Tanaka'`, `'Thales'`/`'Gold Nugget'`) and Japanese groups (pale-yellow, juicy white-cream flesh, earlier, more perishable, e.g., `'Advance'`, `'Champagne'`, `'Early Red'`, `'Mogi'`)[^morton_loquat][^ncsu_loquat]. Self-fertility varies by cultivar (`'Mogi'`, `'Thales'`, `'Akko 1'` are self-fertile; `'Advance'`, `'Champagne'`, `'Akko 13'`, `'Golden Yellow'` require cross-pollination), and bee cross-pollination boosts set and fruit size even on self-compatible trees[^uf_mg050][^morton_loquat][^icraf_loquat].
- **Spacing, mounding, and late-summer nitrogen cutoff:** <a id="loquat-spacing-mounding-no-late-n"></a>Give standard trees 25–30 ft of open spacing on fast-draining soil—mounding 2–3 ft on wet ground—while pinching vigorous shoots >2–3 ft long in years 1–2 to keep fruiting crowns accessible at **6–12 ft** tall[^uf_mg050][^morton_loquat]. Stop nitrogen fertilization after August so fall shoots harden into flower panicles rather than vegetative flushes[^uf_mg050]. See [Establish Loquat](../procedures/establish-loquat.md).
- **Cluster thinning for fruit size:** <a id="loquat-cluster-thinning-size-boost"></a>Unthinned panicles set 20–30+ marble-sized fruits; hand-thinning clusters early down to **4–10 fruits per terminal** increases individual fruit weight/size by **25–100%** (Japanese orchard standards thin `'Mogi'` to 2 and `'Tanaka'` to 1 fruit per cluster for giant market grades)[^uf_mg050][^morton_loquat][^icraf_loquat]. See [Prune, Thin, and Check Fire Blight on Loquat](../procedures/prune-thin-loquat.md).
- **Fire blight diagnostics & regional sanitation rules:** <a id="loquat-fire-blight-diagnosis-pruning"></a>Watch humid springs (>60°F) for *Erwinia amylovora* fire blight: blackened flowers, crooked "shepherd's crook" shoots with clinging dry scorched leaves, sunken oozing bark cankers, and reddish internal bark streaks extending beyond obvious dieback[^uf_nassau_fireblight][^lsu_fireblight][^ncsu_loquat]. Avoid excess nitrogen and overhead bloom irrigation; prune during dry weather cutting 12–18 in below external blight (UF/LSU) or back to a branch juncture 6–8+ in below internal bark flecking without leaving stubs (UC IPM), disinfecting shears in 10% bleach between active spring cuts[^uf_nassau_fireblight][^lsu_fireblight][^ucipm_fireblight].
- **Tree-ripe harvest, two-step clipping, and bagging conflict:** <a id="loquat-pick-tree-ripe-clip-clusters"></a>Unlike bananas or pears, green loquats do not sweeten meaningfully after picking and remain harshly acidic—pick strictly at near-full to full color verified by tasting a sample fruit, clipping whole panicles before individually snag-trimming tough stalks so skins do not rip[^uf_mg050][^morton_loquat]. <a id="loquat-cold-storage-bagging-conflict"></a>Refrigerate promptly after ambient ~10-day limit narrows; note that UF/IFAS endorses home plastic-bag refrigeration for several weeks whereas Morton warns sealed polyethylene bags in extended cold storage can induce off-flavors, internal browning, and decay[^uf_mg050][^morton_loquat]. See [Harvest and Prepare Loquat](../procedures/harvest-loquat.md).
- **Amygdalin seed & peel caution:** <a id="loquat-amygdalin-seed-peel-caution"></a>Always remove seeds and peel fruit before cooking or serving to children and livestock: loquat seeds and skin contain cyanogenic glycoside **amygdalin** (yielding hydrogen cyanide if cracked/digested), with documented poultry fatalities and transient CNS drowsiness in children eating unripe fruits[^morton_loquat][^ncsu_loquat][^icraf_loquat].

Full evidence profiles live in [Loquat Research Sources](../sources/loquat-research.md).

## Quick reference

| Field | Guidance |
| :--- | :--- |
| Material | Chinese group (`'Tanaka'`, `'Thales'`/`'Gold Nugget'`, `'Wolfe'`) & Japanese group (`'Advance'`, `'Champagne'`, `'Early Red'`, `'Mogi'`) cultivars; self-fertile or paired cross-pollinators[^morton_loquat][^uf_mg050][^ncsu_loquat] |
| Site / Soil / pH | Full sun (light afternoon shade OK); fast-draining loam/sand/limestone (adaptable ~pH 5–8/alkaline per UF/NCSU vs. acid-preferring per ICRAF); Zones 8b–10 fruiting; blooms killed <26.6–28°F though wood survives 8–12°F[^uf_mg050][^morton_loquat][^ncsu_loquat][^icraf_loquat] |
| Planting / Spacing / Propagules | Space standards 25–30 ft (dwarf quince stock <8–12 ft); mound 2–3 ft on wet soil; check container stock against circling roots; veneer/cleft graft or air-layer (3% NAA) or fresh-moist seed (recalcitrant—do not dry)[^uf_mg050][^morton_loquat][^icraf_loquat] |
| Care / Pruning / Training & Sanitation | Tip shoots >2–3 ft in yrs 1–2 for 6–12 ft crown; no nitrogen after Aug; hand-thin clusters to 4–10 fruits (+25–100% size) or bag clusters against Caribbean fruit fly & purple sunburn[^uf_mg050][^morton_loquat] |
| Diagnostics / Investigate | Black blossoms + shepherd's-crook shoots + clinging scorched leaves + oozing cankers / under-bark red streaking = *Erwinia amylovora* fire blight (cut 12–18 in or 6–8+ in below internal flecking to healthy node; 10% bleach tools in spring) vs. circular purple skin blotch = sunburn[^uf_nassau_fireblight][^lsu_fireblight][^ucipm_fireblight][^morton_loquat] |
| Harvest & Postharvest / Preparation | Pick ONLY tree-ripe at full color after sample taste (~90 d after bloom; green stays sour); clip clusters then clip individual stalks to protect skin; eat raw peeled/pitted or cook seeded fruit into jam/pie/chutney[^uf_mg050][^morton_loquat] |
| Safety / Toxins / Lookalikes | Seeds & skin contain cyanogenic **amygdalin** (HCN risk if chewed/cracked); discard all seeds, avoid unripe fruit (child/poultry toxicity), and peel skin; strong bloom scent can trigger headaches in sensitive people[^morton_loquat][^ncsu_loquat][^icraf_loquat] |
| Sources / Gaps | Verified via GRIN, UF/IFAS MG050 & Nassau, LSU, UC IPM, Purdue NewCROP/Morton, NC State, CIFOR-ICRAF. Gap: replicated cold-storage humidity/film permeability bounds to reconcile UF bag storage vs. Morton browning reports. |

## References

[^grin_loquat]: USDA ARS GRIN-Global Taxon: *Eriobotrya japonica* (Thunb.) Lindl., https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=15602
[^uf_mg050]: UF/IFAS Extension HS5/MG050 (rev. 2023): *Loquat Growing in the Florida Home Landscape*, https://ask.ifas.ufl.edu/publication/MG050/pdf
[^morton_loquat]: Purdue NewCROP / Julia F. Morton, *Fruits of Warm Climates* — Loquat, https://hort.purdue.edu/newcrop/morton/loquat.html
[^ncsu_loquat]: NC State Extension Gardener Plant Toolbox: *Eriobotrya japonica*, https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
[^uf_nassau_fireblight]: UF/IFAS Nassau Extension (2017): *Q: What is wrong with my loquat?* (Fire Blight), https://blogs.ifas.ufl.edu/nassauco/2017/07/13/q-wrong-loquat/
[^lsu_fireblight]: LSU AgCenter Pub 3054: *Fire Blight*, https://www.lsuagcenter.com/profiles/bneely/articles/page1588789771065
[^ucipm_fireblight]: UC IPM: *Fire Blight Management Guidelines*, https://ipm.ucanr.edu/home-and-landscape/fire-blight/
[^icraf_loquat]: CIFOR-ICRAF Agroforestree Database: *Eriobotrya japonica*, https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
