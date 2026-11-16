---
type: Procedure
title: 'Establish, Propagate, and Pollinate Amla'
status: draft
sources:
  - id: morton_1987_emblic
    title: 'Morton, J. 1987. Emblic (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/emblic.html
  - id: tnau_amla
    title: 'TNAU Agritech Portal: Horticulture - Fruits - Amla'
    resource: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
  - id: eagri_lec31
    title: 'eAgri HORT 282 Lecture 31: Aonla (Emblica officinalis)'
    resource: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
  - id: priyanka_2025_si
    title: 'Priyanka, Anjinayya & Anikethan. 2025. Self-Incompatibility in Fruit Crops (Agri Magazine 2(7):450-456, reviewing Singh et al. 2001 Aonla pollination)'
    resource: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/amla.md
  claims:
    - id: amla-budding-take-rate
      kind: recommendation
      statement: 'Propagate elite amla cultivars onto 1-year seedling rootstocks by Forkert or patch budding (85 to 100% take), shield budding, or chip budding (60 to 80% take) during June-September or February-March rather than inarching (25 to 30% take) or stem cuttings.'
      quantity:
        property: budding_take_rate
        min: 85
        max: 100
        unit: percent
        basis: Forkert and patch budding success reported by Morton
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Propagation'
        - source_id: eagri_lec31
          relation: supports
          locator: 'Propagation'
    - id: amla-pollinizer-block-pairing
      kind: recommendation
      statement: 'Always plant at least two cross-compatible budded cultivars together—for example NA-7 paired with NA-6, Krishna (NA-4), or Chakaiya, or Banarasi paired with NA-6 or Chakaiya—to overcome sporophytic self-incompatibility.'
      evidence:
        - source_id: priyanka_2025_si
          relation: supports
          locator: 'Sporophytic self-incompatibility - Aonla'
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Pollination'
    - id: amla-spacing-tnau-6m
      kind: recommendation
      statement: 'TNAU commercial practice spaces budded or grafted amla orchards at 6.0 x 6.0 m in 1.0 x 1.0 m (to 1.25 x 1.25 m) planting pits during July-August.'
      quantity:
        property: tree_spacing
        value: 6.0
        unit: m
        basis: TNAU Tamil Nadu commercial spacing
      evidence:
        - source_id: tnau_amla
          relation: supports
          locator: 'Planting'
    - id: amla-spacing-eagri-45m
      kind: recommendation
      statement: 'eAgri HORT282 orchard guidance places pits of 1 m2 exposed to sun for 15-20 days at a closer 4.5 m spacing.'
      quantity:
        property: tree_spacing
        value: 4.5
        unit: m
        basis: eAgri HORT282 lecture spacing recommendation
      evidence:
        - source_id: eagri_lec31
          relation: supports
          locator: 'Planting'
    - id: amla-spacing-morton-wide
      kind: recommendation
      statement: 'Historical subtropical orchard guidance for full-stature trees recommends 9.0 to 12.0 m (30 to 40 ft) spacing.'
      quantity:
        property: tree_spacing
        min: 9.0
        max: 12.0
        unit: m
        basis: Morton wide orchard spacing for mature 8-18 m trees
      evidence:
        - source_id: morton_1987_emblic
          relation: supports
          locator: 'Culture'
---

Procedure for [Amla](../crops/amla.md) (`Phyllanthus emblica`): raising sinker-tested rootstocks, clonal budding, top-working inferior seedlings, designing cross-pollinated blocks, and pit establishment.

## Rootstock Seed Extraction and Clonal Propagation

1. **Extract and float-test rootstock seed:** Gather overripe drupes, sun-dry to split the tough hexagonal stone (`6` seeds inside) or carefully cut open through the stone, then run a water float test—`100%` of seeds that sink normally germinate[^morton_1987_emblic].
2. **Bud or graft rather than rooting cuttings:** Air-layers and stem cuttings perform poorly in field trials (`University of Miami`), and inarching gives low post-separation survival (`25–30%`)[^morton_1987_emblic]. Instead:
   - <a id="amla-budding-take-rate"></a>Propagate named clones (`'NA-7'`, `'NA-6'`, `'Krishna'` (`NA-4`), `'Kanchan'` (`NA-5`), `'Chakaiya'`, `'Banarasi'`, `'BSR-1'`) by **Forkert or patch budding** (`85–100%` success), **shield budding** on `1`-year rootstocks, or **chip budding** (`60–80%` on `1.5`-year stock) during June–September or February–March (`~8 mm` rootstock stem diameter at `4+` months)[^morton_1987_emblic][^eagri_lec31][^tnau_amla].
3. **Top-working low-value seedling trees:** Cut back mature inferior trees to `1.2 m` (`4 ft`) in dormant March, seal cut stubs cleanly, and bud the vigorous summer shoots between June and September[^morton_1987_emblic].

## Cross-Pollination Orchard Layout

<a id="amla-pollinizer-block-pairing"></a>Because `'NA-7'` (`2.35%` selfed vs `61.43%` open-pollinated fruit set) and `'Banarasi'` suffer severe sporophytic self-incompatibility and flower drop (`up to 70%`) in single-clone blocks, never plant one cultivar alone[^priyanka_2025_si][^morton_1987_emblic]:

- Pair `'NA-7'` with **`'NA-6'`, `'Krishna'` (`NA-4`), or `'Chakaiya'`** in alternating rows or distributed pollinizer positions[^priyanka_2025_si].
- Pair `'Banarasi'` with **`'Chakaiya'` or `'NA-6'`** (or scatter compatible seedling pollinizers where permitted) and retain flowering habitat for morning/evening honeybees[^priyanka_2025_si][^morton_1987_emblic].
- Pair `'Kanchan'` (`NA-5`) with **`'NA-6'`** and `'Chakaiya'` with **`'Francis'`** (watching `'Francis'` closely for boron fruit necrosis)[^priyanka_2025_si][^morton_1987_emblic].

## Pit Preparation and Regional Spacing Choices

1. **Pit solarization and backfill:** Dig `1.0 × 1.0 × 1.0 m` pits (up to `1.25 × 1.25 m` per TNAU) in May–June, expose open pits to sun for `15–20 days`, then blend surface soil with `15 kg` farmyard manure and `0.5 kg` phosphorus (`eAgri`) or composted manure prior to July–August monsoon planting[^eagri_lec31][^tnau_amla][^morton_1987_emblic].
2. **Select spacing by pruning regime and site (do not average):**
   - <a id="amla-spacing-eagri-45m"></a>**Intensive hedged/pruned blocks (`4.5 m`):** eAgri recommends `4.5 m` spacing for compact managed trees[^eagri_lec31].
   - <a id="amla-spacing-tnau-6m"></a>**Standard Indian commercial spacing (`6.0 × 6.0 m`):** TNAU specifies `6.0 × 6.0 m` (`July–August` planting)[^tnau_amla].
   - <a id="amla-spacing-morton-wide"></a>**Unrestricted full-canopy trees (`9.0–12.0 m` / `30–40 ft`):** Morton recommends `9.0–12.0 m` where trees grow to natural multi-decade `8–18 m` dimensions[^morton_1987_emblic][^eagri_lec31].
3. **Protect juveniles for 3 years:** Provide wind/sun shelter from dry hot `May–June` winds and wrap trunks against winter frost for the first `3 years` while watering every `15 days` in summer until established[^eagri_lec31][^morton_1987_emblic].

[^morton_1987_emblic]: https://hort.purdue.edu/newcrop/morton/emblic.html
[^tnau_amla]: https://agritech.tnau.ac.in/horticulture/horti_fruits_amla.html
[^eagri_lec31]: http://eagri.org/eagri50/HORT282/pdf/lec31.pdf
[^priyanka_2025_si]: https://agrimagazine.in/wp-content/uploads/2025/07/E-AGM-02-07-126-450-456.pdf
