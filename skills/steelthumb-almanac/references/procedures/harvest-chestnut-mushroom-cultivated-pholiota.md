---
type: Procedure
title: Fruit, Harvest, and Pack Chestnut Mushroom (Pholiota adiposa)
status: draft
sources:
  - id: hoplite_chestnut
    title: 'Hoplite Farm — Chestnut Cold Shock & Cool Fruiting Specs'
    resource: https://hoplitefarm.com/library/chestnut
  - id: spore_genetics_chestnut
    title: 'Spore Genetics — Pholiota adiposa Cold Induction, Fruiting, Harvest & Flush Management'
    resource: https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/
  - id: outgrow_chestnut
    title: 'Out-Grow — Pholiota adiposa Fruiting, Diagnostics & Cluster Harvest'
    resource: https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa
  - id: north_spore_chestnut
    title: 'North Spore — Chestnut Harvest Stage, Safety & Prep'
    resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut
  - id: sporebuddies_cracking
    title: 'SporeBuddies — Cap Cracking & Humidity-FAE Balance'
    resource: https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/
  - id: mushroom_mountain_pholiota
    title: 'Mushroom Mountain — Chestnut Fungus Harvest & Texture'
    resource: http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/
  - id: field_forest_pholiota
    title: 'Field & Forest Products — Chestnut Mushroom Edibility Caution'
    resource: https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/chestnut-mushroom-cultivated-pholiota.md
  claims:
    - id: harvest-pholiota-cold-pinning
      kind: recommendation
      statement: >-
        Cold-shock sealed mature blocks at 0-5 C (32-41 F) for 2-5 days
        without freezing, open the top (~1-2 in above substrate) or cut a broad
        2-3 in X on one side, and fruit at 13-18 C (55-65 F, up to 68-70 F in
        ambient setups), 85-95% RH, 300-600 lux for 12 h/day, and CO2 < 1,500
        ppm.
      quantity:
        property: cold_shock_days
        min: 2
        max: 5
        unit: d
      evidence:
        - source_id: hoplite_chestnut
          relation: supports
          locator: '48 h @ 40 F cold shock; 55-65 F & 90-95% RH fruiting'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: '32-41 F 3-5 d cold shock; 61-68 F (best 64-65 F), 85-90% RH, top vs broad X cut'
        - source_id: outgrow_chestnut
          relation: supports
          locator: '10-15 F drop, CO2 500-1,500 ppm, 4-8 FAE/h'
    - id: harvest-pholiota-rh-vs-cracking
      kind: recommendation
      statement: >-
        Hold ambient fruiting humidity between 85-95% RH without misting pins or
        caps directly and baffle circulation fans so RH does not dip below 80%
        (which cracks young caps) while pooled surface water does not provoke
        bacterial blotch.
      quantity:
        property: safe_fruiting_rh
        min: 85
        max: 95
        unit: '%'
      evidence:
        - source_id: sporebuddies_cracking
          relation: supports
          locator: '<80% RH dry cracking vs 85-95% RH balanced FAE'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: Mist walls/air only; distinguish clean glossy cuticle from bacterial slime
        - source_id: outgrow_chestnut
          relation: supports
          locator: Base blotch & direct airflow pin abortion
    - id: harvest-pholiota-cluster-cut
      kind: recommendation
      statement: >-
        Cut whole young clusters cleanly at the block surface with a sharp
        sanitized knife before caps flatten and release dark rust-brown spores—when
        margins stay slightly inrolled and lacy partial veils remain intact or
        have only begun pulling away from young gills—and arrange clusters in
        shallow ventilated mushroom crates before thorough cooking.
      evidence:
        - source_id: north_spore_chestnut
          relation: supports
          locator: Harvest cup-shaped caps before veil break; thorough cooking
        - source_id: outgrow_chestnut
          relation: supports
          locator: Inrolled cap edges, veil retreat, clean knife cut, 2-4 h second-flush soak
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: Harvest young cluster together; rest 3-5 d & conditional 4-8 h soak
        - source_id: mushroom_mountain_pholiota
          relation: supports
          locator: Older stems turn tough
        - source_id: field_forest_pholiota
          relation: supports
          locator: '2-tablespoon cooked initial tolerance sample'
---

# Fruit, Harvest, and Pack Chestnut Mushroom (*Pholiota adiposa*)

This procedure guides pinning induction, humidity-vs-airflow troubleshooting, cluster harvesting, crate packing, and food-safety preparation for [cultivated chestnut mushroom (*Pholiota adiposa*)](../crops/chestnut-mushroom-cultivated-pholiota.md) (fungi fruiting bodies rather than true plants).

## 1. Cold-induce and open the matured block

<a id="harvest-pholiota-cold-pinning"></a>Once a block has completed its 7–14 day post-colonization rest, trigger synchronous pinning:

1. Place the still-sealed bag in a clean refrigerator at **0–5 °C (32–41 °F)** for **2–5 days** (for instance 48 hours at 4 °C or 3–5 days at 2–5 °C)—never allow the block to freeze [^hoplite_chestnut] [^spore_genetics_chestnut].
2. Move to the fruiting space and either cut horizontally 2.5–5 cm (1–2 in) above the top substrate surface for an upright rosette cluster (preferred) or make one broad 5–7.5 cm (2–3 in) X-slit on the side [^spore_genetics_chestnut]. Leave dense healthy mycelium undisturbed; lightly scratch overlay only if thick crust blocks pins after 10+ days [^spore_genetics_chestnut].
3. Set room climate to **13–18 °C (55–65 °F)** (acceptable up to 18–20 °C / 64–68 °F depending on strain) [^hoplite_chestnut] [^spore_genetics_chestnut] [^outgrow_chestnut], **90–95% RH** at pinning easing to **85–90% RH** during expansion, **4–8 FAE/h** keeping CO2 < 1,500 ppm, and **12 h/day indirect LED light (300–600 lux)** [^spore_genetics_chestnut] [^outgrow_chestnut].

## 2. Prevent cap cracking and bacterial blotch

<a id="harvest-pholiota-rh-vs-cracking"></a>Two opposing environmental errors ruin marketable caps during the 7–14 days from pinning to harvest [^spore_genetics_chestnut]:

- **Too dry (<80% RH or direct fan blast):** The golden cap cuticle shrinks faster than mycelium supplies water, causing dry, scaly **cap cracking** [^sporebuddies_cracking] [^spore_genetics_chestnut]. Raise chamber RH immediately back toward 85–95% and baffle fans away from blocks [^sporebuddies_cracking].
- **Direct spraying or stagnant wetness:** Pooling droplets around the cap scales trigger bacterial blotch and rot; humidify surrounding chamber air/walls instead [^spore_genetics_chestnut] [^outgrow_chestnut]. (A thin, clean, slightly glossy sheen on firm bright caps is normal in *P. adiposa*—reject mushrooms only when soft, foul-smelling, or spotted with spreading dark lesions [^spore_genetics_chestnut].)
- **Spindly elongated stems + small caps:** Check ventilation immediately—CO2 > 2,000 ppm starves cap expansion [^outgrow_chestnut].

## 3. Harvest young clusters, reset flushes, and handle safely

<a id="harvest-pholiota-cluster-cut"></a>Do not cherry-pick single caps or wait for flat discs:

1. **Harvest young:** Slice the entire cluster cleanly at the block base with an alcohol-wiped knife while caps stay rounded/convex with edges slightly inrolled and lacy partial veils intact or only beginning to pull down (~2–3 cm below big caps), before caps flatten/cup upward, dump heavy rust-brown spores, and grow tough stems [^north_spore_chestnut] [^outgrow_chestnut] [^spore_genetics_chestnut] [^mushroom_mountain_pholiota].
2. **Pack in shallow mushroom crates:** Brush substrate crumbs away dry and lay whole clusters stem-down or in single layers inside shallow, ventilated mushroom crates rather than deep piled sacks to avoid bruising slightly glossy caps.
3. **Flush reset:** Clear residual stems, rest blocks 3–5 days at fruiting temperatures, and soak 2–8 hours (<=12 hours max) only if the block feels noticeably lighter (skip soaking already-heavy blocks to avoid bacteria) [^spore_genetics_chestnut] [^outgrow_chestnut]. Plan reliably for 2 flushes (occasionally a modest third) [^spore_genetics_chestnut].
4. **Cook & test:** Always cook thoroughly (sauté, roast, grill, or simmer) before consumption, wash orange surface pigment off hands, and eat ~2 tablespoons cooked first to confirm individual digestive comfort [^field_forest_pholiota] [^north_spore_chestnut].

## Sources

[^hoplite_chestnut]: Hoplite Farm, *Chestnut Mushroom Notes* — [https://hoplitefarm.com/library/chestnut](https://hoplitefarm.com/library/chestnut)
[^spore_genetics_chestnut]: Spore Genetics, *How to Cultivate Chestnut Mushrooms at Home* — [https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/](https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/)
[^outgrow_chestnut]: Out-Grow, *How to Grow Chestnut Mushrooms (Pholiota adiposa)* — [https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa](https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa)
[^north_spore_chestnut]: North Spore, *Species Spotlight: Chestnut Mushroom* — [https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut](https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut)
[^sporebuddies_cracking]: SporeBuddies, *Why Mushrooms Crack Caps* — [https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/](https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/)
[^mushroom_mountain_pholiota]: Mushroom Mountain, *Chestnut Fungus (Pholiota adiposa)* — [http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/](http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/)
[^field_forest_pholiota]: Field & Forest Products, *Edible Pholiota Mushrooms: Chestnut and Nameko* — [https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/](https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/)
