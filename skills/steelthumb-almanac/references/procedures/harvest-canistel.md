---
type: Procedure
title: Harvesting, Latex Cleanup, and Off-Tree Ripening of Canistel (Pouteria campechiana)
description: >-
  Distinguish mature firm yellow-orange vs green-peel 'Fitzpatrick' harvest readiness, prevent
  on-tree stem-end splitting and fragile-skin bruising, clear white Sapotaceae latex, and soften
  fruits 3-10 days at 24-28 °C.
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/canistel.md
  claims:
    - id: harvest-canistel-color-and-stem-split-gate
      kind: recommendation
      statement: >-
        Clip firm, fully colored yellow-orange canistels—recognizing that recommended cultivar
        'Fitzpatrick' (like 'Ross') stays greenish-yellow even when horticulturally mature—with
        secateurs before softening on the tree, because delaying past firm color-break or exposing
        hanging fruit to cold drops causes stem-end splitting and preharvest drop.
      applicability:
        conditions: >-
          Unlike brown-scurf sapodilla (which needs a peel-scratch test) or olive-green black
          sapote (which cues off calyx lift), Sapotaceae canistel trades scurf for thin fragile skin
          with visible yellow-orange transition on standard clones.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.5 & Table 1 (Firm yellow-orange pick; Fitzpatrick greenish-yellow; stem-end splitting)'
        - source_id: morton_canistel
          relation: supports
          locator: 'Section Harvesting (Pick mature-hard before soft drop; fragile thin skin)'
    - id: harvest-canistel-latex-cushioning-and-ripening
      kind: recommendation
      statement: >-
        Leave short stem stubs to limit oozing white Sapotaceae latex—draining or wiping stem sap
        off intact fruits—pad shallow trays to guard easily torn/bruised skins, and hold fruit
        3-10 days at 24-28 °C (76-82 °F) until uniformly soft and custard-mealy; refrigerate ripe
        fruit only several days and remove glossy chestnut seeds before serving carotenoid-rich pulp.
      quantity:
        property: off-tree ripening duration
        min: 3.0
        max: 10.0
        unit: d
      applicability:
        conditions: >-
          Ambient ripening temperature target 24-28 °C (76-82 °F); yields ~1,004.35 ug/g DW
          beta-carotene plus violaxanthin/zeta-carotene, 58 mg ascorbic acid, and 3.7 mg niacin per
          100 g.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.5-6 (3-10 d at 24-28 °C, stem-end latex, short fridge holding)'
        - source_id: morton_canistel
          relation: supports
          locator: 'Sections Harvesting & Food Uses (Thin bruised skin, gummy latex chicle adulteration, vitamins)'
        - source_id: pmc_sapotaceae_review
          relation: supports
          locator: 'Sec. 3.1 (Pouteria campechiana laticifer resin exudates)'
        - source_id: pmc_canistel_carotenoids
          relation: supports
          locator: 'PMC11464659 (Beta-carotene 1,004.35 ug/g DW & egg-yolk carotenoid matrix)'
sources:
  - id: edis_canistel
    resource: https://journals.flvc.org/edis/en/article/download/116113/114290
  - id: morton_canistel
    resource: https://hort.purdue.edu/newcrop/morton/canistel.html
  - id: pmc_sapotaceae_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
  - id: pmc_canistel_carotenoids
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
---

# Harvesting, Latex Cleanup, and Off-Tree Ripening of Canistel (*Pouteria campechiana*)

This postharvest procedure applies to [Canistel](../crops/canistel.md) (*Pouteria campechiana*, Sapotaceae). While closely related to [Sapodilla](../crops/sapodilla.md) and sharing white gummy latex[^pmc_sapotaceae_review], canistel replaces brown peel scratching with thin yellow-orange peel maturation (`with critical green-skin cultivar exceptions`) and splits open on the tree if harvested too late[^edis_canistel][^morton_canistel].

## 1. Cultivar-Aware Pick Timing and Stem-Split Prevention

<a id="harvest-canistel-color-and-stem-split-gate"></a>
1. **Color cue on standard cultivars**: Clip fruit **firm-hard** as soon as green skin turns evenly **yellow-orange** on `'Fairchild #1'`, `'Oro'`, or `'Trompo'`[^edis_canistel].
2. **Cultivar exception (`'Fitzpatrick'`)**: Remember that recommended `'Fitzpatrick'` (alongside unrecommended `'Ross'`) stays **greenish-yellow** when fully mature; use full size, slight yellowing glow, and sample maturity rather than waiting for deep orange, or fruit will soften and rupture on the branch[^edis_canistel].
3. **Avoid tree ripening and cold-snap drops**: Leaving mature fruit on the branch until soft—or exposing hanging yellow fruit to cold drops—causes **stem-end splitting** and spoiled groundfall[^edis_canistel][^morton_canistel]. Clip stems neatly with handheld secateurs (`keep canopy at 3.1–3.7 m`) rather than pulling or shaking[^edis_canistel].

## 2. Latex Drainage, Delicate Handling, and Warm Ripening

<a id="harvest-canistel-latex-cushioning-and-ripening"></a>
1. **Control sticky Sapotaceae latex**: Stems and unripe skins weep abundant white gummy latex (`historically used to adulterate chicle`)[^edis_canistel][^morton_canistel][^pmc_sapotaceae_review]. Clip a short stem stub (`~1 cm`), stand fruit stem-down briefly on cloth/paper to drain, and wipe clean before packing so sticky resin does not gum up adjacent thin skins or peeling knives[^edis_canistel][^morton_canistel].
2. **Protect thin fragile peel**: Line crates/baskets with clean padding and lay clipped fruits in a single layer; thin skin tears and bruises far more easily than hard immature [sapodilla](../crops/sapodilla.md)[^morton_canistel].
3. **Warm ambient ripening (`24–28 °C` / `76–82 °F`)**: Hold firm-mature picks **`3–10 days`** until evenly soft like a baked potato or hard-boiled egg yolk (`under-ripe milky hard picks stay astringent and gummy`)[^edis_canistel][^morton_canistel]. Ripe fruit delivers `58 mg` ascorbic acid, `3.7 mg` niacin (`Morton`), and `1,004.35 ug/g` DW beta-carotene alongside violaxanthin and zeta-carotene (`PMC11464659`)[^morton_canistel][^pmc_canistel_carotenoids].
4. **Seed removal and brief cold holding**: Refrigerate fully softened fruit for only **a few/several days**; slice and scoop flesh away from the `1–5` sharp-tipped glossy chestnut seeds (`retaining seeds strictly for immediate sowing if propagating rootstock`)[^edis_canistel][^morton_canistel].

[^edis_canistel]: UF/IFAS Extension HS1049, *Canistel Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116113/114290
[^morton_canistel]: Morton (1987), *Fruits of Warm Climates*: Canistel, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/canistel.html
[^pmc_sapotaceae_review]: PubMed Central PMC12609538, Comparative Mesoamerican Sapotaceae laticifer review, https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
[^pmc_canistel_carotenoids]: PubMed Central PMC11464659, Carotenoid profile of *Pouteria campechiana*, https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
