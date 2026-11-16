---
type: Procedure
title: 'Establish Bee Balm: Siting, Mildew-Resistant Cultivars, Propagation, and Spacing'
description: 'Selecting Monarda species or CBG-tested cultivars, 3-month cold-moist seed stratification vs cuttings/division, and 18-24 in full-sun airflow planting.'
status: draft
sources:
  - id: ncsu-monarda-didyma
    title: 'NC State Extension Gardener Plant Toolbox: Monarda didyma'
    resource: https://plants.ces.ncsu.edu/plants/monarda-didyma/
  - id: ncsu-monarda-fistulosa
    title: 'NC State Extension Gardener Plant Toolbox: Monarda fistulosa'
    resource: https://plants.ces.ncsu.edu/plants/monarda-fistulosa/
  - id: cornell-bee-balm
    title: 'Cornell Home Gardening Growing Guide: Bee Balm (Monarda didyma)'
    resource: https://gardening.cornell.edu/homegardening/scene13fe.html
  - id: usda-modi
    title: 'USDA NRCS Plant Guide: Scarlet Beebalm, Monarda didyma'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf
  - id: usda-mofi
    title: 'USDA NRCS Plant Guide: Wild Bergamot, Monarda fistulosa'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf
  - id: cbg-monarda
    title: 'Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of Monarda'
    resource: https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/bee-balm.md
  claims:
    - id: match-species-and-resistant-clone-to-site
      kind: recommendation
      statement: 'Match Monarda didyma to reliably moist rich beds, Monarda fistulosa to drier sunny prairies or rocky clay, and prioritize mildew-resistant cultivars (Marshalls Delight, Raspberry Wine, Colrain Red, Violet Queen) propagated vegetatively.'
      evidence:
        - source_id: ncsu-monarda-didyma
          relation: supports
          locator: Cultural Conditions (M. didyma moisture need)
        - source_id: ncsu-monarda-fistulosa
          relation: supports
          locator: Cultural Conditions (M. fistulosa dry/clay tolerance)
        - source_id: cbg-monarda
          relation: supports
          locator: Evaluation summary of resistant Monarda cultivars and clonal propagation
    - id: full-sun-airflow-spacing-planting
      kind: recommendation
      statement: 'Prepare compost-amended well-drained soil in full sun (at least 6 hr daily) and set crowns 18-24 in (45-60 cm) apart with root moisture maintained by mulch and drip irrigation rather than overhead wetting.'
      quantity:
        property: plant_spacing
        unit: in
        min: 18
        max: 24
      evidence:
        - source_id: usda-modi
          relation: supports
          locator: Establishment section (18-24 in spacing for 24-36 in mature stands)
        - source_id: cbg-monarda
          relation: supports
          locator: Planting conditions (8-10 hr sun, leaf compost, pH 7.4 clay-loam)
        - source_id: ncsu-monarda-didyma
          relation: supports
          locator: Site selection and overhead-watering avoidance
    - id: seed-stratification-duration
      kind: recommendation
      statement: 'Cold-moist stratify wild-type Monarda seed for 3 months below 40 F (34-40 F / 1-4 C), then cover 1/8 in (3 mm) deep; indoor germination takes 1-2 weeks (10-40 days in cold frames).'
      quantity:
        property: cold_moist_stratification
        unit: mo
        value: 3
      evidence:
        - source_id: usda-modi
          relation: supports
          locator: Seed propagation (3 months cold moist stratification below 40 F)
        - source_id: cornell-bee-balm
          relation: supports
          locator: Propagation (1/8 in depth, 34-40 F stratification, 1-2 wk indoors vs 10-40 d cold frame)
    - id: tip-cutting-rooting-window
      kind: recommendation
      statement: 'Take 3-4 in vegetative stem tip cuttings from May through August and root them in moist sand or perlite for 4-5 weeks to preserve clonal mildew resistance.'
      quantity:
        property: cutting_rooting_duration
        unit: wk
        min: 4
        max: 5
      evidence:
        - source_id: usda-mofi
          relation: supports
          locator: Vegetative propagation (3-4 in tip cuttings May-Aug, root in 4-5 weeks)
        - source_id: cbg-monarda
          relation: supports
          locator: Division and vegetative maintenance of named selections
---

# Establish Bee Balm (*Monarda didyma* & *Monarda fistulosa*)

This procedure covers cultivar selection, soil prep, propagation, and anti-mildew spacing when establishing [bee balm](../crops/bee-balm.md).

## 1. Choose species and resistant genetics for the site

<a id="match-species-and-resistant-clone-to-site"></a>1. **Match moisture regime**: Choose *M. didyma* for reliably moist, humus-rich border beds and rain-garden margins (dry stress drives heavy mildew and rapid decline), or choose *M. fistulosa* for drier full-sun meadows, shallow rocky banks, or heavier clay.[^ncsu-monarda-didyma][^ncsu-monarda-fistulosa]
2. **Pick mildew-resistant named cultivars**: For clean culinary/tea leaves and season-long appearance, start with Chicago Botanic Garden top performers—especially **`'Marshalls Delight'`** (`<=5%` foliar mildew in 4-year trials), `'Raspberry Wine'`, `'Colrain Red'`, `'Rose Queen'`, `'Rosy-Purple'`, `'Violet Queen'`, or *M. fistulosa f. albescens*—and avoid mildew-prone `'Cambridge Scarlet'` or `'Croftway Pink'` in humid sites.[^cbg-monarda]

## 2. Soil preparation, sun, and spacing

<a id="full-sun-airflow-spacing-planting"></a>1. Site the bed in **full sun (`>=6 hr` direct daily sun; `8–10 hr` ideal)** with unobstructed cross-breeze away from damp walls or dense tree overhangs that trap stagnant humidity.[^cbg-monarda][^ncsu-monarda-didyma]
2. Work `2–3 in` of aged leaf mold or compost into loose well-drained soil (USDA notes `pH 6.0–7.0`, though CBG trials excelled at `pH 7.4` with leaf compost and NC State lists `<6.0` acid to `6.0–8.0` neutral).[^usda-modi][^cbg-monarda][^ncsu-monarda-didyma] Avoid routine heavy nitrogen fertilizers that push lush, mildew-soft growth unless soil tests deficient (USDA optionally notes spring `10-10-10`, whereas CBG fed zero chemical fertilizer).[^usda-modi][^cbg-monarda]
3. Space transplants **`18–24 in` (`45–60 cm`)** apart so maturing `24–36 in` clumps touch gently without crowding air passages.[^usda-modi][^usda-mofi] Water deeply at soil level or via drip line right after planting, then mulch `1–2 in` around (not burying) emerging crowns to prevent drought swings without overhead leaf wetting.[^ncsu-monarda-didyma]

## 3. Propagation from seed, division, or cuttings

<a id="seed-stratification-duration"></a>1. **Wild-type seed**: Named hybrids do not come true from seed.[^cbg-monarda] For straight *M. didyma* or *M. fistulosa*, cold-moist stratify seeds for **`3 months` below `40 °F` (`34–40 °F` / `1–4 °C`)** in damp sand or blotter (or autumn-sow outdoors in prepared seedbeds).[^usda-modi][^cornell-bee-balm] Barely cover `1/8 in` (`3 mm`) deep and keep evenly moist; seeds germinate in **`1–2 weeks`** under warm indoor conditions or `10–40 days` in cold frames.[^cornell-bee-balm]

<a id="tip-cutting-rooting-window"></a>2. **Vegetative cuttings & divisions (named clones)**:
   - Snip **`3–4 in` soft tip cuttings** from healthy non-flowering shoots between May and August, strip bottom leaves, and stick into moist coarse sand or perlite; roots form in **`4–5 weeks`**.[^usda-mofi]
   - Or lift and split vigorous outer rhizome offsets in early spring or autumn, setting crowns flush with the soil surface.[^cornell-bee-balm][^cbg-monarda]

## Sources

[^ncsu-monarda-didyma]: NC State Extension Gardener Plant Toolbox: *Monarda didyma* — <https://plants.ces.ncsu.edu/plants/monarda-didyma/>
[^ncsu-monarda-fistulosa]: NC State Extension Gardener Plant Toolbox: *Monarda fistulosa* — <https://plants.ces.ncsu.edu/plants/monarda-fistulosa/>
[^cornell-bee-balm]: Cornell Home Gardening Growing Guide: Bee Balm (*Monarda didyma*) — <https://gardening.cornell.edu/homegardening/scene13fe.html>
[^usda-modi]: USDA NRCS Plant Guide: Scarlet Beebalm, *Monarda didyma* — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf>
[^usda-mofi]: USDA NRCS Plant Guide: Wild Bergamot, *Monarda fistulosa* — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf>
[^cbg-monarda]: Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of *Monarda* — <https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf>
