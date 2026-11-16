---
type: Crop
title: Surinam cherry
description: 'Eugenia uniflora (pitanga), a ribbed tropical-subtropical Myrtaceae shrub-tree with dark-purple sweeter selections, resinous unripe fruit, seed toxicity, and regional invasiveness restrictions.'
status: draft
tags:
- crop
- fruit-and-nut
- myrtaceae
- eugenia
- perennial
- tropical
- subtropical
- invasive-caution
sources:
- id: grin-uniflora
  title: 'USDA-ARS GRIN-Global — Taxon: Eugenia uniflora L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16210
- id: morton-surinam
  title: 'Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/surinam_cherry.html
- id: nparks-uniflora
  title: 'Singapore NParks Flora & Fauna Web — Eugenia uniflora L.'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996
- id: uf-assessment-uniflora
  title: 'UF/IFAS Assessment of Non-Native Plants in Florida''s Natural Areas — Eugenia uniflora'
  resource: https://assessment.ifas.ufl.edu/assessments/eugenia-uniflora/
- id: uf-fp202
  title: 'Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Eugenia uniflora: Surinam Cherry, UF/IFAS Extension FPS-202 (rev. October 2023)'
  resource: https://ask.ifas.ufl.edu/publication/FP202/pdf
- id: icraf-uniflora
  title: 'C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-uniflora
    kind: descriptive
    statement: 'Surinam cherry (Eugenia uniflora L., Myrtaceae; Brazilian Portuguese pitanga) is a South American native evergreen shrub or small tree to 7.5 m bearing 7- to 8-ribbed oblate fruits.'
    applicability:
      conditions: 'Taxonomic identity and botanical description from South America into warm-climate cultivation.'
    evidence:
    - source_id: grin-uniflora
      relation: supports
      locator: Nomenclature and Common Names
    - source_id: morton-surinam
      relation: supports
      locator: Botany and Origin and Distribution
  - id: purple-vs-red-types
    kind: descriptive
    statement: 'Two primary fruit-color forms exist: common bright-red types and rarer dark-crimson to purplish-maroon ("black") selections, with dark-fruited types generally sweeter and less resinous than bright-red types.'
    applicability:
      conditions: 'Cultivar and biotype selection comparison documented in Florida and tropical evaluations; named clone trials remain limited.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Varieties
    - source_id: nparks-uniflora
      relation: supports
      locator: Fruit description
  - id: invasive-caution
    kind: recommendation
    statement: 'Check regional invasive-species restrictions before planting: UF/IFAS classifies Eugenia uniflora as Invasive and Not Recommended for South Florida (advising removal of existing plants) and Caution in Central and North Florida because birds disperse seeds into native hammocks.'
    applicability:
      conditions: 'Applies strictly to Florida and analogously warm humid regions where birds naturalize escapees; indoor containers or cool-winter zones differ.'
    evidence:
    - source_id: uf-assessment-uniflora
      relation: supports
      locator: Conclusions by Zone (South Invasive; Central/North Caution)
    - source_id: uf-fp202
      relation: supports
      locator: Page 1 FISC Category 1 invasive advisory
  - id: drop-ripe-harvest
    kind: recommendation
    statement: 'Pick Surinam cherries only when deeply colored (scarlet or dark purple-black) and detaching into the hand at the lightest touch; underripe red or orange fruits taste strongly resinous and turpentine-like.'
    applicability:
      conditions: 'Fresh dessert harvest across red and dark-purple types; requires daily or twice-daily picking.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Season and Harvesting
    - source_id: nparks-uniflora
      relation: supports
      locator: Ethnobotanical Uses
  - id: seed-and-pruning-toxicity
    kind: recommendation
    statement: 'Discard the resinous seeds before eating or feeding scraps to animals (diarrhea reported in dogs), and protect sensitive handlers against respiratory irritation from volatile foliar oils emitted during pruning.'
    applicability:
      conditions: 'Applies to fresh preparation, pet exposure, and heavy hedge shearing or leaf-crushing maintenance.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Toxicity
    - source_id: icraf-uniflora
      relation: supports
      locator: Poison and Essential Oils, p. 3
  - id: cold-hardiness
    kind: descriptive
    statement: 'Young plants suffer cold damage below -2.2 °C (28 °F), whereas well-established plants can survive brief drops to -5.6 °C (22 °F) with superficial foliage injury.'
    applicability:
      conditions: 'Subtropical and warm-temperate (USDA Zones 9B–11) field culture; brief radiation frosts rather than prolonged freezes.'
    evidence:
    - source_id: morton-surinam
      relation: supports
      locator: Climate
    - source_id: uf-fp202
      relation: supports
      locator: USDA hardiness zones 9B–11, p. 2
    quantity:
      property: minimum_survival_temperature_established
      unit: degC
      value: -5.6
---

# Surinam cherry

<a id="identity-uniflora"></a>
**Surinam cherry** (*Eugenia uniflora* L., Myrtaceae; *pitanga* in Brazil) is a multibranched evergreen shrub or small tree reaching up to 7.5 m native from the Guianas through Brazil, Paraguay, and Uruguay.[^grin-uniflora][^morton-surinam] Its bronze new flush matures into glossy aromatic foliage, followed by axillary white 4-petalled flowers and 7- to 8-ribbed oblate berries (2–4 cm wide) that turn from green to orange, bright red, or deep purplish-black.[^morton-surinam][^nparks-uniflora] Compare close temperate-subtropical Myrtaceae bush-fruits such as [feijoa](feijoa.md) where frost hardiness limits field planting.

## Cultivars, climate, and regional invasiveness

<a id="purple-vs-red-types"></a>
Home and orchard growers distinguish between the common bright-red form (*pitanga-vermelha*) and rarer dark-crimson to purplish-maroon ("black", *pitanga-roxa* / *pitanga-mulata*) selections: dark-fruited types are typically sweeter, milder, and noticeably less resinous than standard bright-red types (while retaining around 25 mg/100 g ascorbic acid compared with 34–44 mg/100 g in ripe red fruit).[^grin-uniflora][^morton-surinam][^nparks-uniflora]

<a id="cold-hardiness"></a>
Adapted from sea level to 1,800 m in tropical and subtropical climates (USDA Zones 9B–11), young plants are injured below -2.2 °C (28 °F), while established bushes endure brief freezes down to -5.6 °C (22 °F) with superficial tip burn.[^morton-surinam][^uf-fp202][^icraf-uniflora] Cold, dry winters turn mature leaves reddish before spring growth resumes.[^morton-surinam]

<a id="invasive-caution"></a>
**Regional invasive-plant caution:** Birds readily disperse the viable seeds.[^nparks-uniflora] In South Florida, UF/IFAS classifies *E. uniflora* as **Invasive and Not Recommended** (Category I), urging removal of existing shrubs to stop spread into native hammocks, and lists it under **Caution** (manage to prevent escape) in Central and North Florida.[^uf-assessment-uniflora][^uf-fp202] Never plant outdoors where local biosecurity rules restrict Myrtaceae woody weeds; grow in contained or non-escaping sites only where permitted.[^icraf-uniflora]

## Harvest timing and safety cautions

<a id="drop-ripe-harvest"></a>
**Resinous unripe flavor vs. drop-ripe harvest:** Surinam cherries develop quickly (about 3 weeks from bloom), but fruits picked while orange or merely red before full softening retain a harsh, turpentine-like resinous taste.[^morton-surinam] Wait until ribs swell, skin reaches deep scarlet or dark purple-black, and the berry drops into your hand at the lightest touch.[^morton-surinam][^nparks-uniflora]

<a id="seed-and-pruning-toxicity"></a>
**Safety warnings:** Remove and discard the 1–3 strongly resinous seeds before serving (whole fruits fed to dogs have caused diarrhea) and chill slit fruits 2–3 hours—optionally lightly sugared—to mellow aromatic oils.[^morton-surinam] During hedge trimming, crushed foliage releases pungent essential oils (citronellal, cineole, sesquiterpenes) that irritate the respiratory passages of sensitive pruners.[^morton-surinam][^icraf-uniflora]

## Quick reference

| Decision | Initial guidance |
| --- | --- |
| Material and selection | Choose grafted or air-layered **dark-purple / "black"** clones for milder fresh eating over volunteer bright-red seedlings; verify [invasive status before ordering](../procedures/establish-surinam-cherry.md#site-and-biosecurity) |
| Site, soil, and pH | Full sun (light shade tolerated); thrives across acid, neutral, or limestone soils (`sand`, `loam`, `clay`) with good drainage; [no salt tolerance](../procedures/establish-surinam-cherry.md#soil-and-salt) |
| Planting and spacing | Space **3–4 m** for specimen trees or **1–2 m × 5 m** (2–5 ft in-row) for fruiting screens; [transplant seedlings or clones after danger of frost](../procedures/establish-surinam-cherry.md#spacing-and-planting) |
| Pruning, water, and feeding | Left unpruned or lightly thinned for top yield; if hedged, keep top narrower than base; [irrigate evenly as fruit swells and feed quarterly](../procedures/establish-surinam-cherry.md#irrigation-and-pruning) |
| Diagnostics / investigate | Severe bitter turpentine taste = [picked too early before abscission](../procedures/harvest-surinam-cherry.md#abscission-cue); maggots in pulp = [Caribbean/Mediterranean fruit flies](../procedures/harvest-surinam-cherry.md#fruit-fly-sanitation); blowing over or decline = [white grubs or root rot](../procedures/establish-surinam-cherry.md#pests-and-rot) |
| Harvest and postharvest | [Gather daily or twice daily at lightest touch](../procedures/harvest-surinam-cherry.md#daily-pick); [slit vertically, seed, and chill 2–3 h](../procedures/harvest-surinam-cherry.md#chilling-and-prep) |
| Safety and biosecurity | **Seeds inedible** (GI upset in dogs); **respiratory irritant oils** when pruning; **UF/IFAS Invasive (South FL) / Caution (Central & North FL)** |
| Sources and gaps | Florida/Hawaii/Singapore primary sources; quantitative cultivar trials (sugar/resin scores by named clone) and container potting benchmarks remain limited — see [sources](../sources/surinam-cherry-research.md) |

[Establishment & care procedure](../procedures/establish-surinam-cherry.md) · [Harvest & preparation procedure](../procedures/harvest-surinam-cherry.md) · [Sources & synthesis](../sources/surinam-cherry-research.md).

[^grin-uniflora]: [USDA-ARS GRIN-Global — Taxon: Eugenia uniflora L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16210).
[^morton-surinam]: [Julia F. Morton — Surinam Cherry (Eugenia uniflora L.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/surinam_cherry.html).
[^nparks-uniflora]: [Singapore NParks Flora & Fauna Web — Eugenia uniflora L.](https://www.nparks.gov.sg/florafaunaweb/flora/1/9/1996).
[^uf-assessment-uniflora]: [UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas — Eugenia uniflora](https://assessment.ifas.ufl.edu/assessments/eugenia-uniflora/).
[^uf-fp202]: [Edward F. Gilman, Ryan W. Klein, and Gail Hansen — Eugenia uniflora: Surinam Cherry, UF/IFAS Extension FPS-202 (rev. October 2023)](https://ask.ifas.ufl.edu/publication/FP202/pdf).
[^icraf-uniflora]: [C. Orwa et al. — Agroforestree Database 4.0: Eugenia uniflora L. (World Agroforestry, 2009)](https://apps.worldagroforestry.org/treedb/AFTPDFS/Eugenia_uniflora.PDF).
