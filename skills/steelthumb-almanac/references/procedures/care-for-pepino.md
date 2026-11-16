---
type: Procedure
title: Manage Climate, Blossom Set, Pests, and Viral Hygiene in Pepino
status: draft
sources:
  - id: ucanr_slo_pepino
    title: 'UC ANR Master Gardeners San Luis Obispo: Pepino Dulce'
    resource: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
  - id: pfaf_pepino
    title: 'Plants For A Future (PFAF): Solanum muricatum'
    resource: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
  - id: ncsu_blossom_drop
    title: 'NC State Cooperative Extension: Blossom Drop'
    resource: https://burke.ces.ncsu.edu/blossom-drop/
  - id: hanssen_2010_pepmv
    title: 'Hanssen & Thomma. 2010. Pepino mosaic virus (Molecular Plant Pathology, PMC6640333)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
  - id: cdfa_pepmv
    title: 'California Department of Food and Agriculture (CDFA): Pepino mosaic virus Pest Rating'
    resource: https://blogs.cdfa.ca.gov/Section3162/?p=732
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ishikawa_2019_pepino
    title: 'Ishikawa & Takahata. 2019. Insect and mite pests of pepino (Solanum muricatum Ait.) in Japan (Biodiversity Data Journal 7:e36453)'
    resource: https://bdj.pensoft.net/article/36453/
  - id: ucipm_nematodes
    title: 'UC IPM Floriculture & Ornamental Nurseries: Nematodes'
    resource: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pepino.md
  claims:
    - id: pepino-frost-threshold
      kind: descriptive
      statement: 'Frost below -3 C (27 F) kills top foliage on unprotected pepino; shelter overwintered stock or move containers into cool frost-free cover.'
      quantity:
        property: frost_damage_temperature
        value: -3
        unit: C
        basis: foliage dieback temperature
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Cultivation details'
    - id: pepino-heat-shade-irrigation
      kind: recommendation
      statement: 'When daytime heat approaches 30 C (86 F) or warm nights exceed 24 C (75 F), provide light afternoon shade and steady drip moisture while withholding extra nitrogen to limit pollen sterility and blossom drop.'
      quantity:
        property: daytime_heat_stress_threshold
        value: 30
        unit: C
        basis: flower abortion threshold
      evidence:
        - source_id: pfaf_pepino
          relation: supports
          locator: 'Cultivation details'
        - source_id: ncsu_blossom_drop
          relation: supports
          locator: 'Blossom Drop triggers'
        - source_id: ucanr_slo_pepino
          relation: supports
          locator: 'Pollination and watering'
    - id: pepino-key-arthropod-monitoring
      kind: recommendation
      statement: 'Scout shoots and undersides of pepino leaves weekly for onion thrips (Thrips tabaci), two-spotted spider mites (Tetranychus urticae), whiteflies (Bemisia tabaci, Trialeurodes vaporariorum), aphids, and flea beetles.'
      evidence:
        - source_id: ishikawa_2019_pepino
          relation: supports
          locator: 'Abstract / Discussion'
    - id: pepino-pepmv-sanitation-rogueing
      kind: recommendation
      statement: 'Handle healthy blocks before suspect Solanaceae beds, disinfect tools between plants with hot soapy water and virucide, avoid recirculating water, and promptly rogue virus-symptomatic bushes rather than propagating from them.'
      evidence:
        - source_id: hanssen_2010_pepmv
          relation: supports
          locator: 'Transmission & Control'
        - source_id: cdfa_pepmv
          relation: supports
          locator: 'Sanitation & Hosts'
        - source_id: rhs_tomato_viruses
          relation: supports
          locator: 'Control'
        - source_id: ucipm_nematodes
          relation: supports
          locator: 'Irrigation sanitation'
---

Ongoing season management for [Pepino](../crops/pepino.md), focused on keeping bloom inside the mild temperature band and preventing vector-borne and mechanical *Solanaceae* diseases.

## Steps

1. **Protect against both chill and heat spikes:**
   - <a id="pepino-frost-threshold"></a>Cover or shift container plants under frost-free protection before freezes hit `-3 C` (`27 F`), which kills top growth back[^pfaf_pepino].
   - <a id="pepino-heat-shade-irrigation"></a>Where coastal marine cooling is absent and temperatures approach `30 C` (`86 F`) by day or exceed `24 C` (`75 F`) by night (or dip below `13 C` / `55 F` at night), drape `30–50%` afternoon shade cloth, irrigate steadily at the root zone without waterlogging, and avoid excess nitrogen because heat/cold/high-N combinations make Solanaceae pollen tacky and trigger heavy flower drop[^pfaf_pepino][^ncsu_blossom_drop]. In cool coastal sites with calm air, light flower cluster vibration or bee visits can raise fruit set on self-fertile/parthenocarpic cultivars[^ucanr_slo_pepino].
2. **Support heavy trusses off damp soil:** Tie sprawling stems lightly to stakes or low wire cages and mulch beneath developing fruit so low-hanging berries stay dry, unblemished, and out of splashed soil harboring nematodes[^ucanr_slo_pepino][^ucipm_nematodes].
3. **Monitor insect, mite, and nematode pressure:** <a id="pepino-key-arthropod-monitoring"></a>Inspect leaf undersides weekly for the three dominant pests identified across Japanese pepino surveys—onion thrips (*Thrips tabaci*), two-spotted spider mites (*Tetranychus urticae*), and silverleaf/cotton whiteflies (*Bemisia tabaci*)—as well as greenhouse whiteflies (*Trialeurodes vaporariorum*), aphids (*Myzus persicae*, *Aphis gossypii*), and flea beetles (*Epitrix hirtipennis*)[^ishikawa_2019_pepino]. Do not overhead-splash foliage in warm weather; wet foliage spreads foliar nematodes (*Aphelenchoides*) between overlapping leaves[^ucipm_nematodes].
4. **Enforce strict tomato-virus (`PepMV`) hygiene:** <a id="pepino-pepmv-sanitation-rogueing"></a>Because *Pepino mosaic virus* transfers on hands, clothing, blades, bumblebees, and recirculating drain water—and has no chemical cure once inside the plant[^hanssen_2010_pepmv][^cdfa_pepmv]—work pepino and tomato beds in clean-to-suspect order, scrub tools in hot soapy water plus `Virkon S` between plants, rogue and bag mosaicked bushes immediately, and control weeds (*Solanum nigrum*, *Datura*) around beds[^rhs_tomato_viruses][^cdfa_pepmv][^ucipm_nematodes].

## Diagnostics Summary

- **Blossoms dropping clean at abscission joint without fruit swell:** Likely heat `>30 C`, hot nights `>24 C`, chill `<13 C`, moisture stress, or excess nitrogen[^pfaf_pepino][^ncsu_blossom_drop].
- **Pale mosaic mottling, leaf bubbling/"nettlehead", stunted shoots, or marbled ripe fruit:** Suspect `PepMV`, `CMV`, `ToMV`, or `TSWV` spread via tools, aphids, or thrips; pull and dispose of plant in sealed bag (never compost)[^hanssen_2010_pepmv][^rhs_tomato_viruses].
- **Bronze stippling with fine webbing (`T. urticae`), silvery thrips streaks (`T. tabaci`), or sticky honeydew/sooty mold (`B. tabaci` / aphids):** Act promptly with targeted horticultural oil, insecticidal soap, or predatory mite/beneficial releases while checking nearby tomatoes and peppers[^ishikawa_2019_pepino].

[^ucanr_slo_pepino]: https://ucanr.edu/blog/uc-master-gardeners-diggin-it-slo/article/pepino-dulce
[^pfaf_pepino]: https://pfaf.org/user/plant.aspx?latinname=Solanum+muricatum
[^ncsu_blossom_drop]: https://burke.ces.ncsu.edu/blossom-drop/
[^hanssen_2010_pepmv]: https://pmc.ncbi.nlm.nih.gov/articles/PMC6640333/
[^cdfa_pepmv]: https://blogs.cdfa.ca.gov/Section3162/?p=732
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ishikawa_2019_pepino]: https://bdj.pensoft.net/article/36453/
[^ucipm_nematodes]: https://ipm.ucanr.edu/agriculture/floriculture-and-ornamental-nurseries/nematodes/
