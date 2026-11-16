---
type: Procedure
title: Establishing Macadamia Orchards with Proteaceae Low-Phosphorus Management
description: 'Orchard establishment procedure for macadamia (Macadamia integrifolia and M. tetraphylla): wind-protected frost-free site setup, smooth-shell rootstock compatibility, tree spacing, soil pH adjustment, and Proteaceae phosphorus fertilization restraint.'
status: draft
sources:
- id: ctahr-c1-485
  title: 'Macadamia: Hawaii''s Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf
- id: ctahr-res-112
  title: 'Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf
- id: hue-2009
  title: 'Iron and phosphorus fertilizations and the development of proteoid roots in macadamia (Hue, Plant Soil 318:93-100, 2009)'
  resource: https://www3.ctahr.hawaii.edu/huen/Page1%20from%20Hue-proteoid%20roots-2009.pdf
- id: zhao-2021
  title: 'Leaf Phosphorus Concentration Regulates the Development of Cluster Roots and Exudation of Carboxylates in Macadamia integrifolia (Zhao et al., Frontiers in Plant Science, 2021)'
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2020.610591/pdf
- id: ams-grow
  title: 'Australian Macadamia Society: Growing & Processing Macadamias'
  resource: https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: est-mac-site-spacing
    kind: recommendation
    statement: 'Site macadamia in frost-free, wind-protected subtropics (20-25 C optimal; >=60 inches annual rain or irrigation) behind established windbreaks, spacing grafted trees 30-35 ft between rows by 16-20 ft in-row or 34x34 ft square (minimum 25x25 ft in high-rainfall districts for flower-blight ventilation) toward full bearing at years 10-12.'
    applicability:
      conditions: 'Subtropical orchard design and canopy aeration planning'
    quantity:
      property: minimum annual moisture supply from rainfall or irrigation
      value: 60
      unit: inches/year
      basis: 'Hawaiian CTAHR minimum water budget for commercial nut fill'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 5-10, windbreak necessity, >=60 in/yr rain/irrigation, spacing options, and yr 7/10-12 bearing curve'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'Windbreak requirements and >=25x25 ft spacing for wet-district flower-blight airflow'
    - source_id: ams-grow
      relation: supports
      locator: '20-25 C optimum temperature and deep well-drained wind-sheltered subtropical siting'
  - id: est-mac-rootstock-compat
    kind: recommendation
    statement: 'Use compatible smooth-shell (Macadamia integrifolia) seedling rootstocks with grafted smooth-shell cultivars (''Kau'', ''Kakea'', ''Keaau'', ''Purvis'', ''Mauka'', ''Pahala'', ''Makai'') and avoid rough-shell M. tetraphylla rootstocks for smooth-shell scions to prevent scion overgrowth ("inverted bottleneck") and graft breakage.'
    applicability:
      conditions: 'Nursery propagation and grafted orchard stock selection'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'pp. 1-6, Hawaii recommended smooth-shell cultivars and rough-shell rootstock overgrowth warning'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'Smooth-shell on rough-shell scion overgrowth incompatibility'
  - id: est-mac-low-p-management
    kind: recommendation
    statement: 'Protect Proteaceae cluster-root P-scavenging by withholding high-phosphorus fertilizers (such as 10-30-10) on nursery pots, low P-fixing soils, and neutral-to-alkaline soils (>pH 6.5) where leaf P >=0.12% triggers iron chlorosis (Fe:P <600 ppm/%) and leaf P above 0.5-0.8 mg/g DW suppresses cluster roots and biomass; lime strongly acid soils below pH 5.5 and restrict any P application to weathered high-P-fixing acid soils guided by foliar analysis.'
    applicability:
      conditions: 'Nursery media and field pre-plant/establishment fertility management'
    quantity:
      property: soil pH lower threshold requiring pre-plant or maintenance liming
      value: 5.5
      unit: pH
      basis: 'CTAHR liming threshold to avoid aluminum toxicity (>200 ppm below pH 5.0)'
    evidence:
    - source_id: ctahr-c1-485
      relation: supports
      locator: 'p. 11, avoid 10-30-10 high-P blends inducing Fe chlorosis; lime below pH 5.5'
    - source_id: ctahr-res-112
      relation: supports
      locator: 'pp. 12, 18, 20, leaf P >=0.12% chlorosis vs acid-soil P-fixing dieback and Al toxicity'
    - source_id: hue-2009
      relation: supports
      locator: 'p. 1, P-Fe antagonism on proteoid cluster-root formation in macadamia'
    - source_id: zhao-2021
      relation: supports
      locator: 'pp. 1-4, cluster-root elimination >10 uM P and growth suppression above 0.5-0.8 mg P/g DW'
  relations:
  - predicate: applies_to
    target: /crops/macadamia.md
---

This establishment procedure covers site selection, windbreaks, compatible smooth-shell grafting, spacing, soil pH calibration, and low-phosphorus fertility management for [macadamia](../crops/macadamia.md).

## 1. Site, Climate, Windbreaks, and Spacing

<a id="est-mac-site-spacing"></a>
1. Choose a frost-free, gentle subtropical site (**20–25 °C** optimal growing temperatures; avoid heat zones averaging >90 °F maxima) with at least **60 inches/year** of combined rainfall and supplemental irrigation on deep, well-drained soil[^ams-grow][^ctahr-c1-485].
2. Plant dense windbreaks along exposed windward boundaries **1 to 2 years ahead** of planting macadamia trees: tall, top-heavy evergreen canopies and brittle branch crotches snap easily in gale winds[^ctahr-c1-485][^ctahr-res-112].
3. Level or clear the orchard floor of rocks and woody debris so future mechanical sweepers or hand harvesters can pick up fallen nuts cleanly[^ctahr-c1-485].
4. Lay out trees at **30–35 ft between rows × 16–20 ft in-row** (planning eventual thinning of temporary filler trees) or permanent **34×34 ft** squares; in high-rainfall valleys, stay at or above **25×25 ft** to preserve air movement and curb raceme/flower blight[^ctahr-c1-485][^ctahr-res-112]. Expect appreciable yields near **year 7** and full bearing by **years 10–12**[^ctahr-c1-485].

## 2. Compatible Rootstock and Cultivar Selection

<a id="est-mac-rootstock-compat"></a>
1. Plant grafted clonal *Macadamia integrifolia* (smooth-shell) trees matched to elevation and wind exposure—for instance `'Kau'`, `'Kakea'`, `'Keaau'`, `'Purvis'`, `'Pahala'` (narrower upright canopy), `'Mauka'` (1,800–2,000 ft), or `'Makai'` (low elevation)[^ctahr-c1-485].
2. Confirm that nurseries grafted smooth-shell scions onto **smooth-shell (*M. integrifolia*) rootstocks** rather than rough-shell *M. tetraphylla* seedlings, which frequently develop scion overgrowth ("inverted bottleneck") and weak graft unions[^ctahr-c1-485][^ctahr-res-112].

## 3. Proteaceae Cluster-Root Soil pH and Low-Phosphorus Fertilization

<a id="est-mac-low-p-management"></a>
1. Test soil pH before planting: if **soil pH is below 5.5**, incorporate agricultural lime toward **pH 5.5–6.5** because acid volcanic soils below **pH 5.0** release toxic aluminum (>200 ppm) and induce fine-root injury[^ctahr-c1-485][^ctahr-res-112].
2. **Never feed high-phosphorus fertilizers (such as nursery 10-30-10 or triple superphosphate)** in container mixes, sandy low P-fixing soils, or soils with pH >6.5:
   - *Macadamia integrifolia* produces ephemeral bottle-brush **proteoid (cluster) roots** that naturally mine soil P via citrate/malate carboxylates and acid phosphatases[^hue-2009][^zhao-2021].
   - Experimental studies show cluster-root formation stops above 10 µM external P, carboxylate release declines sharply above **0.5 mg P/g DW** leaf P, and shoot biomass declines above **0.7–0.8 mg P/g DW**[^zhao-2021].
   - In field orchards, excess P raises mature leaf P to **>=0.12%** (depressing Fe:P below 600 ppm/%) and causes acute **iron chlorosis** (bleached pale-yellow to white young flushes)[^ctahr-c1-485][^ctahr-res-112].
3. Focus establishment nutrition on low-P N-K programs (avoiding elevated P unless **weathered, strongly P-fixing acid volcanic soils** show documented deficiency via young-flush tissue analysis, where careful targeted placement prevents top-down dieback)[^ctahr-c1-485][^ctahr-res-112].
4. Keep weeds suppressed beneath young canopies with grass-strip inter-rows and keep soils evenly moist during establishment without over-irrigating heavy subsoils[^ctahr-c1-485].

[^ctahr-c1-485]: [Macadamia: Hawaii's Dessert Nut (Hamilton, Ito & Chia, UH CTAHR Circular 485)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/C1-485.pdf)
[^ctahr-res-112]: [Common Problems of Macadamia Nut in Hawaii (Bittenbender & Hirae, UH CTAHR Research Extension Series 112)](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/RES-112.pdf)
[^hue-2009]: [Iron and phosphorus fertilizations and the development of proteoid roots in macadamia (Hue, Plant Soil 318:93-100, 2009)](https://www3.ctahr.hawaii.edu/huen/Page1%20from%20Hue-proteoid%20roots-2009.pdf)
[^zhao-2021]: [Leaf Phosphorus Concentration Regulates the Development of Cluster Roots and Exudation of Carboxylates in Macadamia integrifolia (Zhao et al., Frontiers in Plant Science, 2021)](https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2020.610591/pdf)
[^ams-grow]: [Australian Macadamia Society: Growing & Processing Macadamias](https://australianmacadamias.org/industry/about-growers/growing-processing-macadamias)
