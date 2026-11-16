---
type: Procedure
title: Harvest, Scald-Peel, and Prepare Tamarillo
status: draft
sources:
  - id: morton_1987_tamarillo
    title: 'Morton, J. 1987. Tree Tomato (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
  - id: rhs_tamarillo
    title: 'Royal Horticultural Society (RHS): Solanum betaceum'
    resource: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
  - id: icraf_tamarillo
    title: 'World Agroforestry (ICRAF): Cyphomandra betacea (Uganda Monograph)'
    resource: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/tamarillo.md
  claims:
    - id: tamarillo-bearing-yield-window
      kind: descriptive
      statement: 'Tamarillo begins bearing roughly 1.5 to 2 years after planting and reaches peak harvests around Years 3 and 4, commonly yielding 20 to 30 kg per tree under favorable subtropical management.'
      quantity:
        property: tree_annual_yield
        min: 20
        max: 30
        unit: kg
        basis: productive subtropical mature tree crop (Brazil benchmark)
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Harvesting and Yield'
        - source_id: icraf_tamarillo
          relation: supports
          locator: 'Fruit yield timing'
    - id: tamarillo-stem-clip-pick
      kind: recommendation
      statement: 'Clip ripe orange, red, or purple-red fruits selectively over several months leaving roughly a 1/2 in (~1.3 cm) stem attached to protect storage life without tearing the calyx.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Harvesting and Yield'
        - source_id: rhs_tamarillo
          relation: supports
          locator: 'Seasonal interest'
    - id: tamarillo-scald-peel-stain-safety
      kind: recommendation
      statement: 'Blanch whole tamarillos in boiling water for 4 minutes and strip off the tough bitter skin from the stem end before slicing, halving, or stewing; protect wooden surfaces from indelible juice stains and strain flat bitter seeds for sauces.'
      quantity:
        property: scald_peeling_duration
        value: 4
        unit: min
        basis: boiling-water blanch to slip tough bitter skin cleanly
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Food Uses'
---

Selective picking, boiling-water skin removal, and kitchen handling for [Tamarillo](../crops/tamarillo.md).

## Timing and Yield Expectations

- <a id="tamarillo-bearing-yield-window"></a>Young trees generally produce a light first harvest `1.5–2 years` after planting and hit peak output in years `3–4`, yielding roughly `20–30 kg` (`44–66 lb`) per well-tended tree annually across an extended `5`-month or staggered harvest season[^morton_1987_tamarillo][^icraf_tamarillo].

## Steps

1. **Clip selectively by full cultivar color:** <a id="tamarillo-stem-clip-pick"></a>Wait until each egg-shaped berry turns solid yellow-orange, crimson, or deep purple-red with subtle softening (earlier unripe green fruit remains acrid). Snip the pedicel leaving `~1/2 in` (`~1.3 cm`) stem attached—note Morton prints `1/2 in` alongside an obvious metric typo `(12.5 cm)`; trim at roughly half an inch so the calyx stays sealed in transit[^morton_1987_tamarillo][^rhs_tamarillo].
2. **Protect delicate brittle limbs during pick:** Because tamarillo wood snaps under body weight or ladder leaning, use lightweight step-ladders and steady fruiting twigs with one hand while clipping with sanitized shears[^morton_1987_tamarillo].
3. **Scald and peel off the tough bitter skin:** <a id="tamarillo-scald-peel-stain-safety"></a>Do not eat or cook fruit with the skin on: the skin is tough, dry, and strongly bitter[^morton_1987_tamarillo]. Submerge whole fruits in **boiling water for `4 minutes`**, lift out, let cool briefly, and peel cleanly starting at the stem end (or halve peeled fruits raw and scoop out only juicy sweet-tart pulp)[^morton_1987_tamarillo].
4. **Avoid stain damage and bitter seeds:** Cut peeled fruit on non-porous glass, stone, or stainless boards rather than bare wood—red/purple tamarillo juice leaves an **indelible stain**—and press cooked compotes, chutneys, or jam purees through a sieve when removing the flat bitter seeds[^morton_1987_tamarillo].

## Culinary and Postharvest Notes

- **Fresh vs. cooked uses:** Peeled halves may be sprinkled with light sugar, sliced into savory salads, poached/stewed into sauces and chutneys, or sieved for jellies (leveraging natural pectin) and tart tropical drinks[^morton_1987_tamarillo].
- **Fruit rot and borer culling:** Discard berries bruised by fruit flies, *Neoleucinodes* borers, or sunken dark anthracnose rings (*Colletotrichum*) cleanly rather than letting rotted drops multiply inoculum beneath the canopy[^morton_1987_tamarillo].

[^morton_1987_tamarillo]: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
[^rhs_tamarillo]: https://www.rhs.org.uk/plants/300972/solanum-betaceum-f/details
[^icraf_tamarillo]: https://apps.worldagroforestry.org/usefultrees/pdflib/Cyphomandra_betacea_UGA.pdf
