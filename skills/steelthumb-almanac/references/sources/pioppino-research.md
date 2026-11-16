---
type: Source
title: Pioppino (Cyclocybe aegerita) Evidence & Cultivation Research Dossier
status: draft
sources:
  - id: frings_2020_pmc
    title: 'Frings et al. (2020) — Cyclocybe aegerita phylogeny and lignocellulolytic physiology'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/
  - id: icar_dmr_black_poplar
    title: 'ICAR-DMR Solan — Black Poplar Mushroom Cultivation Folder'
    resource: https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf
  - id: rezaeian_2022_ajom
    title: 'Rezaeian et al. (2022) — Substrate C:N ratio and cultivation performance of Cyclocybe aegerita'
    resource: https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf
  - id: north_spore_pioppino
    title: 'North Spore — Pioppino Grain Spawn & Fruiting Parameters'
    resource: https://northspore.com/products/pioppino-grain-spawn
  - id: outgrow_pioppino
    title: 'Out-Grow — Pioppino Sawdust & Straw Grow Guide'
    resource: https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita
  - id: field_forest_pioppino
    title: 'Field & Forest Products — Pioppini Block Production Strain'
    resource: https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/
  - id: mycelia_m4101
    title: 'Mycelia — M4101 Cyclocybe aegerita'
    resource: https://mycelia.be/m4101-cyclocybe-aegerita/
  - id: kuo_2021_agrocybe
    title: 'MushroomExpert.com (2021) — Agrocybe / Cyclocybe Taxonomy'
    resource: https://www.mushroomexpert.com/agrocybe.html
  - id: grocycle_pioppino
    title: 'GroCycle — Pioppino Mushrooms Hosts & Wild Lookalikes'
    resource: https://grocycle.com/pioppino-mushrooms/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: research-pioppino-taxonomy-divergence
      kind: descriptive
      statement: >-
        Molecular systematics separates Cyclocybe aegerita (syn. Agrocybe
        aegerita / cylindracea) in Tubariaceae from Agrocybe sensu stricto and
        shows measurable genetic and fruiting differences between European and
        Asian ("C. chaxingu") cultivation lineages, explaining seemingly
        conflicting 13-18 C temperate vs 25-28 C warm fruiting windows.
      evidence:
        - source_id: frings_2020_pmc
          relation: supports
          locator: Phylogeny & temperate vs Asian clade physiology
        - source_id: north_spore_pioppino
          relation: supports
          locator: '55-65 F fruiting window'
        - source_id: field_forest_pioppino
          relation: qualifies
          locator: '65-72 F mid-temperature strain'
        - source_id: icar_dmr_black_poplar
          relation: qualifies
          locator: '25-28 C Indian fruiting window'
        - source_id: kuo_2021_agrocybe
          relation: supports
          locator: Taxonomic revision notes
    - id: research-pioppino-be-comparison
      kind: descriptive
      statement: >-
        Published biological efficiency (BE) varies substantially with C:N
        supplementation and strain: wheat straw + 20% wheat bran reached 194% BE
        vs 123% BE on supplemented wood chips in Rezaeian et al. (2022) and ~60%
        BE under ICAR's 5-10% bran protocol, while excessive supplement ratios
        above ~20% raise contamination pressure unless strictly sterilized at
        15-22 PSI.
      evidence:
        - source_id: rezaeian_2022_ajom
          relation: supports
          locator: '194% vs 123% BE C:N substrate trials'
        - source_id: icar_dmr_black_poplar
          relation: qualifies
          locator: '5-10% bran & ~60% BE'
        - source_id: outgrow_pioppino
          relation: supports
          locator: '15 PSI sterilization and <=20% supplement guardrail'
    - id: research-pioppino-gaps
      kind: descriptive
      statement: >-
        Quantitative multi-year yield trials on outdoor Populus/Salix logs and
        non-plant lookalike toxicological testing outside domestic spawn strains
        remain scarce compared to controlled indoor bag studies.
      evidence:
        - source_id: grocycle_pioppino
          relation: supports
          locator: Poplar/willow host distribution & wild Agrocybe comparisons
        - source_id: mycelia_m4101
          relation: supports
          locator: Plug availability and sciarid/fly susceptibility
---

# Pioppino (*Cyclocybe aegerita*) Evidence & Cultivation Research Dossier

This dossier aggregates primary mycological literature, institutional extension folders, and commercial spawn sheets supporting [pioppino](../crops/pioppino.md), [establish-pioppino](../procedures/establish-pioppino.md), and [harvest-pioppino](../procedures/harvest-pioppino.md).

## Taxonomy, clade splits, and conflicting temperature guidance

<a id="research-pioppino-taxonomy-divergence"></a>Phylogenetic revisions moved the cultivated black poplar mushroom out of *Agrocybe* sensu stricto into *Cyclocybe aegerita* within Tubariaceae, and Frings et al. (2020) documented clear divergence between European *C. aegerita* isolates and East Asian "*C. chaxingu*" lineages [^frings_2020_pmc] [^kuo_2021_agrocybe]. That divergence resolves an apparent contradiction in cultivation manuals:

- **North American temperate block strains (North Spore / Out-Grow):** require a 10–15 °C (50–60 °F) chill shock and fruit at 13–18 °C (55–65 °F) [^north_spore_pioppino] [^outgrow_pioppino].
- **Field & Forest mid-temperature strain:** fruits cleanly at 18–22 °C (65–72 °F) [^field_forest_pioppino].
- **ICAR-DMR Solan warm-climate India protocol:** incubates at 23–26 °C and fruits at 25–28 °C with 80–85% RH [^icar_dmr_black_poplar].

## Substrate C:N ratio and biological efficiency dispersion

<a id="research-pioppino-be-comparison"></a>Because *C. aegerita* is a moderate white-rot saprotroph lacking aggressive lignin degradation compared to strict hardwood specialists [^frings_2020_pmc], nitrogen supplementation strongly governs yield [^rezaeian_2022_ajom]:

- **194% BE:** 78% wheat straw + 20% wheat bran + 1% gypsum + 1% lime [^rezaeian_2022_ajom].
- **123% BE:** 73% wood chips + 10% wheat bran + 10% cottonseed meal + 5% wheat seed [^rezaeian_2022_ajom].
- **~60% BE:** wheat straw or sawdust + 5–10% wheat bran autoclaved at 22 PSI for 1.5–2 hours [^icar_dmr_black_poplar].

Higher supplement loads (>15–20% bran or soy hulls) cannot safely be pasteurized and demand full 15–22 PSI sterilization plus low-contamination transfer hygiene [^outgrow_pioppino].

## Operational caveats and remaining research gaps

<a id="research-pioppino-gaps"></a>Key unresolved gaps include multi-year outdoor *Populus* / *Salix* log biological efficiency benchmarks [^grocycle_pioppino], quantified economic thresholds for mushroom-fly exclusion [^mycelia_m4101], and objective first-flush vs second-flush yield ratios across temperate spawn suppliers [^north_spore_pioppino].

## Sources

[^frings_2020_pmc]: Frings et al. (2020), *Fungal Biology & Biotechnology* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7541202/)
[^icar_dmr_black_poplar]: ICAR-DMR Solan, *Black Poplar Mushroom Cultivation Folder* — [https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf](https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf)
[^rezaeian_2022_ajom]: Rezaeian et al. (2022), *Asian J. Mycology* — [https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf](https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf)
[^north_spore_pioppino]: North Spore, *Pioppino Grain Spawn* — [https://northspore.com/products/pioppino-grain-spawn](https://northspore.com/products/pioppino-grain-spawn)
[^outgrow_pioppino]: Out-Grow, *How to Grow Pioppino Mushrooms* — [https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita](https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita)
[^field_forest_pioppino]: Field & Forest Products, *Pioppini Grain Spawn* — [https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/](https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/)
[^mycelia_m4101]: Mycelia, *M4101 Cyclocybe aegerita* — [https://mycelia.be/m4101-cyclocybe-aegerita/](https://mycelia.be/m4101-cyclocybe-aegerita/)
[^kuo_2021_agrocybe]: Kuo, M. (2021), *MushroomExpert.com* — [https://www.mushroomexpert.com/agrocybe.html](https://www.mushroomexpert.com/agrocybe.html)
[^grocycle_pioppino]: GroCycle, *Pioppino Mushrooms* — [https://grocycle.com/pioppino-mushrooms/](https://grocycle.com/pioppino-mushrooms/)
