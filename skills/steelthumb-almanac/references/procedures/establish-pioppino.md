---
type: Procedure
title: Establish and Colonize Pioppino (Cyclocybe aegerita)
status: draft
sources:
  - id: icar_dmr_black_poplar
    title: 'ICAR-DMR Solan — Black Poplar Mushroom Cultivation Folder'
    resource: https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf
  - id: rezaeian_2022_ajom
    title: 'Rezaeian et al. (2022) — Substrate C:N ratio and cultivation performance of Cyclocybe aegerita'
    resource: https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf
  - id: outgrow_pioppino
    title: 'Out-Grow — How to Grow Pioppino Mushrooms (Agrocybe aegerita)'
    resource: https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita
  - id: north_spore_pioppino
    title: 'North Spore — Pioppino Grain Spawn & Cultivation Guide'
    resource: https://northspore.com/products/pioppino-grain-spawn
  - id: field_forest_pioppino
    title: 'Field & Forest Products — Pioppini Block Production Strain'
    resource: https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/
  - id: mycelia_m4101
    title: 'Mycelia — M4101 Cyclocybe aegerita Strain & Plug Option'
    resource: https://mycelia.be/m4101-cyclocybe-aegerita/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pioppino.md
  claims:
    - id: establish-pioppino-sterile-prep
      kind: recommendation
      statement: >-
        Because supplemented pioppino substrates (5-20% bran or soy hulls in
        broadleaf hardwood sawdust or chopped wheat straw at ~60-65% moisture)
        readily support competitor molds, pressure-sterilize sealed 0.2-micron
        filter-patch bags at 15-22 PSI for 90-120 minutes and cool completely
        for at least 8 hours before aseptic inoculation.
      quantity:
        property: autoclave_duration
        min: 90
        max: 120
        unit: min
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: '22 psi for 1.5-2 h sterilization'
        - source_id: outgrow_pioppino
          relation: supports
          locator: '15 PSI for 90-120 min, <=20% supplement cap, full cool down'
        - source_id: rezaeian_2022_ajom
          relation: supports
          locator: '78% straw + 20% bran + 1% gypsum + 1% lime mixture'
    - id: establish-pioppino-spawn-and-logs
      kind: recommendation
      statement: >-
        Mix fully colonized cereal grain spawn at 2-10% by wet substrate weight
        inside a still-air box or flow hood for indoor blocks, and never apply
        grain spawn directly to outdoor poplar or willow logs (which require
        wood-plug or sawdust spawn due to rodent and mold pressure on exposed
        kernels).
      quantity:
        property: indoor_spawn_rate
        min: 2
        max: 10
        unit: '%'
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: '2-4% commercial spawning rate'
        - source_id: outgrow_pioppino
          relation: supports
          locator: '10% wet weight home spawning & SAB/laminar flow'
        - source_id: north_spore_pioppino
          relation: supports
          locator: Grain spawn cannot be used for outdoor logs
        - source_id: mycelia_m4101
          relation: supports
          locator: Wood plugs and spawn formats
    - id: establish-pioppino-incubation
      kind: recommendation
      statement: >-
        Incubate sealed grain and bulk fruiting bags in dim or dark air at
        23-26 C (73-79 F) for 20-30 days until finely woven white-to-cream
        mycelium uniformly binds the substrate; do not mistake naturally finer
        pioppino hyphae for failed growth unless sour odors or green Trichoderma
        appear.
      quantity:
        property: spawn_run_days
        min: 20
        max: 30
        unit: d
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: '23-26 C for 25-30 days'
        - source_id: outgrow_pioppino
          relation: supports
          locator: '75-79 F optimal, slows below 68 F, 20-28 days'
        - source_id: field_forest_pioppino
          relation: supports
          locator: Finer mycelium on pioppino spawn
---

# Establish and Colonize Pioppino (*Cyclocybe aegerita*)

This workflow prepares sterilized indoor fruiting blocks and separates outdoor log spawn from indoor grain expansion for [pioppino](../crops/pioppino.md) (*Cyclocybe aegerita*, fungi fruiting bodies rather than true plants).

## 1. Choose substrate and propagule format

- **Hardwood sawdust block (home & craft scale):** Hydrate non-resinous broadleaf hardwood pellets or sawdust (oak, alder, maple, poplar; zero pine, spruce, or cedar) with ~15–18% wheat bran or soybean hulls plus 1–2% gypsum to ~60–65% moisture—when squeezed firmly, a clump holds shape and yields only 1–2 drops of water [^outgrow_pioppino].
- **Supplemented straw block (maximum biological efficiency):** Soak clean wheat straw 16–18 hours, drain well, and blend at roughly 78% straw, 20% wheat bran, 1% gypsum, and 1% hydrated lime (or ICAR's 5–10% bran protocol) [^icar_dmr_black_poplar] [^rezaeian_2022_ajom] [^outgrow_pioppino].
- <a id="establish-pioppino-spawn-and-logs"></a>**Propagule rule:** Use cereal grain spawn for indoor sterilized blocks (expanding at 2–4% in high-cleanliness labs or ~10% by wet weight in home setups to shorten exposure windows) [^icar_dmr_black_poplar] [^outgrow_pioppino]. Never pound grain spawn into outdoor poplar or willow logs—exposed grain attracts rodents and mold outdoors; use wood plug or sawdust spawn for fresh broadleaf logs [^north_spore_pioppino] [^mycelia_m4101].

## 2. Pack, sterilize, and cool

<a id="establish-pioppino-sterile-prep"></a>Because cereal bran and soybean hulls make pioppino blocks far richer than plain oyster straw, skip open-steam pasteurization and sterilize in 0.2-micron filter-patch polypropylene bags:

1. Pack 2–2.3 kg (~5 lb) wet mix per bag and fold or impulse-seal above the headspace [^icar_dmr_black_poplar] [^outgrow_pioppino].
2. Autoclave or pressure-cook at 15–22 PSI for 90–120 minutes [^icar_dmr_black_poplar] [^outgrow_pioppino].
3. Cool bags in a clean room for at least 8–10 hours until the block core drops to room temperature before opening [^outgrow_pioppino].

## 3. Inoculate cleanly and verify liquid culture

1. Check liquid culture syringes first: reject jars or syringes showing murky, yellowed supernatant with clumped sediment or only wispy unorganized growth after 7–10 days at 20–22 °C [^outgrow_pioppino]. For sterilized grain, inject 3–5 cc per 1 lb bag or 5–10 cc per 3 lb bag through an alcohol-wiped port [^outgrow_pioppino].
2. Inside a still-air box or laminar flow hood, crumble colonized grain spawn, distribute evenly through cooled bulk bags at 2–10% wet weight, mix thoroughly, re-seal cleanly, and label strain/date [^icar_dmr_black_poplar] [^outgrow_pioppino].

## 4. Colonize under dark warmth

<a id="establish-pioppino-incubation"></a>Hold sealed bags in darkness or very low ambient light at **23–26 °C (73–79 °F)** for **20–30 days**; colonization slows sharply below 20 °C (68 °F) [^icar_dmr_black_poplar] [^outgrow_pioppino]. Expect finer, somewhat wispier white hyphae than with *Pleurotus* ostreatus [^field_forest_pioppino] and occasional light amber metabolite edges near maturity [^outgrow_pioppino]. Isolate and discard any bag showing sour liquid rot or green *Trichoderma* powder without opening it in the clean area [^outgrow_pioppino].

## Sources

[^icar_dmr_black_poplar]: ICAR-DMR Solan, *Black Poplar Mushroom Cultivation Folder* — [https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf](https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf)
[^rezaeian_2022_ajom]: Rezaeian et al. (2022), *Asian J. Mycology* — [https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf](https://asianjournalofmycology.org/pdf/AJOM_5_1_3.pdf)
[^outgrow_pioppino]: Out-Grow, *How to Grow Pioppino Mushrooms* — [https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita](https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita)
[^north_spore_pioppino]: North Spore, *Pioppino Grain Spawn & Guide* — [https://northspore.com/products/pioppino-grain-spawn](https://northspore.com/products/pioppino-grain-spawn)
[^field_forest_pioppino]: Field & Forest Products, *Pioppini Grain Spawn* — [https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/](https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/)
[^mycelia_m4101]: Mycelia, *M4101 Cyclocybe aegerita* — [https://mycelia.be/m4101-cyclocybe-aegerita/](https://mycelia.be/m4101-cyclocybe-aegerita/)
