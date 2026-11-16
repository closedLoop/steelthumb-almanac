---
type: Crop
title: Pioppino (Cyclocybe aegerita)
status: draft
sources:
  - id: frings_2020_pmc
    title: 'Frings et al. (2020) — Cyclocybe aegerita phylogeny, white-rot wood decay, and strain complexes'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/
  - id: icar_dmr_black_poplar
    title: 'ICAR-DMR Solan — Black Poplar Mushroom (Agrocybe aegerita) Cultivation Folder'
    resource: https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf
  - id: rezaeian_2022_ajom
    title: 'Rezaeian et al. (2022) — Substrate C:N ratio and cultivation performance of Cyclocybe aegerita'
    resource: https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf
  - id: north_spore_pioppino
    title: 'North Spore — Pioppino Grain Spawn & Fruiting Conditions'
    resource: https://northspore.com/products/pioppino-grain-spawn
  - id: outgrow_pioppino
    title: 'Out-Grow — How to Grow Pioppino Mushrooms (Agrocybe aegerita)'
    resource: https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita
  - id: field_forest_pioppino
    title: 'Field & Forest Products — Pioppini (Cyclocybe aegerita) Block Production Strain'
    resource: https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/
  - id: mycelia_m4101
    title: 'Mycelia — M4101 Cyclocybe aegerita Strain & Fly Management Note'
    resource: https://mycelia.be/m4101-cyclocybe-aegerita/
  - id: kuo_2021_agrocybe
    title: 'MushroomExpert.com (2021) — Agrocybe & Cyclocybe Taxonomy and Morphology'
    resource: https://www.mushroomexpert.com/agrocybe.html
  - id: grocycle_pioppino
    title: 'GroCycle — Pioppino Mushroom Identification, Hosts, and Culinary Characteristics'
    resource: https://grocycle.com/pioppino-mushrooms/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pioppino-fungal-identity
      kind: descriptive
      statement: >-
        Pioppino (Cyclocybe aegerita, historically treated as Agrocybe aegerita or
        Agrocybe cylindracea in family Tubariaceae) produces saprotrophic fungi
        fruiting bodies rather than true plants, growing natively in dense
        clusters on white-rot decaying broadleaf wood such as black poplar
        (Populus) and willow (Salix).
      evidence:
        - source_id: frings_2020_pmc
          relation: supports
          locator: Abstract & Introduction
        - source_id: kuo_2021_agrocybe
          relation: supports
          locator: Cyclocybe aegerita taxonomic notes
        - source_id: grocycle_pioppino
          relation: supports
          locator: Natural Hosts & Identification
    - id: pioppino-substrate-formulas
      kind: recommendation
      statement: >-
        Indoor production uses fully sterilized (not merely pasteurized)
        supplemented broadleaf hardwood sawdust/pellets (for example oak, alder,
        or maple without resinous softwoods) or chopped wheat straw hydrated to
        about 60-65% moisture and amended with 5-20% cereal bran or soy hulls
        plus 1% gypsum and 1% lime.
      quantity:
        property: substrate_moisture_fraction
        min: 60
        max: 65
        unit: '%'
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: Substrate wetting & autoclave sterilization section
        - source_id: rezaeian_2022_ajom
          relation: supports
          locator: '78% wheat straw + 20% wheat bran (194% BE) vs 73% wood chip + supplement (123% BE)'
        - source_id: outgrow_pioppino
          relation: supports
          locator: Sawdust and Straw Formulas & 15 PSI sterilization
    - id: pioppino-colonization-climate
      kind: recommendation
      statement: >-
        Incubate inoculated grain spawn and bulk bags in dark or dim conditions
        at 23-26 C (73-79 F) for 20-30 days; expect finer, wispier white hyphae
        than on oyster or shiitake grain, avoiding high-heat stalls or overly
        wet grain.
      quantity:
        property: colonization_temperature
        min: 23
        max: 26
        unit: degC
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: Spawn run 23-26 C for 25-30 days
        - source_id: outgrow_pioppino
          relation: supports
          locator: Step 3 and Step 6 colonization (75-79 F / 20-28 days)
        - source_id: field_forest_pioppino
          relation: supports
          locator: Finer mycelium appearance warning
    - id: pioppino-pinning-strain-divergence
      kind: descriptive
      statement: >-
        Fruiting temperature and pinning triggers differ markedly across
        cultivated Cyclocybe aegerita clades and commercial strains: temperate
        block strains typically require a cold shock down to 10-18 C (50-65 F)
        for pinning and maturation, mid-temperature commercial block strains fruit
        at 18-22 C (65-72 F), and heat-adapted Indian protocols fruit at 25-28 C
        (77-82 F).
      quantity:
        property: temperate_fruiting_temperature
        min: 13
        max: 18
        unit: degC
      evidence:
        - source_id: north_spore_pioppino
          relation: supports
          locator: Fruiting temp 55-65 F
        - source_id: outgrow_pioppino
          relation: supports
          locator: Cold trigger 50-60 F for 3-7 days, fruiting 55-65 F
        - source_id: field_forest_pioppino
          relation: qualifies
          locator: Mid-temp block strain 65-72 F
        - source_id: icar_dmr_black_poplar
          relation: qualifies
          locator: ICAR cropping room 25-28 C and 80-85% RH
        - source_id: frings_2020_pmc
          relation: supports
          locator: European vs East Asian clade fruiting differences
    - id: pioppino-light-co2-diagnostics
      kind: recommendation
      statement: >-
        Provide 12 hours daily of moderate light (500-1,000 lux), 85-100%
        relative humidity without wetting fragile pins directly, and 4-8 fresh
        air exchanges per hour keeping CO2 below 2,000 ppm; inadequate light or
        elevated CO2 causes stretched, spindly stems topped by tiny underdeveloped
        caps.
      quantity:
        property: fruiting_co2_max
        value: 2000
        unit: ppm
      evidence:
        - source_id: north_spore_pioppino
          relation: supports
          locator: Primordia 95-100% RH, fruitbody 85-95% RH, CO2 < 2000 ppm
        - source_id: outgrow_pioppino
          relation: supports
          locator: FAE 4-8/hr, 500-1,000 lux light, high-CO2 spindly-stem diagnosis
        - source_id: field_forest_pioppino
          relation: supports
          locator: Moisture-sensitive pins warning
    - id: pioppino-fly-pest-and-harvest
      kind: recommendation
      statement: >-
        Screen fruiting rooms against mushroom flies to which Cyclocybe aegerita
        is unusually attractive, and cut clusters cleanly at the substrate base
        as convex brown caps expand and gills just peek out around the intact or
        thinning partial veil—before caps flatten or cup upward and dump heavy
        tobacco-brown spores.
      evidence:
        - source_id: mycelia_m4101
          relation: supports
          locator: Attractiveness to flies and 3-5 cm cap / 1 cm stem proportions
        - source_id: outgrow_pioppino
          relation: supports
          locator: Harvest timing & clean base cutting
        - source_id: rezaeian_2022_ajom
          relation: supports
          locator: Harvest before veil break / full cap flattening
        - source_id: kuo_2021_agrocybe
          relation: supports
          locator: Dark brown spore print & membranous annulus
    - id: pioppino-culinary-cooking
      kind: recommendation
      statement: >-
        Cook pioppino fruiting bodies thoroughly before eating rather than serving
        raw, and sample a modest portion on first consumption to check
        individual digestive tolerance.
      evidence:
        - source_id: north_spore_pioppino
          relation: supports
          locator: Thorough cooking and small initial serving advisory
---

# Pioppino (*Cyclocybe aegerita*)

Pioppino (*Cyclocybe aegerita*, also sold and indexed under its older name *Agrocybe aegerita* / *Agrocybe cylindracea*) produces **fungi fruiting bodies rather than true plants**. <a id="pioppino-fungal-identity"></a>In nature it is a white-rot wood decomposer (family Tubariaceae) clustering on dying broadleaf hardwoods, especially black poplar (*Populus*) and willow (*Salix*) [^frings_2020_pmc] [^kuo_2021_agrocybe] [^grocycle_pioppino]. Because *Cyclocybe* strains span distinct European and East Asian breeding lineages ("*C. chaxingu*" / tea-tree mushroom) [^frings_2020_pmc], match fruiting temperature and substrate expectations to the purchased strain rather than assuming one universal recipe.

## Quick reference

| Dimension | Practical baseline & condition-dependent notes |
| --- | --- |
| **Material** | Cultivated **fungi fruiting bodies** of *Cyclocybe aegerita* (syn. *Agrocybe aegerita*/*cylindracea*) [^frings_2020_pmc]; maintain strain identity—never treat spawn strains as plant cultivars and do not use grain spawn on outdoor logs [^north_spore_pioppino]. |
| **Substrate / Logs** | **Indoor bags:** 60–65% moisture supplemented broadleaf hardwood sawdust/pellets (oak, alder, maple, poplar—no resinous softwoods) or chopped wheat straw with 5–20% cereal bran or soy hulls + 1% gypsum/lime, pressure-sterilized at 15–22 PSI (not merely pasteurized) [^icar_dmr_black_poplar] [^rezaeian_2022_ajom] [^outgrow_pioppino]. **Logs:** freshly felled poplar/willow/hardwood logs using plug or sawdust spawn only [^mycelia_m4101] [^grocycle_pioppino]. |
| **Inoculation & Run** | Inoculate cooled sterilized grain at 3–5 cc liquid culture per 1 lb bag or expand at 2–10% grain spawn by wet substrate weight; incubate in dark/dim air at 23–26 °C (73–79 °F) for 20–30 days [^icar_dmr_black_poplar] [^outgrow_pioppino]. Expect finer, wispier mycelium than oyster mushrooms [^field_forest_pioppino]. |
| **Fruiting Climate & Sanitation** | Temperate strains require a drop to 10–15 °C (50–60 °F) for 3–7 days and mature at 13–18 °C (55–65 °F) with 95–100% pinning RH easing to 85–95% RH [^north_spore_pioppino] [^outgrow_pioppino]; mid-temp strains fruit at 18–22 °C (65–72 °F) [^field_forest_pioppino]; Indian warm protocols run 25–28 °C / 80–85% RH [^icar_dmr_black_poplar]. Run 12 h/day indirect light (500–1,000 lux), keep CO2 < 2,000 ppm (4–8 FAE/h), and screen vents tightly against mushroom flies [^mycelia_m4101] [^outgrow_pioppino]. |
| **Diagnostics / Investigate** | **Leggy stems + tiny pinhead caps** -> CO2 > 2,000 ppm or insufficient directional light: boost FAE and verify 500–1,000 lux lighting before blaming nutrition [^outgrow_pioppino]. **Zero pins after 14 days on colonized block** -> temperate strain lacked a genuine 10–15 °C cool drop or stalled under excessive CO2 [^outgrow_pioppino]. **Aborted/shriveled young pins** -> RH dipped or airflow blew across fragile primordia; mist chamber walls rather than blocks directly [^north_spore_pioppino] [^field_forest_pioppino]. **Heavy brown dust** -> harvest missed veil opening [^kuo_2021_agrocybe] [^outgrow_pioppino]. |
| **Harvest & Storage** | Cut whole clusters cleanly at the substrate base before caps flatten/cup upward and dump dark tobacco-brown spores (2.5–5 cm expanding caps with gills just peeking at margin) [^kuo_2021_agrocybe] [^outgrow_pioppino]. Refrigerate breathable 7–10 days or dehydrate [^icar_dmr_black_poplar]. Second flushes are slower and often less dependable than first flushes [^north_spore_pioppino]. |
| **Safety & Lookalikes** | Cook all *Cyclocybe* fruiting bodies thoroughly and try a small cooked test portion first [^north_spore_pioppino]. Never eat unverified outdoor *Agrocybe*/*Cyclocybe* lookalikes (*A. praecox*, *A. rivulosa* on woodchips) or little brown wood mushrooms without formal mycological identification [^grocycle_pioppino]. |
| **Sources / Gaps** | High confidence on indoor bag C:N/supplement biology, sterilization, CO2/light morphogenesis, and temperate vs Indian fruiting windows [^frings_2020_pmc] [^icar_dmr_black_poplar] [^rezaeian_2022_ajom]. Quantitative outdoor poplar-log plug yield curves remain under-documented in peer-reviewed US extension trials. |

## Substrates, strain divergence, and climate balance

<a id="pioppino-substrate-formulas"></a>Unlike low-nutrient oyster straw pasteurization, *Cyclocybe aegerita* responds strongly to nitrogen supplementation and therefore requires full pressure sterilization (15–22 PSI for 90–120 minutes) to prevent *Trichoderma* and bacterial blooms [^icar_dmr_black_poplar] [^outgrow_pioppino]. In controlled Iranian trials, a high-nitrogen 78% wheat straw + 20% wheat bran + 1% gypsum + 1% lime mix reached 194% biological efficiency (BE), outperforming a 73% wood-chip + 10% bran + 10% cottonseed meal + 5% wheat seed formulation at 123% BE [^rezaeian_2022_ajom], whereas ICAR's 5–10% bran protocol yields roughly 60% BE on first-wave warm systems [^icar_dmr_black_poplar]. Avoid resinous conifer sawdust (pine, cedar, spruce), whose phenolics inhibit *C. aegerita* hyphae [^outgrow_pioppino].

<a id="pioppino-colonization-climate"></a>Keep inoculated grain and sawdust/straw blocks sealed at 23–26 °C (73–79 °F) for 20–30 days [^icar_dmr_black_poplar] [^outgrow_pioppino]. Because *C. aegerita* grows finer, less cottony hyphae than *Pleurotus*, judge grain readiness by even fine coverage and firm binding rather than expecting dense thick white ropey mats [^field_forest_pioppino].

<a id="pioppino-pinning-strain-divergence"></a>Fruiting triggers depend heavily on lineage [^frings_2020_pmc]: temperate North American and European cultures generally stall if held above 20 °C and require a drop to 10–15 °C (50–60 °F) followed by 13–18 °C (55–65 °F) fruiting [^north_spore_pioppino] [^outgrow_pioppino], whereas Field & Forest's commercial block strain fruits best at 18–22 °C (65–72 °F) [^field_forest_pioppino] and ICAR's warm-adapted selection produces at 25–28 °C [^icar_dmr_black_poplar].

## Environmental cues, fly pressure, and harvest timing

<a id="pioppino-light-co2-diagnostics"></a>During pinning, keep chamber humidity at 95–100% RH without letting liquid water pool on delicate young primordia, easing to 85–95% RH once caps swell [^north_spore_pioppino]. Maintain 4–8 fresh air exchanges per hour (CO2 < 2,000 ppm) alongside 12 hours/day of 500–1,000 lux illumination; low light or elevated CO2 quickly triggers long, slender stems crowned with miniature caps [^outgrow_pioppino].

<a id="pioppino-fly-pest-and-harvest"></a>Mycelia notes that *C. aegerita* clusters attract fungus gnats and sciarid/phorid flies more strongly than many other cultivated wood mushrooms, making fine insect screening essential between harvests [^mycelia_m4101]. Harvest promptly using a sharp sanitized knife cleanly at the cluster base just as chestnut-brown caps begin opening from convex toward plane and gills peek beside the fragile ring/partial veil—delaying until caps flatten releases dense dark-brown spore dust and turns long stems woody [^kuo_2021_agrocybe] [^rezaeian_2022_ajom] [^outgrow_pioppino]. <a id="pioppino-culinary-cooking"></a>Cook fresh or rehydrated mushrooms thoroughly and test personal tolerance with a modest cooked portion first [^north_spore_pioppino].

## Related procedures & dossiers

- [Establish and colonize pioppino substrates](../procedures/establish-pioppino.md)
- [Fruit, harvest, and store pioppino](../procedures/harvest-pioppino.md)
- [Pioppino research dossier](../sources/pioppino-research.md)

## Sources

[^frings_2020_pmc]: Frings et al. (2020), *Fungal Biology & Biotechnology* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/)
[^icar_dmr_black_poplar]: ICAR-Directorate of Mushroom Research (Solan), *Black Poplar Mushroom Cultivation Folder* — [https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf](https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf)
[^rezaeian_2022_ajom]: Rezaeian et al. (2022), *Asian Journal of Mycology* 5(1) — [https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf](https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf)
[^north_spore_pioppino]: North Spore, *Pioppino Grain Spawn & Cultivation Guide* — [https://northspore.com/products/pioppino-grain-spawn](https://northspore.com/products/pioppino-grain-spawn)
[^outgrow_pioppino]: Out-Grow, *How to Grow Pioppino Mushrooms (Agrocybe aegerita)* — [https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita](https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita)
[^field_forest_pioppino]: Field & Forest Products, *Pioppini Grain Spawn — Block Production Strain* — [https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/](https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/)
[^mycelia_m4101]: Mycelia, *M4101 Cyclocybe aegerita* — [https://mycelia.be/m4101-cyclocybe-aegerita/](https://mycelia.be/m4101-cyclocybe-aegerita/)
[^kuo_2021_agrocybe]: Kuo, M. (2021), *MushroomExpert.com — The Genus Agrocybe* — [https://www.mushroomexpert.com/agrocybe.html](https://www.mushroomexpert.com/agrocybe.html)
[^grocycle_pioppino]: GroCycle, *The Ultimate Guide to Pioppino Mushrooms* — [https://grocycle.com/pioppino-mushrooms/](https://grocycle.com/pioppino-mushrooms/)
