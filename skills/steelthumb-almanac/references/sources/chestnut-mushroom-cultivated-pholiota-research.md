---
type: Source
title: Chestnut Mushroom (Cultivated Pholiota adiposa) Research Dossier
status: draft
sources:
  - id: lou_2025_pmc
    title: 'Lou et al. (2025) — Pholiota adiposa mycelial physiology and high-temperature stress'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/
  - id: field_forest_pholiota
    title: 'Field & Forest Products — Edible Pholiota Mushrooms: Chestnut and Nameko'
    resource: https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/
  - id: field_forest_orange_lookalikes
    title: 'Field & Forest Products — Orange-Capped Fall Fruiting Mushrooms'
    resource: https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/
  - id: north_spore_chestnut
    title: 'North Spore — Species Spotlight: Chestnut Mushroom'
    resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut
  - id: spore_genetics_chestnut
    title: 'Spore Genetics — How to Cultivate Chestnut Mushrooms at Home'
    resource: https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/
  - id: outgrow_chestnut
    title: 'Out-Grow — How to Grow Chestnut Mushrooms (Pholiota adiposa)'
    resource: https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa
  - id: hoplite_chestnut
    title: 'Hoplite Farm — Chestnut Fruiting & Cold Shock Notes'
    resource: https://hoplitefarm.com/library/chestnut
  - id: sporebuddies_cracking
    title: 'SporeBuddies — Mushroom Cap Cracking & Humidity Management'
    resource: https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/
  - id: mushroom_mountain_pholiota
    title: 'Mushroom Mountain — Chestnut Fungus (Pholiota adiposa)'
    resource: http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: research-pholiota-nomenclature
      kind: descriptive
      statement: >-
        Molecular barcoding indicates North American cultivated "chestnut"
        strains marketed as Pholiota adiposa frequently cluster within the
        closely allied Pholiota aurivella complex, while British recipes using
        "chestnut mushroom" refer to brown-capped compost Agaricus bisporus
        (cremini) rather than wood-decay Pholiota; Nameko (Pholiota microspora)
        is a heavier-slime sister crop.
      evidence:
        - source_id: field_forest_pholiota
          relation: supports
          locator: P. adiposa vs P. aurivella & cremini nomenclature analysis
        - source_id: north_spore_chestnut
          relation: supports
          locator: UK cremini terminology contrast
        - source_id: field_forest_orange_lookalikes
          relation: supports
          locator: P. microspora vs P. adiposa/aurivella morphology
    - id: research-pholiota-thermal-humidity
      kind: descriptive
      statement: >-
        Cultivation parameters show consistent mycelial optimization (~25 C, pH
        6, lethal/stress injury by 35 C) and strong pinning dependence on chill
        induction (0-5 C for 2-5 days) paired with high fruiting RH (85-95%) to
        avoid radial cap cracking below 80% RH, though recommended fruiting-room
        temperatures vary from 55-65 F (Hoplite) to 64-66 F (Spore Genetics /
        Out-Grow) to 60-70 F ambient (North Spore).
      evidence:
        - source_id: lou_2025_pmc
          relation: supports
          locator: '25 C optimum vs 35 C stress, pH 6'
        - source_id: hoplite_chestnut
          relation: supports
          locator: '55-65 F fruiting, 90-95% RH, 48 h @ 40 F'
        - source_id: spore_genetics_chestnut
          relation: qualifies
          locator: '61-68 F (best 64-65 F), 85-90% RH, 3-5 d cold shock'
        - source_id: outgrow_chestnut
          relation: qualifies
          locator: '59-64 F pinning @ 95% RH -> 63-70 F fruiting @ 85-90% RH'
        - source_id: north_spore_chestnut
          relation: qualifies
          locator: '60-70 F ambient block guidance'
        - source_id: sporebuddies_cracking
          relation: supports
          locator: '<80% RH cap splitting threshold'
    - id: research-pholiota-safety-gaps
      kind: descriptive
      statement: >-
        Divergent gastric-tolerance reports across European and North American
        Pholiota adiposa / P. aurivella populations motivate thorough cooking and
        initial ~2 tablespoon portion testing, while quantitative outdoor
        hardwood/pine log yield and crate cold-chain shelf-life studies remain
        sparse.
      evidence:
        - source_id: field_forest_pholiota
          relation: supports
          locator: Geographic edibility differences & 2-tablespoon cooked test
        - source_id: mushroom_mountain_pholiota
          relation: supports
          locator: Harvest age vs stem toughness
---

# Chestnut Mushroom (Cultivated *Pholiota adiposa*) Research Dossier

This source synthesis underpins [cultivated chestnut mushroom (*Pholiota adiposa*)](../crops/chestnut-mushroom-cultivated-pholiota.md), [establish-chestnut-mushroom-cultivated-pholiota](../procedures/establish-chestnut-mushroom-cultivated-pholiota.md), and [harvest-chestnut-mushroom-cultivated-pholiota](../procedures/harvest-chestnut-mushroom-cultivated-pholiota.md).

## Four-way disambiguation: *Pholiota* vs *Agaricus* cremini vs *Castanea* vs Nameko

<a id="research-pholiota-nomenclature"></a>Commercial and culinary writing frequently conflates unrelated taxa under "chestnut":

1. **Cultivated wood-decay chestnut mushroom (*Pholiota adiposa* / *P. aurivella* complex):** Clustered golden-amber fruiting bodies with erect dry scales over a slightly moist/glossy cuticle, cultivated on sterilized hardwood sawdust or inoculated logs [^field_forest_pholiota] [^field_forest_orange_lookalikes].
2. **British/Commonwealth "chestnut mushroom" (*Agaricus bisporus* cremini):** Dark-brown button strains grown on composted manure/straw beds, biologically unrelated to *Pholiota* [^north_spore_chestnut] [^field_forest_pholiota].
3. **Nameko (*Pholiota microspora*):** Sister wood decomposer bearing a conspicuously thick mucilaginous slime coating and minimal cap tufting [^field_forest_orange_lookalikes].
4. **Tree chestnuts (*Castanea* spp.):** Angiosperm nut crops documented separately in [chestnut](../crops/chestnut.md).

## Physiological envelope, cracking threshold, and temperature spread

<a id="research-pholiota-thermal-humidity"></a>Across Lou et al. (2025) and commercial manuals, colonization peaks at **23–25 °C** and **pH ~6**, suffers oxidative stress near **35 °C**, and pins dependably only after a cool shift or **0–5 °C (32–41 °F)** refrigeration shock for **2–5 days** [^lou_2025_pmc] [^hoplite_chestnut] [^spore_genetics_chestnut]. Active fruiting windows differ moderately by strain and setup: **55–65 °F @ 90–95% RH** (Hoplite tight cluster spec) [^hoplite_chestnut], **61–68 °F @ 85–90% RH** (Spore Genetics / Out-Grow) [^spore_genetics_chestnut] [^outgrow_chestnut], and **60–70 °F** ambient home kits [^north_spore_chestnut]. Below **80% RH** or under direct dry fans, caps crack radially [^sporebuddies_cracking].

## Tolerance caveats and open research gaps

<a id="research-pholiota-safety-gaps"></a>European vs American mycological sources disagree on *P. adiposa* / *P. aurivella* gastric tolerability, prompting Field & Forest's **~2 tablespoon cooked test portion** rule even for known commercial spawn [^field_forest_pholiota]. Open quantitative gaps include controlled outdoor bolt/trench yield comparisons (hardwood vs two-needle pine) and standardized refrigerated crate shelf-life trials at varying veil stages [^mushroom_mountain_pholiota].

## Sources

[^lou_2025_pmc]: Lou et al. (2025), *PMC12111476* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/)
[^field_forest_pholiota]: Field & Forest Products, *Edible Pholiota Mushrooms: Chestnut and Nameko* — [https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/](https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/)
[^field_forest_orange_lookalikes]: Field & Forest Products, *Orange-Capped Fall Fruiting Mushrooms* — [https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/](https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/)
[^north_spore_chestnut]: North Spore, *Species Spotlight: Chestnut Mushroom* — [https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut](https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut)
[^spore_genetics_chestnut]: Spore Genetics, *How to Cultivate Chestnut Mushrooms at Home* — [https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/](https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/)
[^outgrow_chestnut]: Out-Grow, *How to Grow Chestnut Mushrooms (Pholiota adiposa)* — [https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa](https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa)
[^hoplite_chestnut]: Hoplite Farm, *Chestnut Mushroom Notes* — [https://hoplitefarm.com/library/chestnut](https://hoplitefarm.com/library/chestnut)
[^sporebuddies_cracking]: SporeBuddies, *Why Mushrooms Crack Caps* — [https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/](https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/)
[^mushroom_mountain_pholiota]: Mushroom Mountain, *Chestnut Fungus (Pholiota adiposa)* — [http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/](http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/)
