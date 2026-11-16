---
type: Crop
title: Chestnut Mushroom — Cultivated Pholiota (Pholiota adiposa)
status: draft
sources:
  - id: lou_2025_pmc
    title: 'Lou et al. (2025) — Pholiota adiposa physiology, substrate pH, and heat stress inhibition'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/
  - id: field_forest_pholiota
    title: 'Field & Forest Products — Edible Pholiota Mushrooms: Chestnut and Nameko'
    resource: https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/
  - id: field_forest_orange_lookalikes
    title: 'Field & Forest Products — Orange-Capped Fall Fruiting Mushrooms & Lookalikes'
    resource: https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/
  - id: north_spore_chestnut
    title: 'North Spore — Species Spotlight: Chestnut Mushroom (Pholiota adiposa)'
    resource: https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut
  - id: spore_genetics_chestnut
    title: 'Spore Genetics — How to Cultivate Chestnut Mushrooms (Pholiota adiposa) at Home'
    resource: https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/
  - id: outgrow_chestnut
    title: 'Out-Grow — How to Grow Chestnut Mushrooms (Pholiota adiposa)'
    resource: https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa
  - id: hoplite_chestnut
    title: 'Hoplite Farm — Chestnut Mushroom Fruiting & Cold Shock Notes'
    resource: https://hoplitefarm.com/library/chestnut
  - id: sporebuddies_cracking
    title: 'SporeBuddies — Why Mushrooms Crack Caps: Humidity & FAE Balance'
    resource: https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/
  - id: mushroom_mountain_pholiota
    title: 'Mushroom Mountain — Chestnut Fungus (Pholiota adiposa) Cultivation'
    resource: http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pholiota-disambiguation-identity
      kind: descriptive
      statement: >-
        Cultivated chestnut mushroom (Pholiota adiposa / closely allied P.
        aurivella complex) produces wood-decaying fungi fruiting bodies rather
        than true plants, featuring amber-to-golden-brown scaly, naturally
        slightly viscid clustered caps; it must not be confused with British
        culinary "chestnut mushrooms" (brown Agaricus bisporus cremini), Nameko
        (Pholiota microspora), or tree chestnuts (Castanea spp.).
      evidence:
        - source_id: field_forest_pholiota
          relation: supports
          locator: P. adiposa vs P. aurivella vs cremini vs Nameko disambiguation
        - source_id: north_spore_chestnut
          relation: supports
          locator: Pholiota adiposa vs UK Agaricus cremini comparison
        - source_id: field_forest_orange_lookalikes
          relation: supports
          locator: Morphological contrast with Nameko, Hypholoma, and Galerina
    - id: pholiota-substrate-colonization
      kind: recommendation
      statement: >-
        Grow spawn on sterile supplemented hardwood sawdust bags (e.g., 70%
        hardwood sawdust, 20% wheat bran, 10% soy/cottonseed hulls + gypsum at
        60-65% moisture and pH ~6.0, sterilized at 121 C / 15 PSI for 120-150
        min), incubate sealed at 23-25 C (73-77 F) for 4-6 weeks, avoid breaking
        and shaking fruiting blocks, and hold an extra 7-14 day maturation
        period before cold induction; avoid mycelial exposure near 35 C heat
        stress.
      quantity:
        property: mycelial_optimum_temperature
        min: 23
        max: 25
        unit: degC
      evidence:
        - source_id: lou_2025_pmc
          relation: supports
          locator: '25 C optimum, pH 6, 35 C heat stress cellular injury'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: '70/20/10 mix, 73-77 F for 4-6 wk + 7-14 d maturation'
        - source_id: outgrow_chestnut
          relation: supports
          locator: '60-65% moisture, 15 PSI 90-120 min sterilization'
    - id: pholiota-cold-shock-and-fruiting
      kind: recommendation
      statement: >-
        Trigger fruiting with a cool drop or 2-5 day 0-5 C (32-41 F)
        refrigeration shock, then fruit top-cut blocks at 13-20 C (55-68 F,
        commonly targeting 55-65 F or ~64-65 F for tight clusters), 85-95% RH,
        500-1,500 ppm CO2 (4-8 FAE/h), and 12 h/day indirect light (300-600
        lux).
      quantity:
        property: fruiting_humidity
        min: 85
        max: 95
        unit: '%'
      evidence:
        - source_id: hoplite_chestnut
          relation: supports
          locator: '55-65 F fruiting, 90-95% RH, 48 h @ 40 F cold shock'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: '32-41 F for 3-5 d cold shock; 61-68 F (best 64-65 F), 85-90% RH, 300-600 lux'
        - source_id: outgrow_chestnut
          relation: supports
          locator: '59-64 F @ 95% pinning, 63-70 F @ 85-90% fruiting, CO2 < 1,500 ppm'
        - source_id: north_spore_chestnut
          relation: qualifies
          locator: '60-70 F indoor ambient fruiting range'
    - id: pholiota-cracking-blotch-diagnostics
      kind: descriptive
      statement: >-
        Dropping chamber humidity below 80% RH or aiming dry fans at young
        clusters desiccates cap surfaces and causes radial cap cracking, whereas
        direct misting or pooled water causes bacterial blotch and soft lesions;
        conversely, elevated CO2 (>2,000 ppm) stretches spindly stems under
        underdeveloped caps.
      quantity:
        property: critical_cracking_rh_floor
        value: 80
        unit: '%'
      evidence:
        - source_id: sporebuddies_cracking
          relation: supports
          locator: '<80% RH & excessive airflow causing radial cap cracking'
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: Cap cracking, direct-mist blotch vs normal glossy sheen, high CO2
        - source_id: outgrow_chestnut
          relation: supports
          locator: 'CO2 > 2,000 ppm leggy stems & base bacterial blotch'
    - id: pholiota-harvest-crates
      kind: recommendation
      statement: >-
        Harvest whole young clusters cleanly at the block base while caps are
        still convex-to-cup-shaped with inrolled margins and partial veils
        intact or just pulling away—before caps flatten and shed rust-brown
        spores or stems turn woody—and pack clusters loosely in shallow ventilated
        mushroom crates or trays to protect natural cap gloss without bruising.
      evidence:
        - source_id: north_spore_chestnut
          relation: supports
          locator: Harvest before veil breaks and caps flatten
        - source_id: outgrow_chestnut
          relation: supports
          locator: Inrolled margins, retreating veil, knife-cut cluster base
        - source_id: spore_genetics_chestnut
          relation: supports
          locator: Convex caps before heavy rust-brown spore release
        - source_id: mushroom_mountain_pholiota
          relation: supports
          locator: Stem toughening in over-mature fruit bodies
    - id: pholiota-cooking-tolerance-lookalikes
      kind: recommendation
      statement: >-
        Cook cultivated chestnut fruiting bodies thoroughly before eating and test
        digestive tolerance with a modest initial portion (~2 tablespoons cooked)
        due to mixed historical edibility notes across the Pholiota
        adiposa/aurivella group; never consume unverified outdoor orange-capped
        fungi without ruling out deadly Galerina marginata.
      evidence:
        - source_id: field_forest_pholiota
          relation: supports
          locator: '2-tablespoon cooked test recommendation & edibility variability'
        - source_id: north_spore_chestnut
          relation: supports
          locator: Thorough cooking, small test bite, orange pigment wash, Galerina warning
        - source_id: field_forest_orange_lookalikes
          relation: supports
          locator: Galerina marginata vs Hypholoma vs Pholiota differentiation
---

# Chestnut Mushroom — Cultivated Pholiota (*Pholiota adiposa*)

Cultivated chestnut mushroom (*Pholiota adiposa*, closely intertwined in commercial US cultures with *Pholiota aurivella*) produces wood-decomposing **fungi fruiting bodies rather than true plants** [^field_forest_pholiota]. <a id="pholiota-disambiguation-identity"></a>Despite the shared common name, it has no botanical or culinary equivalence to tree nuts in [chestnut](../crops/chestnut.md) (*Castanea* spp.) or to the brown *Agaricus bisporus* compost-bed mushroom sold in Britain as "chestnut" (cremini) [^field_forest_pholiota] [^north_spore_chestnut]. Instead, cultivated *Pholiota adiposa* forms dense, crisp-stemmed clusters of amber-to-golden-brown caps covered in raised fibrous scales and a thin, lightly viscid sheen when fresh [^spore_genetics_chestnut] [^field_forest_orange_lookalikes].

## Quick reference

| Dimension | Practical baseline & condition-dependent notes |
| --- | --- |
| **Material & Taxonomy** | *Pholiota adiposa* / *P. aurivella* complex **fungi fruiting bodies** [^field_forest_pholiota]; distinct from brown *Agaricus bisporus* cremini and *P. microspora* (Nameko, far heavier slime coat without prominent dry tufts) [^field_forest_orange_lookalikes]. Retain strain identity; never label spawn strains as plant cultivars. |
| **Substrate / Logs** | **Indoor blocks:** Supplemented hardwood sawdust (e.g., 70% hardwood sawdust/pellets, 20% wheat bran, 10% soy/cottonseed hulls + gypsum at 60–65% moisture, ~pH 6.0) pressure-sterilized at 121 °C / 15 PSI for 2–2.5 hours [^lou_2025_pmc] [^spore_genetics_chestnut] [^outgrow_chestnut]. **Logs:** Wide wood range (hardwoods + 2-needled pines) inoculated by drill/totem and incubated outdoors 6–12 months before partial burying/trenching half-diameter deep [^north_spore_chestnut] [^field_forest_pholiota]. |
| **Spawn & Colonization** | Use 10–15% grain spawn outdoors/home (2% in ultra-clean labs), incubate sealed bags at **23–25 °C (73–77 °F)** for **4–6 weeks**, skip post-mix break-and-shake, then hold **7–14 days extra maturation** after full coverage [^spore_genetics_chestnut]. Never expose blocks to ~35 °C heat stress [^lou_2025_pmc]. |
| **Cold Induction & Fruiting Climate** | Induce pinning with a cool drop or 2–5 day refrigeration at **0–5 °C (32–41 °F)** without freezing [^hoplite_chestnut] [^spore_genetics_chestnut], then top-fruit at **13–20 °C (55–68 °F; best 55–65 °F or 64–65 °F)**, **85–95% RH**, CO2 < 1,500 ppm (4–8 FAE/h), and 12 h/day indirect light (300–600 lux) [^hoplite_chestnut] [^spore_genetics_chestnut] [^outgrow_chestnut]. |
| **Diagnostics / Investigate** | **Radial cracked/fissured dry caps** -> RH dropped below **80%** or fan blowing straight onto clusters: raise RH to 85–95% and baffle airflow [^sporebuddies_cracking] [^spore_genetics_chestnut]. **Dark slimy blotches or fouled young pins** -> direct spraying/water pooling on caps (bacterial blotch—distinguish from normal dry/clean glossy *Pholiota* sheen) [^spore_genetics_chestnut] [^outgrow_chestnut]. **Spindly elongated stems + tiny caps** -> CO2 > 2,000 ppm: boost FAE [^outgrow_chestnut]. |
| **Harvest & Crates** | Cut whole clusters flush at block base while caps stay convex with slightly inrolled rims and lacy partial veils intact or only beginning to pull away—before flat caps shed rust-brown spore dust and stems turn fibrous [^north_spore_chestnut] [^outgrow_chestnut] [^mushroom_mountain_pholiota]. Pack loosely in shallow ventilated **mushroom crates** or lined trays rather than deep piled bags. |
| **Safety & Lookalikes** | Cook thoroughly and try **~2 tablespoons cooked first** to verify digestive tolerance [^field_forest_pholiota] [^north_spore_chestnut]; wash bright orange cap pigment/slime off hands after prep [^north_spore_chestnut]. Never consume wild orange wood-decomposers without eliminating deadly *Galerina marginata* (smooth margin-striate brown cap, ring zone, rusty spores, lacks erect tufted scales) and *Hypholoma* [^field_forest_orange_lookalikes]. |
| **Sources / Gaps** | Well-evidenced for indoor bag pH/temperature physiology, cold induction, cracking vs blotch diagnostics, and veil harvest windows [^lou_2025_pmc] [^spore_genetics_chestnut] [^sporebuddies_cracking]. Quantified outdoor log-trench yields across US climate zones remain under-documented. |

## Biology, substrate colonization, and cold-to-cool pinning

<a id="pholiota-substrate-colonization"></a>In mycelial physiology trials on *P. adiposa*, vegetative growth peaks near **25 °C (77 °F)** at **pH ~6.0** on supplemented sawdust mixtures (for instance hardwood sawdust + bran/cottonseed hulls or corn straw hydrated to 60–65% moisture and pressure-sterilized at 121 °C / 15 PSI for 120–150 minutes) [^lou_2025_pmc] [^spore_genetics_chestnut] [^outgrow_chestnut]. Warmer incubation temperatures around 35 °C inflict oxidative cellular damage and suppress later fruiting [^lou_2025_pmc]. Unlike oysters, *P. adiposa* colonies often look pale cream to faintly golden as they mature and need an unbroken 4–6 week run plus 7–14 days of consolidated maturation before opening [^spore_genetics_chestnut].

<a id="pholiota-cold-shock-and-fruiting"></a>To switch from vegetative mycelium into dense orange pin cushions (which often take 2–3 weeks to color and expand), apply a cool temperature drop or 2–5 day cold treatment at **0–5 °C (32–41 °F)** [^hoplite_chestnut] [^spore_genetics_chestnut], then transfer top-opened blocks into cool fruiting air: **13–18 °C (55–65 °F)** and **90–95% RH** for tight high-grade clusters [^hoplite_chestnut] [^spore_genetics_chestnut], or up to 16–21 °C (60–70 °F) on ambient craft setups [^north_spore_chestnut] [^outgrow_chestnut]. Keep 12 hours/day indirect white LED light (300–600 lux) and 4–8 FAE/h (CO2 < 1,500 ppm) [^spore_genetics_chestnut] [^outgrow_chestnut].

## Cracking vs blotch, cluster harvest, and food safety

<a id="pholiota-cracking-blotch-diagnostics"></a>Balancing humidity and gentle air exchange is the central fruiting challenge: if ambient humidity drops below **80% RH** or unbaffled fans sweep over developing caps, outer cap cuticle dries and shrinks faster than hyphae can hydrate it, leaving radial fissures across caps [^sporebuddies_cracking]. Conversely, misting developing clusters directly pools water around scale tufts and encourages bacterial blotch and soft lesions—always mist chamber walls/air instead and learn to tell clean, naturally slightly glossy *Pholiota* cuticle from foul-smelling bacterial slime [^spore_genetics_chestnut] [^outgrow_chestnut].

<a id="pholiota-harvest-crates"></a>Cut the entire cluster in one piece at the substrate base while caps remain rounded-convex with inrolled edges and partial veils just thinning or barely parted, before caps flatten and release heavy rust-brown spore powder or stems toughen [^north_spore_chestnut] [^outgrow_chestnut] [^mushroom_mountain_pholiota]. Pack freshly cut clusters upright in shallow, ventilated mushroom crates rather than stacking deep piles that bruise scaly caps.

<a id="pholiota-cooking-tolerance-lookalikes"></a>Because published *Pholiota adiposa* / *aurivella* edibility guides vary, cook all harvested mushrooms thoroughly, begin with ~2 tablespoons cooked on first tasting, wash orange pigment/viscid residue from hands, and never eat wild fall wood-decay lookalikes unless *Galerina marginata* has been strictly ruled out [^field_forest_pholiota] [^north_spore_chestnut] [^field_forest_orange_lookalikes].

## Related procedures & dossiers

- [Establish and colonize chestnut mushroom (Pholiota adiposa) blocks & logs](../procedures/establish-chestnut-mushroom-cultivated-pholiota.md)
- [Fruit, harvest, and pack chestnut mushroom (Pholiota adiposa)](../procedures/harvest-chestnut-mushroom-cultivated-pholiota.md)
- [Cultivated chestnut mushroom (Pholiota) research dossier](../sources/chestnut-mushroom-cultivated-pholiota-research.md)
- Disambiguation reference: [Chestnut tree nuts (*Castanea* spp.)](../crops/chestnut.md)

## Sources

[^lou_2025_pmc]: Lou et al. (2025), *Frontiers / PMC12111476* — [https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12111476/)
[^field_forest_pholiota]: Field & Forest Products, *Edible Pholiota Mushrooms: Chestnut and Nameko* — [https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/](https://fieldforest.net/blog/edible-pholiota-mushrooms-chestnut-and-nameko/)
[^field_forest_orange_lookalikes]: Field & Forest Products, *Orange-Capped Fall Fruiting Mushrooms* — [https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/](https://fieldforest.net/blog/orangecapped-fall-fruiting-mushrooms/)
[^north_spore_chestnut]: North Spore, *Species Spotlight: Chestnut Mushroom* — [https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut](https://northspore.com/blogs/the-black-trumpet/species-spotlight-chestnut)
[^spore_genetics_chestnut]: Spore Genetics, *How to Cultivate Chestnut Mushrooms (Pholiota adiposa) at Home* — [https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/](https://sporegenetics.com/how-to-cultivate-chestnut-mushrooms-at-home/)
[^outgrow_chestnut]: Out-Grow, *How to Grow Chestnut Mushrooms (Pholiota adiposa)* — [https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa](https://www.out-grow.com/pages/how-to-grow-chestnut-mushrooms-pholiota-adiposa)
[^hoplite_chestnut]: Hoplite Farm, *Chestnut Mushroom Cultivation Notes* — [https://hoplitefarm.com/library/chestnut](https://hoplitefarm.com/library/chestnut)
[^sporebuddies_cracking]: SporeBuddies, *Why Mushrooms Crack Caps: Causes and How to Fix It* — [https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/](https://sporebuddies.com/why-mushrooms-crack-caps-causes-and-how-to-fix-it/)
[^mushroom_mountain_pholiota]: Mushroom Mountain, *Chestnut Fungus (Pholiota adiposa)* — [http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/](http://mushroommountain.com/chestnut-fungus-pholiota-adiposa/)
