---
type: Procedure
title: 'Establish Soursop: Site Selection, Grafting, Spacing, and Early Feeding'
description: Step-by-step establishment guide for Annona muricata L. covering warm frost-free windbreak siting, pH 5.0-6.5 drainage prep, propagation, planting depth, and juvenile nutrition.
status: draft
sources:
  - id: ctahr-fn22
    title: 'UH-CTAHR Cooperative Extension: Soursop (F&N-22, June 2011)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf
  - id: morton-soursop
    title: 'Purdue NewCROP: Soursop (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/soursop.html
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: nparks-muricata
    title: 'NParks Flora&FaunaWeb Singapore: Annona muricata L.'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258
  - id: pmc-mex-annona
    title: 'Current Situation and Perspectives of Fruit Annonaceae in Mexico (PMC8747276)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/soursop.md
  claims:
    - id: establish-soursop-seed-germ
      kind: recommendation
      statement: Sow fresh soursop seed in warm, shaded, moist well-drained flats where germination typically completes in 15 to 30 days, or graft selected scions onto seedling rootstock to secure uniform fiberless fruit and earlier cropping by year 3.
      applicability:
        conditions: Nursery propagation of seedlings or clonally grafted saplings.
      quantity:
        property: germination-window
        unit: days
        min: 15
        max: 30
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 seed germination 15-30 days, grafted trees bear ~3 years
        - source_id: nparks-muricata
          relation: supports
          locator: Germination within 20-30 days in moist, shaded soil; seedlings fruit in 3-5 years
    - id: establish-soursop-site-altitude
      kind: recommendation
      statement: Site orchards in full sun in frost-free lowlands up to 800 to 1,070 m elevation with windbreak shelter, avoiding constant trade winds and prolonged temperatures below 10 °C (50 °F).
      applicability:
        conditions: Tropical and warm frost-free coastal home or commercial plantings.
      quantity:
        property: maximum-commercial-elevation
        unit: m
        min: 800
        max: 1070
      evidence:
        - source_id: pmc-mex-annona
          relation: supports
          locator: Section 1 cultivated in warm climates from sea level to 800 m
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 1 elevation up to 3,000 ft (~915 m); wind protection recommended
        - source_id: morton-soursop
          relation: supports
          locator: Climate section up to 3,500 ft (1,070 m) and severe damage below 37 °F / light frost
        - source_id: ifas-hs1499
          relation: supports
          locator: Table 1 intolerant of constant winds; >few days <50 °F causes chilling injury
    - id: establish-soursop-spacing
      kind: recommendation
      statement: Space trees according to canopy management intensity—from 2.4 × 2.4 m (8 × 8 ft) for dwarf-topped 1.8 m trees in intensive Puerto Rico or garden blocks up to 3.7–4.6 m in Florida home yards and 6.0 × 7.5 m (20 × 25 ft) on fertile uncrowded orchards.
      applicability:
        conditions: Field layout prior to digging planting holes.
      quantity:
        property: in-row-tree-spacing
        unit: m
        min: 2.4
        max: 6.0
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 Puerto Rico 8x8 ft (~2.4 m) vs Hawaii/wide orchards 12-15 ft to 20x25 ft (6.0-7.6 m)
        - source_id: morton-soursop
          relation: supports
          locator: Culture section 12-15 ft close spacing to 20x25 ft standard
    - id: establish-soursop-feeding
      kind: recommendation
      statement: Plant container-grown trees level with native grade without trapping non-degraded mulch in the hole, keep surface mulch clear of the trunk collar, and feed juvenile trees regularly with balanced NPK (such as quarterly 10-10-10 or organic 6-6-6 paired with drip moisture in dry spells).
      applicability:
        conditions: Years 1 to 3 canopy establishment prior to mature fruiting regime.
      evidence:
        - source_id: ctahr-fn22
          relation: supports
          locator: p. 2 fertilization (10-10-10 every 3 months or 6-6-6 organic, mulch/drip irrigation for shallow roots)
        - source_id: nparks-muricata
          relation: supports
          locator: Fibrous shallow roots require mulching during hot dry periods without waterlogging
---

# Establish Soursop (*Annona muricata*)

Return to crop overview: [Soursop crop profile](../crops/soursop.md).

## 1. Choosing Propagation Material

<a id="establish-soursop-seed-germ"></a>
Soursop seeds germinate cleanly when sown fresh into warm, shaded, well-aerated flats, emerging within 15 to 30 days[^ctahr-fn22][^nparks-muricata]. Seedlings show narrower trait drift than many tropical tree fruits, yet seedling variability in fiber content, stone-cell grit, and bearing age means clonal grafting onto young seedling rootstocks is preferred where superior named selections (such as `'Morada'` or Mexico's `'Guanay-1'`, `'Guanay-2'`, and `'Guanay-3'`) are available[^ctahr-fn22][^morton-soursop][^pmc-mex-annona]. Grafted trees typically begin fruiting around year 3 versus 3 to 5 years from seed[^ctahr-fn22][^nparks-muricata]. Avoid container-bound nursery stock with circling taproots.

## 2. Site, Microclimate & Soil Preparation

<a id="establish-soursop-site-altitude"></a>
1. **Verify thermal bounds first:** *Annona muricata* is strictly tropical. Establish outdoors only where winter temperatures stay above freezing (30–32 °F damages or kills mature wood) and prolonged periods below 50 °F (10 °C) do not occur[^ifas-hs1499]. Commercial zones cluster from sea level up to 800–1,070 m elevation in humid tropics and protected warm coastal microclimates[^ctahr-fn22][^morton-soursop][^pmc-mex-annona].
2. **Site a windbreak before planting:** Constant breezes—even moderate trade winds—desiccate foliage, bruise young bark, and uproot or deform trees because soursop has shallow, fibrous anchoring roots[^ctahr-fn22][^ifas-hs1499][^nparks-muricata].
3. **Prepare well-drained soil (pH 5.0–6.5):** Choose fertile sandy loam or porous volcanic/limestone soil with unrestricted subsoil drainage[^ctahr-fn22][^morton-soursop]. Note a documented source nuance: UF/IFAS HS1499 ranks guanábana moderately tolerant of brief soil saturation compared with flood-intolerant sugar apple[^ifas-hs1499], whereas Hawaii and Singapore extension guides warn against waterlogging and chronic wet roots[^ctahr-fn22][^nparks-muricata]. On flat high-water-table ground, plant on raised beds or mounds so surface roots remain aerated.

## 3. Spacing & Planting Technique

<a id="establish-soursop-spacing"></a>
- **Small backyard / intensive topped block:** Space 2.4 × 2.4 m (8 × 8 ft) when topping trees around 1.8 m (6 ft) for hand pollination and insect bagging[^ctahr-fn22].
- **Standard home or semi-intensive row:** Space 3.7–4.6 m (12–15 ft) apart in full sun, maintaining height around 2.4–3.7 m (8–12 ft)[^ctahr-fn22][^morton-soursop].
- **Low-input wide orchard:** Space 6.0 × 7.5 m (20 × 25 ft) on deep soils[^ctahr-fn22][^morton-soursop].

Plant with the nursery rootball top level with surrounding grade, never burying raw wood-chip mulch in the backfill pit where it can rot or nitrogen-tie the shallow fibrous root zone[^ctahr-fn22]. Water immediately to settle air pockets.

## 4. Juvenile Irrigation, Mulch & Nutrition

<a id="establish-soursop-feeding"></a>
Because shallow fibrous roots dry quickly in tropical heat, apply a 5–10 cm organic mulch ring from the dripline inward while stopping 15–30 cm short of the trunk collar[^ctahr-fn22][^nparks-muricata]. Pair mulch with drip or microsprinkler irrigation during dry spells; prolonged drought causes premature abscission of older leaves[^nparks-muricata]. Feed establishing trees roughly every 3 months with balanced complete fertilizer (such as 10-10-10 NPK or an organic 6-6-6 formulation paired with compost/manure topdressing) until fruiting maturity[^ctahr-fn22].

## Footnotes

[^ctahr-fn22]: Love, K., & Paull, R. E. (2011), *Soursop (F&N-22)*, UH–CTAHR Cooperative Extension, [CTAHR PDF](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-22.pdf).
[^morton-soursop]: Morton, J. F. (1987), *Soursop — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/soursop.html).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^nparks-muricata]: NParks Flora&FaunaWeb Singapore, *Annona muricata* L., [NParks](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3258).
[^pmc-mex-annona]: Hernández Fuentes, L. M., et al. (2022), *Current Situation and Perspectives of Fruit Annonaceae in Mexico*, Plants via PMC, [PMC8747276](https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/).
