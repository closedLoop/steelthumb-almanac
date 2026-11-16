---
type: Procedure
title: 'Harvest, Store, and Safely Prepare Loquat Fruit'
status: draft
sources:
  - id: uf_mg050
    title: 'UF/IFAS Extension MG050: Loquat Growing in the Florida Home Landscape'
    resource: https://ask.ifas.ufl.edu/publication/MG050/pdf
  - id: morton_loquat
    title: 'Purdue NewCROP / Morton: Fruits of Warm Climates - Loquat (Eriobotrya japonica)'
    resource: https://hort.purdue.edu/newcrop/morton/loquat.html
  - id: ncsu_loquat
    title: 'NC State Extension Gardener Plant Toolbox: Eriobotrya japonica'
    resource: https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
  - id: icraf_loquat
    title: 'CIFOR-ICRAF Agroforestree Database: Eriobotrya japonica'
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: harvest-loquat-tree-ripe-never-green
      kind: recommendation
      statement: Wait approximately 90 days from full bloom until loquats reach nearly full to full cultivar yellow-orange color and confirm eating sweetness by tasting one sample fruit before harvesting; green fruits do not ripen into sweet fruit after picking and remain harshly acid.
      quantity:
        property: bloom to harvest maturation time
        unit: d
        value: 90
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Pick nearly full to full color after tasting sample
        - source_id: morton_loquat
          relation: supports
          locator: Harvesting 90 d maturity and unripe excess acidity
    - id: harvest-loquat-clip-clusters-then-stems
      kind: recommendation
      statement: Harvest loquats with sharp clippers by cutting entire panicle clusters from branches first, then trimming individual thick tough fruit stalks individually rather than yanking berries off stems (pulling tears fragile skin and accelerates decay).
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Clip clusters then clip individual fruit
        - source_id: morton_loquat
          relation: supports
          locator: Harvesting stalk tearing caution
    - id: harvest-loquat-storage-plastic-conflict
      kind: descriptive
      statement: Use fresh loquats within about 10 days at ambient temperatures or chill gently; UF/IFAS recommends refrigerator storage in plastic bags for several weeks, whereas Morton reports prolonged cool storage in sealed polyethylene bags alters flavor and causes internal browning and mold.
      quantity:
        property: typical ambient keeping duration
        unit: d
        value: 10
      evidence:
        - source_id: uf_mg050
          relation: supports
          locator: Refrigerate in plastic bags several weeks
        - source_id: morton_loquat
          relation: contradicts
          locator: Keeping Quality ~10 d ambient & PE bag browning risk
    - id: harvest-loquat-peel-remove-amygdalin-seeds
      kind: recommendation
      statement: Peel skins and remove all 1 to 10 brown seeds cleanly before raw snacking or cooking into jam, pie, or spiced preserves because loquat seeds and peel contain cyanogenic glycoside amygdalin capable of causing hydrogen cyanide poisoning if chewed or crushed in quantity.
      evidence:
        - source_id: morton_loquat
          relation: supports
          locator: Toxicity amygdalin in seeds/peel & Food Uses
        - source_id: uf_mg050
          relation: supports
          locator: Eat without peel
        - source_id: ncsu_loquat
          relation: supports
          locator: Cyanogenic glycoside poison risk in seeds
        - source_id: icraf_loquat
          relation: supports
          locator: Poison remove seeds before cooking
  relations:
    - predicate: applies_to
      target: /crops/loquat.md
---

# Harvest, Store, and Safely Prepare Loquat Fruit

This procedure applies to [Loquat](../crops/loquat.md). Because loquats ripen non-climacterically with thick attached stalks and toxic amygdalin-bearing seeds, clipping method and full tree maturity govern quality and safety.

## 1. Pick strictly tree-ripe—never green

<a id="harvest-loquat-tree-ripe-never-green"></a>Loquat fruits typically mature about **90 days after full bloom** (February–May in Florida; April onward in California)[^uf_mg050][^morton_loquat]. Wait until skin shows full cultivar color—deep yellow to amber-orange depending on Japanese versus Chinese cultivar—and confirm sugar-acid balance by **tasting one fruit** before clearing a cluster[^uf_mg050]. Green or pale unripe loquats picked early will soften slightly yet never sweeten off the tree and carry excess acidity (plus higher unripe toxicity hazard)[^morton_loquat][^uf_mg050]. Slightly under-ripe sound fruit retains higher pectin exclusively if making cooked jelly, after seeds are pitted[^morton_loquat].

## 2. Two-step clipping to avoid torn skins

<a id="harvest-loquat-clip-clusters-then-stems"></a>
1. Cut intact whole fruit clusters off fruiting terminals with sharp secateurs or harvesting shears rather than yanking berries individually[^uf_mg050][^morton_loquat].
2. Gently set clusters in shaded padded crates and use clippers to snip individual thick, tough stems flush—pulling loquats off the pedicel rips a pocket of skin at the shoulder, letting *Diplodia* and *Aspergillus* fruit rots enter within hours[^uf_mg050][^morton_loquat].

## 3. Storage caveats & seed/peel preparation safety

- **Cooling window & bagging conflict:** <a id="harvest-loquat-storage-plastic-conflict"></a>Sound unbruised loquats hold around **10 days at ambient temperatures**[^morton_loquat]. Under refrigeration, UF/IFAS states home-grown fruit keeps several weeks in plastic bags[^uf_mg050], whereas Morton documents that sealed **polyethylene bags in prolonged cold storage alter flavor and trigger internal browning and fungal decay** (leaving shelf life at ~3 days upon removal)[^morton_loquat]. Best practice: cool loose or lightly vented unwashed fruit at shallow depth and eat or process promptly.
- **Peel and pit completely:** <a id="harvest-loquat-peel-remove-amygdalin-seeds"></a>Eat loquat flesh raw without skin or seeds, or simmer seeded halves into pies, sauces, spiced pickles, and jams[^uf_mg050][^morton_loquat]. Discard the thin tough peel and all 1–10 smooth brown seeds before cooking or feeding scraps—seeds and peels carry **amygdalin** (converting to HCN), with reported unripe-fruit intoxication in a child and lethal poultry poisonings from ingested seeds[^morton_loquat][^ncsu_loquat][^icraf_loquat].

## References

[^uf_mg050]: UF/IFAS Extension HS5/MG050 (rev. 2023): *Loquat Growing in the Florida Home Landscape*, https://ask.ifas.ufl.edu/publication/MG050/pdf
[^morton_loquat]: Purdue NewCROP / Julia F. Morton, *Fruits of Warm Climates* — Loquat, https://hort.purdue.edu/newcrop/morton/loquat.html
[^ncsu_loquat]: NC State Extension Gardener Plant Toolbox: *Eriobotrya japonica*, https://plants.ces.ncsu.edu/plants/eriobotrya-japonica/
[^icraf_loquat]: CIFOR-ICRAF Agroforestree Database: *Eriobotrya japonica*, https://apps.worldagroforestry.org/treedb/AFTPDFS/Eriobotrya_japonica.PDF
