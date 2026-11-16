---
type: Crop
title: Pistachio
description: 'Deciduous dioecious tree nut (Pistacia vera) adapted to cool winters and long, hot, dry summers, requiring compatible male-female chill alignment, Verticillium-tolerant rootstocks, and rapid 24-hour hulling and drying to control aflatoxin.'
status: draft
sources:
- id: itis-506470
  title: 'ITIS Report: Pistacia vera L. (TSN 506470)'
  resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=506470
- id: uc-cultivars
  title: 'Pistachio Cultivars (UC ANR / UCCE)'
  resource: https://ucanr.edu/sites/default/files/2011-02/73687.pdf
- id: ucce-chill-2021
  title: 'Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)'
  resource: https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf
- id: uc-rootstocks
  title: 'Pistachio Rootstocks (Ferguson et al., UC ANR)'
  resource: https://ucanr.edu/sites/default/files/2011-02/73688.pdf
- id: uc-orchard-design
  title: 'Design of Efficient Pistachio Orchards (Kallsen & Fanucchi, UCCE)'
  resource: https://ucanr.edu/sites/default/files/2017-11/274436.pdf
- id: uc-crop-profile
  title: Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)
  resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf
- id: uc-soilborne
  title: 'Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)'
  resource: https://ucanr.edu/sites/default/files/2023-02/380867.pdf
- id: uc-aflatoxin
  title: 'Aflatoxin and its Control in Pistachios (Michailides, UC Davis / KARE, Nov 2017)'
  resource: https://ucanr.edu/sites/default/files/2017-11/274461.pdf
- id: ucipm-harvest
  title: 'UC IPM Year-Round IPM Program: Pistachio Harvest'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/harvest/
- id: ucipm-verticillium
  title: 'UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/
- id: ucipm-phytophthora
  title: 'UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/
- id: ucipm-fruit-dev
  title: 'UC IPM Year-Round IPM Program: Pistachio Fruit Development'
  resource: https://ipm.ucanr.edu/agriculture/pistachio/fruit-development/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pistachio-taxonomy
    kind: descriptive
    statement: 'Edible pistachio (Pistacia vera L., Anacardiaceae) is a deciduous, dioecious, wind-pollinated tree nut crop that bears male and female flowers on separate trees, so nut-producing orchards must interplant compatible male pollinizer trees rather than relying on insects or self-pollination.'
    applicability:
      conditions: 'Global botanical classification and orchard pollination biology'
    evidence:
    - source_id: itis-506470
      relation: supports
      locator: 'Accepted species: Pistacia vera L., Family Anacardiaceae, TSN 506470'
    - source_id: uc-orchard-design
      relation: supports
      locator: 'p. 17, dioecious wind-pollinated habit without bee involvement'
  - id: pistachio-chill-alignment
    kind: descriptive
    statement: 'Pistachio requires long hot summers and winter chilling to break dormancy synchronously; under the <45 F Chilling Hour model, male ''Peters'' requires at least 900 chill hours (~69 Chill Portions) for 50% bloom compared with 700 chill hours for 44% bloom in female ''Kerman'', so warm low-chill winters desynchronize bloom and increase blanks unless earlier-blooming males such as ''Randy'' are added or paired with early-maturing ''Golden Hills'' or ''Lost Hills''.'
    applicability:
      conditions: 'San Joaquin Valley California cultivar chill trials and warm-winter monitoring'
    quantity:
      property: winter chill accumulation for synchronous bloom
      min: 700
      max: 900
      unit: chill hours (<45 °F)
      basis: 'female ''Kerman'' 44% bloom vs male ''Peters'' 50% bloom reference thresholds'
    evidence:
    - source_id: ucce-chill-2021
      relation: supports
      locator: 'pp. 1-3, SSJV heat (>40 days >=100 F) and Kerman (700 h) vs Peters (900 h / ~69 CP) chill model'
    - source_id: uc-cultivars
      relation: supports
      locator: 'pp. 1-5, Kerman/Peters standard vs Golden Hills, Lost Hills, and earlier-blooming Randy'
    - source_id: uc-orchard-design
      relation: supports
      locator: 'p. 17, interplanting Randy with Peters to cover low-chill warm winters'
  - id: pistachio-rootstock-verticillium
    kind: recommendation
    statement: 'Bud P. vera scions onto Verticillium-tolerant or Verticillium-resistant rootstocks such as UCB I or P. integerrima (PG I) after pre-plant soil testing (>=3 microsclerotia/g soil indicates high Verticillium risk) rather than susceptible P. atlantica or P. terebinthus; note that older UC IPM guidelines still list PG II while UC rootstock trial reports state PG II was discontinued for poor Verticillium tolerance.'
    applicability:
      conditions: 'Irrigated commercial soils in temperate arid valleys; risk increases on former cotton, tomato, pepper, potato, or melon land'
    quantity:
      property: pre-plant Verticillium dahliae high-risk soil threshold
      value: 3
      unit: microsclerotia/g soil
      basis: 'pre-plant soil assay threshold signaling high Verticillium wilt risk'
    evidence:
    - source_id: uc-rootstocks
      relation: supports
      locator: 'pp. 1-7, Table 5 and Table 7; UCB I yield advantage (+19.1% over PG I, +45.3% over Atlantica) and PG II discontinuation'
    - source_id: uc-soilborne
      relation: supports
      locator: 'Verticillium dahliae pre-plant testing threshold and prior host crop history'
    - source_id: ucipm-verticillium
      relation: qualifies
      locator: 'Lists PG II and Platinum alongside UCB I and PG I on page last updated 10/14'
  - id: pistachio-salinity-soil
    kind: descriptive
    statement: 'Pistachio produces best on deep, well-drained light sandy loams with high lime content and tolerates root-zone salinity up to 8 dS/m (5120 ppm TDS), though rootstocks differ sharply in ion uptake: P. integerrima (PG I) suffers roughly 50% growth reduction at 8 dS/m by sequestering sodium and chloride, whereas UCB I and P. atlantica exclude salts more effectively.'
    applicability:
      conditions: 'Deep desert and Mediterranean soils under irrigated arid summer production'
    quantity:
      property: mature root-zone salinity tolerance limit
      value: 8
      unit: dS/m
      basis: 'root-zone electrical conductivity upper threshold across tested rootstocks'
    evidence:
    - source_id: uc-crop-profile
      relation: supports
      locator: 'p. 1, soil preference for deep, well-drained sandy loams with high lime'
    - source_id: uc-rootstocks
      relation: supports
      locator: 'pp. 4-6, 5120 ppm TDS / 8 dS/m tolerance and PG I sodium/chloride sensitivity'
  - id: pistachio-aflatoxin-24h
    kind: recommendation
    statement: 'Prevent aflatoxin contamination from Aspergillus flavus and A. parasiticus (regulatory limits: 10 ppb B1 / 15 ppb total in the USA and 8 / 10 ppb in the EU) by avoiding May water stress that drives early shell/hull splitting, controlling navel orangeworm, harvesting promptly at hull-slip without drying on soil, and hulling and drying nuts within 24 hours of harvest.'
    applicability:
      conditions: 'Summer irrigation, late-season harvest, and postharvest handling'
    quantity:
      property: maximum harvest-to-hulling-and-drying turnaround
      value: 24
      unit: hours
      basis: 'maximum postharvest delay before wet hulls stain shells and favor mold growth'
    evidence:
    - source_id: uc-aflatoxin
      relation: supports
      locator: 'pp. 6, 31-42, US/EU limits, early splits, navel orangeworm link, and harvest-timing recommendations'
    - source_id: ucipm-harvest
      relation: supports
      locator: 'Hull and dry nuts within 24 hours of harvest; expedite fields with Alternaria/NOW'
    - source_id: ucipm-fruit-dev
      relation: supports
      locator: 'Avoid severe mid-May water stress during Stage I shell expansion to reduce early splits'
    - source_id: uc-crop-profile
      relation: supports
      locator: 'pp. 2-3, immediate harvest processing; nuts cannot dry on orchard soil surface'
---

Pistachio (*Pistacia vera* L.) is a long-lived deciduous tree nut grown in arid to semi-arid Mediterranean and interior valley climates where hot summers mature kernels and cool winters satisfy bud dormancy.

## Biology, Chill Alignment, and Cultivars

<a id="pistachio-taxonomy"></a>
Botanically classified in Anacardiaceae, *Pistacia vera* is strictly **dioecious** and **wind-pollinated** (insects play negligible roles in pollination), meaning male pollinizers that produce no edible nuts must be distributed among nut-bearing female trees[^itis-506470][^uc-orchard-design]. Because female pistachio flowers are wind-pollinated across rows rather than attractive to honeybees, orchard geometry and overlapping male-female bloom windows determine kernel set.

<a id="pistachio-chill-alignment"></a>
Commercial cropping depends on both intense summer heat (over 40 days >=100 °F are common in California's southern San Joaquin Valley) and sufficient cumulative winter chill[^ucce-chill-2021]. Under the standard <45 °F Chilling Hour model, standard male `'Peters'` requires at least **900 chill hours** (~69 Chill Portions in the Dynamic Model) to reach 50% bloom, whereas female `'Kerman'` reaches 44% bloom at **700 chill hours**[^ucce-chill-2021]. In abnormally warm winters, `'Peters'` sheds pollen too late relative to `'Kerman'` stigma receptivity, causing poor set, blanks, unsplit nuts, and protracted, uneven budbreak[^ucce-chill-2021][^uc-orchard-design]. Many growers therefore add earlier-blooming male `'Randy'` (75% initial pollen viability vs 45% in `'Peters'`, blooming 1–3 weeks earlier) to extend pollen overlap, or plant newer UC female releases `'Golden Hills'` and `'Lost Hills'`, which bloom 1–2 weeks earlier and harvest 2–4 weeks earlier than `'Kerman'` to escape late-season navel orangeworm flights[^uc-cultivars][^uc-orchard-design].

## Soils, Rootstocks, and Salinity

<a id="pistachio-salinity-soil"></a>
Although adapted to semi-desert origins and productive on deep, well-drained, light sandy loams with high lime content, mature bearing pistachio orchards carry substantial summer water demand[^uc-crop-profile]. Across UC rootstock trials, tested rootstocks survived root-zone salinity up to **8 dS/m** (5120 ppm TDS), though *P. integerrima* (`PG I`) took up sodium and chloride more readily and suffered ~50% growth loss at 8 dS/m compared with salt-excluding *P. atlantica* and hybrid `UCB I`[^uc-rootstocks].

<a id="pistachio-rootstock-verticillium"></a>
*Pistacia vera* is never grown commercially on its own roots because of extreme susceptibility to soilborne *Verticillium dahliae*, *Phytophthora* species, and nematodes[^uc-rootstocks]. Pre-plant soil assays showing **>=3 microsclerotia/g soil** flag high *Verticillium* risk, especially on land previously cropped to cotton, tomato, pepper, potato, or melons[^uc-soilborne][^ucipm-verticillium]. Over 13 years of San Joaquin Valley trials, hybrid `UCB I` (*P. atlantica* × *P. integerrima*) combined *Verticillium* resistance with superior yield—producing **19.1% more** cumulative dry inshell split nuts than `PG I` and **45.3% more** than *P. atlantica*—while tolerating winter frost better than young `PG I` (41% young-tree freeze loss in `PG I` at 4–12 °F)[^uc-rootstocks]. Sources diverge slightly on older and newer rootstocks: UC rootstock trial reviews report `PG II` was discontinued due to poor *Verticillium* tolerance[^uc-rootstocks], whereas an older UC IPM page (updated October 2014) still includes `PG II` and `Platinum`[^ucipm-verticillium], and newer UC IPM *Phytophthora* guidance ranks `Platinum` highest for *Phytophthora* tolerance (above susceptible `UCB-1`) while noting its *Verticillium* reaction remains unresolved[^ucipm-phytophthora].

## Preharvest Stress, Early Splits, and Aflatoxin Risk

<a id="pistachio-aflatoxin-24h"></a>
Pistachio kernels are among the highest-risk tree nuts for contamination by carcinogenic **aflatoxins** produced by *Aspergillus flavus* and *A. parasiticus*, subject to strict market ceilings (**10 ppb** B1 / **15 ppb** total in the United States; **8 ppb** B1 / **10 ppb** total for direct-consumption pistachios in the European Union)[^uc-aflatoxin]. Unlike almonds, pistachios **must never be knocked onto or left to dry on the orchard floor**, and nuts with early hull/shell splits ("early splits") or navel orangeworm (*Amyelois transitella*) larval damage account for the vast majority of contaminated samples (sound, unblemished normal hulls carried virtually no aflatoxin in UC surveys)[^uc-crop-profile][^uc-aflatoxin]. Cultural defense centers on three controls: avoiding severe mid-May water stress during Stage I rapid shell expansion to curb early splits[^ucipm-fruit-dev], harvesting promptly once hulls slip without delaying into late-season moth flights or rain[^uc-aflatoxin][^uc-crop-profile], and **hulling and drying nuts within 24 hours of harvest**[^ucipm-harvest].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | *Pistacia vera* L. (Anacardiaceae); dioecious, wind-pollinated female cultivars (`'Kerman'`, `'Golden Hills'`, `'Lost Hills'`) paired with male pollinizers (`'Peters'`, `'Randy'`), budded onto *Verticillium*-resistant rootstock (`UCB I` or *P. integerrima*). |
| Site / Soil / Chill | Cool winters (**700–900+ chill hours <45 °F** depending on cultivar) + hot, dry summers; deep, well-drained sandy loam with high lime; tolerates salinity up to **~8 dS/m** (`UCB I` / *P. atlantica* > `PG I`). Test pre-plant soil for *Verticillium dahliae* (**>=3 microsclerotia/g** high risk). |
| Planting / Spacing | Budded container stock planted early spring; minimum **12 ft** clearance for 22-ft mechanical shakers; common layouts **20×20 ft** (109 trees/ac) or **18×26.9 ft** / **17×20 ft** rectangular; males at **1:8 to 1:24** (e.g., every 5th tree in every 5th row). |
| Care / Pruning / Nutrition | Train 5–7 yr to open vase high enough for catch frames; prune dormant (**Nov–Mar**) to renew 1-yr fruiting wood and open canopies; sanitize/remove winter mummies before spring rain; consider late-Oct zinc sulfate on 1–6 yr trees to induce defoliation and supply zinc. |
| Diagnostics / Investigate | Cut wilted scaffolds in cross-section: dark brown-black **xylem ring/streaking** = *Verticillium* wilt; inspect below soil line for **water-soaked dark cambium, basal gumming, and soft wet roots** = *Phytophthora* crown/root rot; inspect nuts late July onward for **early splits + NOW eggs**. |
| Harvest & Postharvest | Shake when mature hulls slip easily when pinched (early–mid Sept `'Kerman'`; 2–4 wk earlier `'Golden Hills'`/`'Lost Hills'`); catch directly off tree (never soil-dry); **hull and dry within 24 hours** and cull early splits/NOW-damaged nuts. |
| Safety / Aflatoxin | *Aspergillus flavus* / *A. parasiticus* aflatoxins concentrated in early splits and navel orangeworm-injured nuts (US 15 ppb / EU 10 ppb total limits); rapid <=24-hr hulling/drying and winter mummy removal are mandatory food-safety controls. |
| Sources / Gaps | Detailed cultivar-specific N/K budget tables and optimal non-bearing open-vase scaffold heights are summarized broadly across UC pest/crop profiles rather than a standalone California Pistachio Manual PDF in the verified corpus. See [Pistachio Research Sources](../sources/pistachio-research.md). |

## Procedures

- [Establishing a Pistachio Orchard](../procedures/establish-pistachio.md)
- [Harvesting, Aflatoxin Control, and Root-Crown Diagnostics in Pistachio](../procedures/harvest-pistachio.md)

[^itis-506470]: [ITIS Report: Pistacia vera L. (TSN 506470)](https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=506470)
[^uc-cultivars]: [Pistachio Cultivars (UC ANR / UCCE)](https://ucanr.edu/sites/default/files/2011-02/73687.pdf)
[^ucce-chill-2021]: [Winter Chilling of Pistachio: Consequences of Low Chill and Implementation of Online Chill Calculators (UCCE Tulare/Kings, Nov 2021)](https://www.ccfruitandnuts.ucanr.edu/sites/default/files/2021-11/Dispatches_from_the_Orchard91473.pdf)
[^uc-rootstocks]: [Pistachio Rootstocks (Ferguson et al., UC ANR)](https://ucanr.edu/sites/default/files/2011-02/73688.pdf)
[^uc-orchard-design]: [Design of Efficient Pistachio Orchards (Kallsen & Fanucchi, UCCE)](https://ucanr.edu/sites/default/files/2017-11/274436.pdf)
[^uc-crop-profile]: [Crop Profile for Pistachios in California (UC Davis / USDA Pest Management Center)](https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-498.pdf)
[^uc-soilborne]: [Soilborne Diseases of Pistachio (Trouillas et al., UC ANR 2023)](https://ucanr.edu/sites/default/files/2023-02/380867.pdf)
[^uc-aflatoxin]: [Aflatoxin and its Control in Pistachios (Michailides, UC Davis / KARE, Nov 2017)](https://ucanr.edu/sites/default/files/2017-11/274461.pdf)
[^ucipm-harvest]: [UC IPM Year-Round IPM Program: Pistachio Harvest](https://ipm.ucanr.edu/agriculture/pistachio/harvest/)
[^ucipm-verticillium]: [UC IPM Pest Management Guidelines: Verticillium Wilt on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/verticillium-wilt/)
[^ucipm-phytophthora]: [UC IPM Pest Management Guidelines: Phytophthora Root and Crown Rot on Pistachio](https://ipm.ucanr.edu/agriculture/pistachio/phytophthora-root-and-crown-rot/)
[^ucipm-fruit-dev]: [UC IPM Year-Round IPM Program: Pistachio Fruit Development](https://ipm.ucanr.edu/agriculture/pistachio/fruit-development/)
