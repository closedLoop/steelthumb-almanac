---
type: Procedure
title: 'Establish Hyssop: Calcareous Drainage, Lean Siting, Propagation, and Spacing'
description: 'Establishing Mediterranean Hyssopus officinalis subshrubs in sandy or rocky dry drainage away from soggy clay, spacing for hedges or shrubs, and propagating by seed, division, or cuttings.'
status: draft
sources:
  - id: ncsu-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Hyssopus officinalis'
    resource: https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/
  - id: cornell-hyssop
    title: 'Cornell Home Gardening Growing Guide: Hyssop (Hyssopus officinalis)'
    resource: https://gardening.cornell.edu/homegardening/scene825e.html
  - id: pfaf-hyssop
    title: 'Plants For A Future: Hyssopus officinalis'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis
  - id: pmc-hyssop-review
    title: 'Hyssopus officinalis L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/hyssop.md
  claims:
    - id: build-sharp-dry-drainage
      kind: recommendation
      statement: 'Site hyssop in full sun on raised, sandy, rocky, or gravelly lean soil rather than poorly drained heavy clay, and leave soil fertility low without rich manure so woody crowns do not rot over winter or grow soft and sprawling.'
      evidence:
        - source_id: pfaf-hyssop
          relation: supports
          locator: Dry calcareous poor soil and winter-wet rot warnings
        - source_id: ncsu-hyssop
          relation: supports
          locator: Full sun, well-drained loam/rocky/sandy preference, root rot warning
        - source_id: cornell-hyssop
          relation: qualifies
          locator: Tolerates pH 5.0-7.5 despite alkaline preference when sharply drained
    - id: propagate-seed-division-or-cuttings
      kind: recommendation
      statement: 'Start straight seed shallowly in spring warm beds or cold frames, propagate named pink or white flower forms vegetatively via April-May greenwood cuttings or June-July semi-ripe cuttings, and divide outer rooted shoots in spring or autumn.'
      evidence:
        - source_id: pfaf-hyssop
          relation: supports
          locator: Propagation calendar (spring cold-frame/seedbed sowing, spring/fall division, Apr/May & Jun/Jul cuttings)
        - source_id: cornell-hyssop
          relation: supports
          locator: Division, seed sowing, and greenwood/semi-ripe cutting guidance
    - id: space-subshrubs-for-airflow-and-nematode-check
      kind: recommendation
      statement: 'Space plants 12-18 in apart for tight border hedges or 18-36 in apart for uncrowded herb beds (30-50 cm rows commercially), and inspect roots or avoid nematode-infested warm sandy plots.'
      quantity:
        property: plant_spacing
        unit: in
        min: 12
        max: 36
      evidence:
        - source_id: ncsu-hyssop
          relation: supports
          locator: Spread 1-3 ft and soil/root-knot nematode watch
        - source_id: cornell-hyssop
          relation: supports
          locator: Border/hedge spacing and nematode problem note
        - source_id: pmc-hyssop-review
          relation: supports
          locator: Commercial 30 vs 50 cm row spacing comparison
---

# Establish Hyssop (*Hyssopus officinalis*)

Use this procedure to build Mediterranean drainage, choose propagation stock, and plant [hyssop](../crops/hyssop.md) crowns that survive wet winters without rotting.

## 1. Site selection, calcareous soil, and clay modification

<a id="build-sharp-dry-drainage"></a>1. **Sun & exposure**: Pick a sunny, breezy slope or raised bed (`>=6 hr` direct sun; tolerate light afternoon shade only in hot southern Zones `8–9`).[^ncsu-hyssop][^cornell-hyssop]
2. **Avoid heavy wet clay**: If native soil holds winter puddles or consists of tight clay, plant on a mounded berm, stone-edged rockery, or raised bed amended deeply with coarse builder's sand and crushed gravel rather than water-holding peat.[^pfaf-hyssop][^ncsu-hyssop] Root and crown rot kill *H. officinalis* far sooner than frost.
3. **Soil chemistry & lean fertility**: Hyssop performs best in neutral to calcareous soils (`pH 6.0–8.0+`, including chalky or limestone beds), yet adapts to **`pH 5.0–7.5`** whenever sharp drainage keeps roots dry.[^ncsu-hyssop][^pfaf-hyssop][^cornell-hyssop] Skip rich manures and heavy nitrogen fertilizer, which force weak sappy shoots that winterkill and yield diluted flavor.[^pfaf-hyssop] Check prior solanaceous/root crops for **root-knot nematode** galls before planting warm sandy gardens.[^ncsu-hyssop][^cornell-hyssop]

## 2. Seed sowing, division, and stem cuttings

<a id="propagate-seed-division-or-cuttings"></a>1. **Spring seed (species mix)**: Sow shallowly on warm, well-drained seedbed or cold-frame potting grit in spring and press firmly without deep burial.[^pfaf-hyssop][^cornell-hyssop] Seed-grown lots typically contain mostly violet-blue *f. cyaenus* along with occasional pale variants.
2. **Cuttings (clones & color forms)**: To keep uniform pink (*f. ruber* / `'Rosea'`), white (*f. albus* / `'Alba'`), or compact chemotypes, strike **greenwood tip cuttings in April–May** or **semi-ripe side shoots with a heel in June–July** in fast-draining perlite-sand mix.[^pfaf-hyssop]
3. **Division**: Split established woody-based clumps carefully in early spring or early autumn, keeping vigorous outer rooted sections while discarding barren woody centers.[^pfaf-hyssop][^cornell-hyssop]

## 3. Spacing and first-year establishment

<a id="space-subshrubs-for-airflow-and-nematode-check"></a>1. **Spacing**:
   - **Culinary knot hedge**: `12–18 in` (`30–45 cm`) apart so shoots knit cleanly with seasonal shearing.[^cornell-hyssop][^pmc-hyssop-review]
   - **Specimen herb shrub**: `18–36 in` (`1.5–3 ft`) apart so wind dries lower woody crowns fast after summer storms.[^ncsu-hyssop]
2. **Post-plant moisture & gravel mulch**: Water deeply at planting and weekly only until white roots establish into dry mineral soil, then cut supplemental irrigation sharply.[^pfaf-hyssop] Mulch with `1 in` coarse grit or fine gravel rather than damp shredded bark touching woody collars.

## Sources

[^ncsu-hyssop]: NC State Extension Gardener Plant Toolbox: *Hyssopus officinalis* — <https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/>
[^cornell-hyssop]: Cornell Home Gardening Growing Guide: Hyssop (*Hyssopus officinalis*) — <https://gardening.cornell.edu/homegardening/scene825e.html>
[^pfaf-hyssop]: Plants For A Future: *Hyssopus officinalis* — <https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis>
[^pmc-hyssop-review]: *Hyssopus officinalis* L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/>
