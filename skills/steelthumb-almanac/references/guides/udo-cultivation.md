---
type: Guide
title: Udo cultivation and blanching routes
description: Outdoor orientation and Japanese crown/forcing distinctions, with incomplete setup decisions.
status: draft
sources:
- id: rhs-udo
  title: RHS — Aralia cordata Thunb., Japanese spikenard
  resource: https://www.rhs.org.uk/plants/1452/aralia-cordata-thunb/details
- id: komeri-udo
  title: Komeri — ウドのつくり方 (Growing udo)
  resource: https://www.komeri.com/contents/howto/html/04000.html
- id: tokyo-udo
  title: Tokyo Metropolitan Government — 東京うど (Tokyo udo), regional resources
  resource: https://www.chiikishigen.metro.tokyo.lg.jp/introduction/details/introduction_138.html
- id: tajima-udo2018
  title: JA Tajima — 収穫最盛期 豊岡市但東町産「山うど」, 7 March 2018
  resource: https://www.ja-tajima.or.jp/agricultural/report/2018/03/post_695.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: RHS favors moist, well-drained, neutral to acidic soil in partial shade; full sun needs
      adequate watering.
    applicability:
      conditions: UK horticultural profile; not a measured irrigation prescription.
    evidence:
    - source_id: rhs-udo
      relation: supports
      locator: Growing Conditions; Cultivation
  - id: spacing
    kind: recommendation
    statement: Space plants 50–90 cm apart.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 2. 植え付け
    quantity:
      property: plant_spacing
      unit: cm
      min: 50
      max: 90
      basis: Between plants; no separate row spacing specified.
  - id: cover
    kind: recommendation
    statement: Cover the planted material with about 5 cm of soil.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 2. 植え付け
    quantity:
      property: soil_cover
      unit: cm
      value: 5
      basis: Approximate covering depth, not a 5 cm-deep planting hole.
  - id: blanch
    kind: recommendation
    statement: Exclude light from emerging shoots with straw or fallen leaves over the crown.
    applicability:
      conditions: Komeri Japanese home-garden directions, cultivar and precise region unspecified; translated
        from Japanese prose.
    evidence:
    - source_id: komeri-udo
      relation: supports
      locator: 3. 管理
  - id: phases
    kind: descriptive
    statement: Tokyo production separates field crown-raising from a subsequent dark forcing phase.
    applicability:
      conditions: Tokyo commercial production description; not a home forcing setup.
    evidence:
    - source_id: tokyo-udo
      relation: supports
      locator: 東京うどの栽培方法, final paragraph
  - id: forcing-example
    kind: descriptive
    statement: JA Tajima reports heated greenhouse forcing of lifted crowns and cutting individual shoots
      at their bases.
    applicability:
      conditions: Tanto, Toyooka, Hyogo, March 2018 producer report; not an independent performance trial.
    evidence:
    - source_id: tajima-udo2018
      relation: supports
      locator: 2018 report, production and Matsumoto family paragraphs
---

# Udo cultivation and blanching routes

<a id="site"></a>
RHS favors moist, well-drained, neutral to acidic soil in partial shade; full sun needs adequate watering.[^rhs-udo]

<a id="spacing"></a>
Space plants 50–90 cm apart.[^komeri-udo]

<a id="cover"></a>
Cover the planted material with about 5 cm of soil.[^komeri-udo]

<a id="blanch"></a>
Exclude light from emerging shoots with straw or fallen leaves over the crown.[^komeri-udo]

<a id="phases"></a>
Tokyo production separates field crown-raising from a subsequent dark forcing phase.[^tokyo-udo]

<a id="forcing-example"></a>
JA Tajima reports heated greenhouse forcing of lifted crowns and cutting individual shoots at their bases.[^tajima-udo2018]

Start with identified [udo stock](../crops/udo.md). Komeri's covering instruction needs confirmation for the supplied nursery material; do not bury leafy potted stock by analogy. Obtain its planting season and stock-handling directions. No planting dates were extracted from the page's graphical calendar.

Blanching here means excluding light while the shoot grows. It does not mean immersing a harvested vegetable in hot water. The source does not specify cover thickness for the home method. Do not transplant commercial heating, harvest length or underground-room construction into this branch. Crown preparation, dormancy management, temperature, humidity and sanitation need a complete forcing protocol before that task can be authored.

The [harvest task](../procedures/harvest-udo-shoots.md) includes a retained stem for subsequent growth. Fertilizer products/rates, irrigation triggers, division details and multi-year crown renewal remain unresolved; consult stock-specific regional instructions and soil assessment before establishing the bed.

Editorial investigation: if shoots remain green under intended blanching, inspect for gaps admitting light. If growth wilts or declines, compare soil moisture and drainage, planting disturbance and previous removal. Do not diagnose a pathogen from wilt alone; seek local horticultural diagnosis for persistent decline. Record growth after any correction. These checks are triage, not a validated treatment protocol. [Source scope](../sources/udo-research.md).


[^rhs-udo]: [RHS — Aralia cordata Thunb., Japanese spikenard](https://www.rhs.org.uk/plants/1452/aralia-cordata-thunb/details).
[^komeri-udo]: [Komeri — ウドのつくり方 (Growing udo)](https://www.komeri.com/contents/howto/html/04000.html).
[^tokyo-udo]: [Tokyo Metropolitan Government — 東京うど (Tokyo udo), regional resources](https://www.chiikishigen.metro.tokyo.lg.jp/introduction/details/introduction_138.html).
[^tajima-udo2018]: [JA Tajima — 収穫最盛期 豊岡市但東町産「山うど」, 7 March 2018](https://www.ja-tajima.or.jp/agricultural/report/2018/03/post_695.html).
