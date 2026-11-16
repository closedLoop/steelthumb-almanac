---
title: 'Harvest, Dry, and Roast Chicory Root'
type: Procedure
status: draft
categories:
- root-and-allium
- procedure
summary: Lift autumn root chicory cleanly without snapping narrow taproot tips, store cool or frozen, scrub free of soil, cube/dice 3–10 mm, dehydrate safely, and direct-fire roast into caffeine-free chicory tea or chicory coffee.
updated: '2026-11-14'
sources:
- id: ndsu-sbreb-chicory-2018
  title: 'Chicory Agronomy & Harvest Guide (Frahm, Peters & Tvedt 2018, NDSU/SBREB)'
  resource: https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf
  license: Institutional publication
- id: cwalina-2022-poland
  title: 'Yield, quality and foliar health of root chicory under nitrogen fertilization (Cwalina-Ambroziak et al. 2022)'
  resource: https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264
  license: CC-BY
- id: balzarini-2018-drying
  title: 'Effect of convective and vacuum drying on quality of chicory roots (Balzarini et al. 2018)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6133863/
  license: CC-BY
- id: wei-2016-roasting
  title: 'Flavor-active and Maillard chemicals formed in roasted chicory (Wei et al. 2016)'
  resource: https://pages.uoregon.edu/chendon/coffee_literature/old_literature/2016%20J.%20Agric.%20Food%20Chem.,%20Chemicals%20in%20roasted%20chicory.pdf
  license: Institutional publication
- id: wu-2017-uiuc
  title: 'Effects of chicory root roasting conditions on chemical and sensory properties (Wu 2017, UIUC)'
  resource: https://www.ideals.illinois.edu/items/103497/bitstreams/328917/data.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/chicory-root.md
  claims:
  - id: harvest-chicory-autumn-lifting
    kind: recommendation
    statement: Defoliate tops cleanly and lift chicory roots from late September through early November (October 10–20 in Central Europe)—not earlier in summer, because root dry matter and biomass nearly double from September to mid-November (~29–32% dry matter)—modifying sugarbeet lifters with narrower scrubber chains and softer grab rolls so slender deep taproot tips do not snap or fall through.
    applies_when: Scheduling mechanical or hand-fork digging of full-season root chicory.
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: cwalina-2022-poland
      relation: supports
  - id: harvest-chicory-cold-storage-and-wash
    kind: recommendation
    statement: Store intact roots before processing either indoors under cold potato-style ventilation above freezing or outdoors in actively ventilated frozen-root piles, then pressure-wash or scrub every soil pocket cleanly from crown crevices before peeling/trimming and cutting uniform cubes or dice (~3–10 mm).
    applies_when: Holding autumn harvests and preparing clean roots for drying.
    quantity:
      property: root_dice_size
      unit: mm
      min: 3
      max: 10
    evidence:
    - source_id: ndsu-sbreb-chicory-2018
      relation: supports
    - source_id: balzarini-2018-drying
      relation: qualifies
    - source_id: wu-2017-uiuc
      relation: qualifies
  - id: harvest-chicory-drying-protocols
    kind: recommendation
    statement: Dehydrate washed cubed roots evenly—either via 60–80 °C convective hot air (0.2–0.7 m/s) for practical bulk drying or 60 °C vacuum drying (~25 mmHg) when maximizing phenolic retention, lighter color, and rehydration—taking dried dice below storage moisture before roasting.
    applies_when: Drying fresh washed root pieces prior to storage or beverage roasting.
    quantity:
      property: convective_drying_temperature
      unit: degC
      min: 60
      max: 80
    evidence:
    - source_id: balzarini-2018-drying
      relation: supports
  - id: harvest-chicory-roast-regimes
    kind: recommendation
    statement: Direct-fire roast crisp ~3 mm dried chicory dice according to beverage style—either strong-fire short chicory tea (11–45 min up to 118–167 °C, dropping brew pH from ~5.5 to 4.1) or medium-fire long chicory coffee (13–55 min up to 100–173 °C, pH ~3.9, optionally tossed with ~0.9 kg fat/oil per 50 kg per Belgian tradition)—converting inulin and sugars into rotundone, sotolon, dihydromaltol, and maltol in a naturally caffeine-free roast.
    applies_when: Dry thermal roasting of dehydrated chicory root dice.
    quantity:
      property: roast_end_temperature
      unit: degC
      min: 100
      max: 173
    evidence:
    - source_id: wei-2016-roasting
      relation: supports
    - source_id: wu-2017-uiuc
      relation: supports
---

# Harvest, Dry, and Roast Chicory Root

This procedure covers autumn lifting, postharvest storage, washing, dehydration, and controlled beverage roasting for [Root Chicory](../crops/chicory-root.md) (*Cichorium intybus* var. *sativum*), distinct from vernalizing and dark-forcing roots for [Forced Witloof Chicory](../crops/chicory-forcing.md).

## Autumn Lifting Window & Lifter Setup

<a id="harvest-chicory-autumn-lifting"></a>
1. **Wait for late-autumn root bulking:** Delay harvest into **late September through early November** (typically **October 10–20** in Polish trials), because root yield and carbohydrate accumulation **nearly double between September and mid-November**, finishing around **29–32% dry matter** [^ndsu-sbreb-chicory-2018] [^cwalina-2022-poland].
2. **Protect brittle taproot tips:** Strip leafy tops cleanly without gouging root shoulders (leaving clean solid crowns) [^ndsu-sbreb-chicory-2018]. On garden beds, loosen deeply along the row side with a digging fork before pulling vertically. On mechanized farms, adapt sugarbeet harvesters with **narrower scrubber chains and softer grab rolls**, because *var. sativum* roots are thinner and deeper than sugarbeets and snap or drop through wide beet chains [^ndsu-sbreb-chicory-2018].

## Short-Term Root Storage, Washing & Dicing

<a id="harvest-chicory-cold-storage-and-wash"></a>
1. **Hold roots cold or freeze-ventilated:** If processing is staggered over winter, either store freshly dug roots indoors in cold potato-style climate-controlled bins just above freezing or manage ventilated **frozen outdoor piles** (avoid freeze–thaw cycling that turns roots mushy) [^ndsu-sbreb-chicory-2018].
2. **Scrub & uniform-dice (`3–10 mm`):** Wash thoroughly to strip every trace of gritty clay from crown ridges and lateral root creases; trim bruised spots and cut roots uniformly into **~10 mm (`1 cm`) cubes** for clean convective/vacuum drying or **~3 mm dice** for direct-fired drum/pan coffee roasting [^balzarini-2018-drying] [^wu-2017-uiuc]. Wear nitrile gloves if sap causes skin irritation (`sesquiterpene lactones`).

## Controlled Dehydration

<a id="harvest-chicory-drying-protocols"></a>
Dehydrate freshly cut clean pieces promptly before enzymatic browning or mold sets in:
- **Convective hot-air drying (standard):** Dry **1 cm cubes** in forced-air trays or belt dryers at **60–80 °C (`0.2–0.7 m/s` airflow)** to crisp, snap-dry moisture equilibrium [^balzarini-2018-drying].
- **Vacuum drying (quality-preserving alternative):** For lighter color, superior rehydration, lower shrinkage, and maximal retention of natural chlorogenic/chicoric phenolics, dry at **60 °C under ~25 mmHg vacuum** [^balzarini-2018-drying]. Store unroasted bone-dry chips in airtight moisture-barrier containers.

## Beverage Roasting Profiles (Tea vs. Coffee Style)

<a id="harvest-chicory-roast-regimes"></a>
Direct-fire roasting degrades chicory's **inulin** fructans, sucrose, and amino acids via caramelization and Maillard reactions, dropping brew pH (`5.5 -> 3.9–4.1`) while synthesizing roasted aroma drivers (**rotundone**, **sotolon**, **maltol**, **dihydromaltol**, **norfuraneol**) with **zero caffeine** [^wei-2016-roasting] [^wu-2017-uiuc]:
1. **Light–medium "chicory tea" profile (strong-fire, shorter):** Roast **~3 mm dried dice** over strong direct heat for **11–45 minutes** to an endpoint of **118–167 °C**, ending around pH `4.1` with milder bittersweet caramel notes [^wu-2017-uiuc].
2. **Dark "chicory coffee" profile (medium-fire, longer):** Roast **~3 mm dried dice** under steady medium direct fire for **13–55 minutes** up to **100–173 °C** (pH `~3.9`), cooling immediately on perforated screens once color hits deep chocolate-brown before charring turns acrid [^wei-2016-roasting] [^wu-2017-uiuc]. Traditional Belgian drum roasters optionally mist **`~0.9 kg` vegetable oil or clarified butter per `50 kg` dried root** during roasting to smooth aroma and suppress roast dust [^wu-2017-uiuc].
3. **Storage & grinding:** Pack cooled roasted nibs in airtight, opaque jars away from humidity (roasted chicory is strongly hygroscopic due to hydrolyzed fructans/sugars) and grind right before steeping or blending with coffee [^wu-2017-uiuc].

[^ndsu-sbreb-chicory-2018]: Frahm, Peters & Tvedt 2018 — *Chicory Production Guide (NDSU/SBREB)* ([sbreb.org](https://www.sbreb.org/wp-content/uploads/2019/03/Chicory.final_.01302018.pdf))
[^cwalina-2022-poland]: Cwalina-Ambroziak et al. 2022 — *Yield, quality and foliar health of root chicory under nitrogen fertilization* ([czasopisma.up.lublin.pl](https://czasopisma.up.lublin.pl/index.php/asphc/article/download/4518/3264))
[^balzarini-2018-drying]: Balzarini et al. 2018 — *Effect of convective and vacuum drying on quality of chicory roots* ([pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC6133863/))
[^wei-2016-roasting]: Wei et al. 2016 — *Chemicals formed in roasted chicory (J. Agric. Food Chem.)* ([pages.uoregon.edu](https://pages.uoregon.edu/chendon/coffee_literature/old_literature/2016%20J.%20Agric.%20Food%20Chem.,%20Chemicals%20in%20roasted%20chicory.pdf))
[^wu-2017-uiuc]: Wu 2017 — *Effects of chicory root roasting conditions on chemical and sensory properties (UIUC)* ([ideals.illinois.edu](https://www.ideals.illinois.edu/items/103497/bitstreams/328917/data.pdf))
