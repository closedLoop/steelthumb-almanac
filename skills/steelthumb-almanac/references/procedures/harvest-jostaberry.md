---
type: Procedure
title: Harvest Jostaberry
description: 'Harvesting thornless Ribes x nidigrolaria: color and softness shift to dark purple-black (2-3x red currant size), 4 to 8 quarts/bush yields, 2 to 4 week bush hang window, sensory contrast vs blackcurrant/gooseberry, and unwashed 31-32 F cold-chain proxy.'
status: draft
sources:
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: osu_anr0162
  title: 'Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio'
  resource: https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio
- id: nhbugs_wpbr
  title: 'NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust'
  resource: https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust
- id: umaine_4135
  title: 'University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables'
  resource: https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jostaberry.md
  claims:
  - id: harv-jst-color-softness
    kind: descriptive
    statement: 'Harvest jostaberries once fruit doubles to triples red currant size (small grape dimensions), darkens from reddish-black to glossy deep purple-black, and softens subtly to touch without strong blackcurrant musky odor.'
    evidence:
    - source_id: csu_7005
      relation: supports
      locator: '2-3x red currant size, reddish-black to black softness cue'
    - source_id: ui_bul855
      relation: supports
      locator: 'Medium-to-dark purple skin and mild flavor without sharp blackcurrant aroma'
    - source_id: osu_anr0162
      relation: supports
      locator: 'Grape-sized berries ripening sweeter than gooseberry for fresh and preserve uses'
    - source_id: nhbugs_wpbr
      relation: contradicts
      locator: 'Notes blackish jostaberry fruit can taste bland compared to sharply tart gooseberries'
  - id: harv-jst-yield-hang
    kind: descriptive
    statement: 'Mature thornless jostaberry bushes yield about 4 to 8 quarts per shrub and hold ripe berries on branches cleanly for 2 to 4 weeks, picking easily in 3-to-5-berry clusters or gooseberry-style passes.'
    quantity:
      property: on-bush-ripe-hang-window
      unit: wk
      min: 2
      max: 4
    applicability:
      conditions: 'Bird-netted ripe bushes held in dry summer conditions before softening into shriveling'
    evidence:
    - source_id: csu_7005
      relation: supports
      locator: '4 to 8 quarts per mature bush yield benchmark'
    - source_id: ui_bul855
      relation: supports
      locator: '2 to 4 week on-bush holding and thornless gooseberry-style harvest ease'
  - id: harv-jst-cold-handling
    kind: recommendation
    statement: 'Keep picked jostaberries unwashed in shallow cool pints until use and chill quickly toward Ribes cold-storage conditions of 31 to 32 F and 90 to 95% RH (1 to 4 week Ribes fresh proxy window; strip cooking stems to avoid grassy off-flavors).'
    quantity:
      property: cold-storage-temperature
      unit: degF
      min: 31
      max: 32
    applicability:
      conditions: 'Unwashed fresh Ribes proxy storage conditions (exact R. x nidigrolaria controlled-storage duration curve unmeasured in UMaine #4135)'
    evidence:
    - source_id: csu_7005
      relation: supports
      locator: 'Long fresh shelf life and postharvest quality when cooled dry'
    - source_id: umaine_4135
      relation: qualifies
      locator: 'Currants (1-4 wk) and gooseberries (3-4 wk) stored at 31-32 F and 90-95% RH as closest Ribes proxy'
    - source_id: ui_bul855
      relation: supports
      locator: 'Do not wash until ready to eat/process; remove cooked stems to prevent grassy flavor'
---

# Harvest Jostaberry

Ripeness discrimination, staggered picking, sensory comparison, and cold handling linked to the [jostaberry crop profile](../crops/jostaberry.md).

## 1. Visual Color, Softness & Flavor Reality Check

<a id="harv-jst-color-softness"></a>Jostaberry ripens midsummer right alongside or slightly before main gooseberries (`following blackcurrants`)[^ui_bul855]:

- **Visual cue:** berries hang in short `3–5` fruit clusters (`never long pendulous redcurrant strigs`), swelling **`2–3×` larger than red currants** (`reaching small table-grape diameter`) and shifting from firm green/reddish-black to **glossy deep purple-black**[^csu_7005][^ui_bul855][^osu_anr0162]. Wait until berries **soften noticeably to the touch** (`reddish-black early fruit keeps unpleasantly high acidity unless sweetened for jam/pie`)[^csu_7005].
- **Honest palate expectation (`conflicting extension evaluations`):** Unlike [blackcurrant](../crops/blackcurrant.md), jostaberry omits the strong foxy/musky aroma many fresh eaters find pungent, and Ohio (`OSU ANR-0162`) plus Minnesota (`UMN`) note sweeter fresh palatability than standard gooseberries[^ui_bul855][^osu_anr0162]. At the same time, New Hampshire regulatory profiles describe blackish jostaberry fruit as **"bland flavor"**, so taste one berry off your own bush before harvesting the whole crop—cooks expecting bracing tart acidity often blend jostaberry with red currant or gooseberry for punchier jam[^nhbugs_wpbr][^csu_7005].

## 2. Thornless Picking & Prolonged Bush Hang

<a id="harv-jst-yield-hang"></a>- **Quick thornless picking:** because stems carry zero nodal spines, hands slide smoothly right into fruiting clusters (`picking individually as single berries or pinching short clusters cleanly into shallow 1/2–1 pint flats`) without leather gloves or thorn-punctured skins[^ui_bul855][^csu_7005].
- **Yield & hanging tolerance:** well-established bushes produce **`4–8 quarts` per plant** (`CSU 7.005`) and allow remarkably relaxed timing—ripe berries **hang cleanly on branches for `2–4 weeks`** (`longer than brittle over-ripe blackcurrants`) until harvested in 1–3 passes[^csu_7005][^ui_bul855]. Cover ripening bushes with bird netting if robins or waxwings begin sampling darkening clusters.

## 3. Dry Handling, Stems & Cold Storage Proxy

1. <a id="harv-jst-cold-handling"></a>**Refrigerate completely unwashed (`UI BUL 855`):** water inside vented clamshells accelerates grey mold; rinse gently right before eating or simmering[^ui_bul855].
2. **Cool toward `31–32 °F` (`0 °C`), `90–95% RH` (`CSU` / `UMaine` proxy):** Colorado State highlights jostaberry's notably **long fresh shelf life**[^csu_7005]. Because UMaine Bulletin `#4135` does not break out *Ribes × nidigrolaria* separately, apply the shared *Ribes* cold-chain benchmark (`31–32 °F`, `90–95% RH`, keeping `currants` `1–4 weeks` and `gooseberries` `3–4 weeks` above `30.0 °F` freezing) as the closest conservative holding window[^umaine_4135].
3. **Kitchen stem rule (`UI BUL 855`):** if pressing raw juice, attached tiny stems need not be picked out beforehand, **whereas if stewing or heating fruit before straining, strip off green stems first** so boiled stems do not impart a harsh grassy off-flavor to jams or sauces[^ui_bul855].

[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^osu_anr0162]: [Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio](https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio).
[^nhbugs_wpbr]: [NHBugs (UNH / NH Dept of Agriculture) — White Pine Blister Rust](https://www.nhbugs.org/damaging-insects-diseases/white-pine-blister-rust).
[^umaine_4135]: [University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf).
