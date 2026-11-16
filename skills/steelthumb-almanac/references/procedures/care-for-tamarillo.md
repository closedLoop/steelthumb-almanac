---
type: Procedure
title: Prune, Mulch, and Defend Tamarillo Against Viruses
status: draft
sources:
  - id: morton_1987_tamarillo
    title: 'Morton, J. 1987. Tree Tomato (Fruits of Warm Climates, Purdue NewCROP)'
    resource: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
  - id: rnzih_tamarillo
    title: 'RNZIH Plant Doctor (Blanchon, D.): Growing Tamarillos'
    resource: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
  - id: jaramillo_2011_tamarillo
    title: 'Jaramillo et al. 2011. Detection of a complex of viruses in tamarillo orchards in Colombia (Trop. Plant Pathol. 36:150-159)'
    resource: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
  - id: rhs_tomato_viruses
    title: 'Royal Horticultural Society (RHS): Tomato Viruses'
    resource: https://www.rhs.org.uk/disease/tomato-viruses
  - id: ucipm_prune_nematodes
    title: 'UC IPM: Dagger and Root-Knot Nematodes (Xiphinema and Meloidogyne)'
    resource: https://ipm.ucanr.edu/agriculture/prune/nematodes/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/tamarillo.md
  claims:
    - id: tamarillo-new-wood-pruning-timing
      kind: recommendation
      statement: 'Prune out fruited branches annually because tamarillo bears on new wood; prune in spring for main autumn-winter fruit or prune in autumn to shift harvest to summer and early fall.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Culture / Pruning'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Pruning'
    - id: tamarillo-no-root-cultivation
      kind: recommendation
      statement: 'Do not hoe or cultivate deeply around tamarillo bases because roots sit shallow near the surface; suppress weeds with mulch and provide steady summer water.'
      evidence:
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Culture'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Watering and Feeding'
    - id: tamarillo-virus-rogue-vector-control
      kind: recommendation
      statement: 'Control green aphids and thrips early, keep tamarillo away from potatoes and tomatoes, disinfect pruning tools (hot soapy wash plus Virkon S), and rogue virus-infected trees promptly because TaMV, PVY, CMV, PLRV, and bootlace complexes have no chemical cure.'
      evidence:
        - source_id: jaramillo_2011_tamarillo
          relation: supports
          locator: 'Results / Discussion'
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Pests and Diseases'
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Diseases'
        - source_id: rhs_tomato_viruses
          relation: supports
          locator: 'Control'
    - id: tamarillo-five-year-replant
      kind: recommendation
      statement: 'Expect declining yield and escalating virus accumulation around Year 5 to 6 (rarely holding past 11 to 12 years), and replant fresh wind-sheltered blocks from virus-free stock every 5 to 6 years.'
      quantity:
        property: replacement_cycle
        min: 5
        max: 6
        unit: year
        basis: practical commercial/home orchard turnover
      evidence:
        - source_id: rnzih_tamarillo
          relation: supports
          locator: 'Lifespan'
        - source_id: morton_1987_tamarillo
          relation: supports
          locator: 'Harvesting and Yield'
---

Seasonal pruning, root-zone care, and pathogen management for [Tamarillo](../crops/tamarillo.md).

## Steps

1. **Annual heading pruning on fruited shoots:** <a id="tamarillo-new-wood-pruning-timing"></a>Because blossoms form strictly on new growth rather than old naked wood, annually shorten or cut out limbs that finished fruiting (once frost danger has passed), leaving vigorous balanced stubs that throw fruiting laterals[^morton_1987_tamarillo][^rnzih_tamarillo]. Time cuts strategically: pruning in **spring** stimulates summer shoots that mature main fruit in **autumn and winter**, whereas pruning in **autumn** shifts bearing into **summer and early fall** (allowing staggered blocks to extend harvest)[^morton_1987_tamarillo]. Disinfect loppers between trees[^rhs_tomato_viruses].
2. **Mulch shallow roots without hoeing:** <a id="tamarillo-no-root-cultivation"></a>NEVER spade, rototill, or deep-hoe beneath the dripline—tamarillo feeder roots lie just beneath the soil surface and rot or shock if severed[^morton_1987_tamarillo][^rnzih_tamarillo]. Top up coarse organic mulch, irrigate steadily through dry summer weather without puddling, and side-dress modestly over the mulch.
3. **Scout insects, powdery mildew, and Solanaceae viruses:** <a id="tamarillo-virus-rogue-vector-control"></a>
   - **Aphids & Viruses:** Tamarillo shows useful tolerance to *Tobacco mosaic virus* (`TMV`), yet suffers severe yield collapse from green-aphid-vectored viruses including *Tamarillo mosaic virus* (`TaMV`), `"bootlace"` virus (causing narrow strap-like leaves), `PVY` (over `96%` identical to Colombian potato `PVYNTN`), `PLRV`, `CMV`, `ToMV`, thrips-borne `TSWV`, and nematode-borne `ToRSV`/`Arabis mosaic` (*Xiphinema diversicaudatum*)[^morton_1987_tamarillo][^jaramillo_2011_tamarillo]. Control aphids early, wash hands, sterilize pruning blades in hot soapy water + `Virkon S`, keep potato/tomato crops separate, and rogue any tree developing mosaic blotching, vein outgrowths, hard uneven pulp, or purple skin patches[^rhs_tomato_viruses][^jaramillo_2011_tamarillo][^rnzih_tamarillo].
   - **Fungal canopy diseases:** Thin overcrowded inner twigs after harvest and burn or bag blighted wood to manage powdery mildew (*Erysiphe*/*Oidium* white leaf coating), *Sclerotinia* tip dieback, *Ascochyta* stem/fruit rot, and *Colletotrichum acutatum* anthracnose[^morton_1987_tamarillo][^rnzih_tamarillo][^jaramillo_2011_tamarillo].
4. **Rotate out aging trees every `5–6` years:** <a id="tamarillo-five-year-replant"></a>Even well-sheltered orchards lose vigor around years `5–6` (though exceptional low-virus blocks last `11–12` years); plan staggered new seedlings or clean nursery stock into non-nematode, non-Solanaceae sites rather than endlessly nursing stunted, virus-laden stumps[^rnzih_tamarillo][^morton_1987_tamarillo][^ucipm_prune_nematodes].

## Diagnostics Matrix

- **Bronzed crisp margins on windy coast:** Wind-burn mimicking frost; strengthen windbreak rather than diagnosing pathogen[^rnzih_tamarillo].
- **Sudden yellowing/collapse after heavy rain:** `"Wet feet"` hypoxia/root rot; inspect drainage (deep cultivation won't save waterlogged roots)[^rnzih_tamarillo][^morton_1987_tamarillo].
- **Narrow strap-like `"bootlace"` foliage or blotchy fruit + mottling:** Viral complex (`TaMV`/`PVY`/`CMV`/`PLRV`); no cure—prevent propagation and rogue out[^morton_1987_tamarillo][^jaramillo_2011_tamarillo][^rnzih_tamarillo].

[^morton_1987_tamarillo]: https://hort.purdue.edu/newcrop/morton/tree_tomato.html
[^rnzih_tamarillo]: https://www.rnzih.org.nz/Plant_Doctor/Growing_tamarillos.htm
[^jaramillo_2011_tamarillo]: https://www.scielo.br/j/tpp/a/9JJyKjHww54Xhn5fVJRpBGb/?lang=en
[^rhs_tomato_viruses]: https://www.rhs.org.uk/disease/tomato-viruses
[^ucipm_prune_nematodes]: https://ipm.ucanr.edu/agriculture/prune/nematodes/
