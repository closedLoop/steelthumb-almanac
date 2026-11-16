---
type: Crop
title: 'Culinary Lavender (Lavandula angustifolia)'
description: 'Evidence-linked horticultural profile for pesticide-free culinary Lavandula angustifolia buds and foliage, separating low-camphor culinary cultivars from camphoraceous lavandin (Lavandula × intermedia), detailing alkaline sharp drainage, green-wood pruning boundaries, and bud-stage morning harvest.'
status: draft
sources:
  - id: pmc_9000678
    title: 'Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/'
  - id: pmc_10096058
    title: 'Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/'
  - id: pmc_13664862
    title: 'Uçuk & Spence (2026) — Culinary suitability and cultivar/concentration effects in lavender gastronomy (PMC13664862)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13664862/'
  - id: rhs_lavender_guide
    title: 'Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)'
    resource: 'https://www.rhs.org.uk/plants/lavender/growing-guide'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: rhs_award_lavenders
    title: 'Royal Horticultural Society — 10 Award-Winning Lavenders (H5 L. angustifolia cultivars)'
    resource: 'https://www.rhs.org.uk/plants/trials-awards/using-award-winning-plants/10-award-winning-lavenders'
  - id: rhs_angustifolia
    title: 'Royal Horticultural Society — Lavandula angustifolia Plant Details'
    resource: 'https://www.rhs.org.uk/plants/91398/lavandula-angustifolia/details'
  - id: grin_angustifolia
    title: 'USDA GRIN-Global — Lavandula angustifolia Mill. Taxonomy (ID 21677)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=21677'
  - id: grin_intermedia
    title: 'USDA GRIN-Global — Lavandula × burnatii (syn. L. × intermedia) Taxonomy (ID 405194)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=405194'
  - id: ncsu_lavender_prod
    title: 'NC State Extension — Lavender History, Taxonomy, and Production'
    resource: 'https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/'
  - id: ncsu_angustifolia
    title: 'NC State Extension Gardener Plant Toolbox — Lavandula angustifolia'
    resource: 'https://plants.ces.ncsu.edu/plants/lavandula-angustifolia/'
  - id: csu_lavender
    title: 'Colorado State University Extension — Growing Lavender in Colorado'
    resource: 'https://extension.colostate.edu/resource/growing-lavender-in-colorado/'
  - id: umass_lavender
    title: 'UMass Extension — Lavender Production in Massachusetts'
    resource: 'https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts'
  - id: illinois_lavender
    title: 'University of Illinois Extension — Lavender'
    resource: 'https://extension.illinois.edu/herbs/lavender'
  - id: purdue_herbs
    title: 'Purdue University Extension — Growing Herbs (HO-28-W)'
    resource: 'https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: culinary-pesticide-free-boundary
      kind: recommendation
      statement: 'Maintain a zero non-food systemic ornamental pesticide boundary on lavender managed for culinary harvest; hold newly purchased ornamental plants free of prohibited sprays for at least 90 days and harvest only unsprayed new floral growth.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Pesticide-free rule for edible flowers and 3-month clean-growth hold on non-edible nursery stock'
    - id: angustifolia-low-camphor-fit
      kind: descriptive
      statement: 'Same-plot essential oil analysis shows true English lavender (Lavandula angustifolia) holds 0.32–0.97% camphor and 26.14–57.07% linalool, explaining its sweet culinary balance relative to high-camphor lavandin.'
      quantity:
        property: essential_oil_camphor_fraction
        unit: '%'
        min: 0.32
        max: 0.97
      applies_when:
        taxon: 'Lavandula angustifolia'
      evidence:
        - source_id: pmc_9000678
          relation: supports
          locator: 'Results comparative GC-MS essential oil table (L. angustifolia vs. L. × intermedia)'
        - source_id: grin_angustifolia
          relation: supports
          locator: 'Accepted taxon Lavandula angustifolia Mill.'
        - source_id: pmc_13664862
          relation: qualifies
          locator: 'Culinariness and aroma congruence across cultivar and concentration'
    - id: intermedia-high-camphor-separation
      kind: descriptive
      statement: 'Lavandin (Lavandula × intermedia, syn. L. × burnatii, a sterile L. angustifolia × L. latifolia hybrid) contains 10.11–12.55% camphor alongside elevated borneol (5.49–8.71%) and eucalyptol, giving sharper medicinal notes generally avoided in delicate sweet cooking.'
      quantity:
        property: essential_oil_camphor_fraction
        unit: '%'
        min: 10.11
        max: 12.55
      applies_when:
        taxon: 'Lavandula × intermedia'
      evidence:
        - source_id: pmc_9000678
          relation: supports
          locator: 'Results comparative GC-MS table (camphor, borneol, eucalyptol fractions)'
        - source_id: pmc_10096058
          relation: supports
          locator: 'Botanical and chemical hybrid profile of Lavandula × intermedia'
        - source_id: grin_intermedia
          relation: supports
          locator: 'Taxon record for hybrid Lavandula × burnatii / L. × intermedia'
    - id: soil-ph-alkaline-drainage
      kind: recommendation
      statement: 'Site culinary Lavandula angustifolia in full sun and sharply draining poor-to-moderate mineral soil within a neutral-to-alkaline pH range of 6.4–8.3, avoiding damp nitrogen-rich sites.'
      quantity:
        property: soil_ph
        unit: pH
        min: 6.4
        max: 8.3
      evidence:
        - source_id: ncsu_lavender_prod
          relation: supports
          locator: 'Site and soil pH 6.4–8.3 drainage requirements'
        - source_id: umass_lavender
          relation: qualifies
          locator: 'Massachusetts commercial target pH 6.5–7.5 and inorganic crown mulch'
        - source_id: rhs_lavender_guide
          relation: supports
          locator: 'Full sun, chalky/alkaline free-draining low-fertility recommendation'
    - id: green-wood-pruning-boundary
      kind: recommendation
      statement: 'Prune spent flower stalks plus roughly 2.5 cm (about one-third) of leafy green shoots immediately after late-summer flowering, never cutting into bare woody lower stems that fail to sprout new buds.'
      quantity:
        property: leafy_shoot_trim_margin
        unit: cm
        value: 2.5
      evidence:
        - source_id: rhs_lavender_guide
          relation: supports
          locator: 'Pruning rule: remove spent stalks plus 2.5 cm leaf growth without cutting old wood'
        - source_id: csu_lavender
          relation: supports
          locator: 'Annual trim of roughly one-third green growth and warning against bare-wood cuts'
        - source_id: umass_lavender
          relation: supports
          locator: 'Avoidance of severe cuts into older woody crown stems'
    - id: bud-stage-morning-harvest
      kind: recommendation
      statement: 'Harvest dry culinary flower spikes in the morning just as lower florets begin to open from tight coloured buds, drying harvested stems cleanly over 7–14 days out of direct sunlight.'
      quantity:
        property: bundle_drying_duration
        unit: days
        min: 7
        max: 14
      evidence:
        - source_id: ncsu_lavender_prod
          relation: supports
          locator: 'Harvest timing at first floret opening and 7–14 day drying duration'
        - source_id: csu_lavender
          relation: supports
          locator: 'Morning harvest guidance before midday heat'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Dry morning pick for clean edible flowers'
  relations: []
---

# Culinary Lavender (*Lavandula angustifolia*)

**Culinary lavender** (*Lavandula angustifolia* Mill.; Lamiaceae) is a woody Mediterranean subshrub grown specifically for fragrant, low-camphor flower buds and sparing young shoots used in baked goods, syrups, teas, infusions, and savoury *herbes de Provence* blends.[^grin_angustifolia][^ncsu_lavender_prod][^rhs_edible_flowers] Unlike ornamental landscaping stocks or high-yielding fragrance hybrids, culinary production depends on **true English lavender species verification**, **zero non-food systemic ornamental pesticide contamination**, **fast mineral drainage at neutral-to-alkaline pH**, and **strictly green-wood pruning** above the woody crown.[^pmc_9000678][^rhs_edible_flowers][^rhs_lavender_guide]

## Quick reference

| Facet | Verified Guidance | Key Sources |
| --- | --- | --- |
| **Material** | True *Lavandula angustifolia* Mill. cultivars (e.g., `'Hidcote'`, `'Imperial Gem'`, `'Miss Katherine'`, `'Beechwood Blue'`, `'Alba'`), `0.32–0.97%` camphor vs. lavandin *L. × intermedia* (`10.11–12.55%` camphor); verify UK/EU plant passports for *Xylella fastidiosa* biosecurity | [^pmc_9000678][^pmc_10096058][^rhs_award_lavenders][^rhs_lavender_guide] |
| **Site, soil & pH** | Full sun (`6+` hr); crisp mineral drainage; `pH 6.4–8.3` (UMass `6.5–7.5`; NC State `6.0–8.0+`); poor-to-moderate fertility; mounds (`20–30 cm`) or grit containers (`30–40 cm`) on clay; CSU warns against mixing sand/gravel directly into clay | [^ncsu_lavender_prod][^umass_lavender][^rhs_lavender_guide][^csu_lavender] |
| **Planting & propagation** | Spring plant container stock (Apr–May); space `30–45 cm` (hedges) to `60–90 cm` (`2–3 ft`) for airflow; propagate via `10 cm` (`4 in`) tip or semi-ripe cuttings rooting in ~`14 days` with `24–27 °C` (`75–80 °F`) bottom heat | [^rhs_lavender_guide][^ncsu_lavender_prod][^purdue_herbs] |
| **Care & pruning** | Zero fertilizer push; keep heavy damp sawdust/wood-chip mulch off crown (use gravel/crushed stone away from stems); shear spent stalks + `~2.5 cm` (`1 in`, ~`1/3`) green foliage post-bloom — **never cut into bare old wood** | [^rhs_lavender_guide][^ncsu_lavender_prod][^umass_lavender][^csu_lavender] |
| **Diagnostics & investigate** | Crown wilting/dark root decay in damp soil (`Phytophthora`/waterlogging) vs. late spring dormancy (wait before culling); white frothy spittlebug foam or rosemary beetles vs. systemic wilting | [^ncsu_angustifolia][^csu_lavender][^rhs_lavender_guide] |
| **Harvest & preparation** | Dry morning cut of spikes when buds show vivid colour and only initial basal florets crack open (or ~`50%` open for distillation); shade/low-heat dry `7–14 days` from ~`70–80%` moisture; rub dry buds cleanly off stalks | [^ncsu_lavender_prod][^csu_lavender][^rhs_edible_flowers][^illinois_lavender] |
| **Safety & boundaries** | **Zero non-food systemic ornamental pesticide boundary**; >=`90 d` clean hold if stock pesticide history is uncertain; low-severity concentrated-oil GI nausea/vomiting & cat/dog/horse toxicity; use buds lightly to avoid soapy/medicinal overload | [^rhs_edible_flowers][^ncsu_angustifolia][^pmc_13664862] |
| **Sources & gaps** | Strong botanical GC-MS, extension drainage, and RHS pruning alignment; regional cultivar-by-soil culinary sensory trials remain active evidence gaps | [^pmc_13664862][^umass_lavender] |

---

## Culinary safety boundary: zero systemic pesticides

<a id="culinary-pesticide-free-boundary"></a>Strictly maintain a **zero non-food systemic ornamental pesticide boundary** across any lavender bed harvested for kitchen use.[^rhs_edible_flowers] No conventional synthetic garden pesticides carry food-crop approval for edible flowers, so ornamental nursery transplants treated before purchase must never be harvested during their initial growth flush.[^rhs_edible_flowers] Quarantine uncertain nursery purchases outside harvest for at least **90 days** (`>= 3 months`), water without feeding to avoid forcing soft flush, and harvest only later pesticide-free floral stems grown cleanly on site — or propagate fresh cuttings from unsprayed mother plants.[^rhs_edible_flowers][^rhs_lavender_guide]

## Species identity: *Lavandula angustifolia* vs. *Lavandula × intermedia*

<a id="angustifolia-low-camphor-fit"></a>Choosing the wrong *Lavandula* species is the single commonest cause of harsh, "soapy", or medicinal culinary lavender.[^pmc_10096058][^pmc_13664862] Same-plot Poland GC-MS comparisons confirm that true **English lavender** (*Lavandula angustifolia* Mill.; syn. *L. vera*, *L. officinalis*) produces an essential oil fraction dominated by floral **linalool (`26.14–57.07%`)** with trace **camphor (`0.32–0.97%`)**, generating a clean, delicate herbal-floral profile prized in pastries, teas, and syrups despite modest oil yields (`8–30 kg/ha`).[^pmc_9000678][^grin_angustifolia] RHS hardy **H5** compact selections such as `'Hidcote'`, `'Imperial Gem'`, `'Miss Katherine'`, `'Beechwood Blue'`, and white `'Alba'` provide cold hardiness plus compact, richly coloured flower spikes.[^rhs_award_lavenders][^rhs_angustifolia]

<a id="intermedia-high-camphor-separation"></a>By contrast, **lavandin** (*Lavandula × intermedia* Emeric ex Loisel., indexed in GRIN under *Lavandula × burnatii* Briq.) is a vigorous sterile hybrid between *L. angustifolia* and spike lavender (*L. latifolia*).[^grin_intermedia][^pmc_10096058] In comparative field plots, lavandin distilled `40–220 kg/ha` of oil containing **`10.11–12.55%` camphor**, **`5.49–8.71%` borneol**, and **`0.47–7.41%` 1,8-cineole (eucalyptol)** — producing bold, eucalyptus-like medicinal notes valued for soaps and perfumery rather than subtle baking.[^pmc_9000678][^pmc_10096058] Visually distinguish them before harvesting: *L. angustifolia* forms a tighter shrub to `~50 cm` with shorter (`10–25 cm`) **unbranched** flower stalks and compact `4–5 cm` spikes, whereas lavandin builds larger domes (`60–150 cm`) with taller, **branched** stalks and lax, pointed spikes.[^pmc_10096058] Uçuk & Spence qualify that recipe dosage and culinary aroma congruence still determine consumer acceptance: even true *L. angustifolia* turns bitter or medicinal if steeped too long or overdosed, while trace artisanal uses of other chemotypes depend on careful pairing rather than default substitution.[^pmc_13664862]

## Site, sharp drainage & soil amendment disagreements

<a id="soil-ph-alkaline-drainage"></a>*Lavandula angustifolia* requires full sun, steady air circulation, lean fertility, and fast internal drainage at **neutral-to-alkaline pH (`6.4–8.3`)** (UMass commercial production targets `6.5–7.5`, while NC State's plant toolbox lists tolerance across `6.0–8.0+`).[^ncsu_lavender_prod][^umass_lavender][^ncsu_angustifolia][^rhs_lavender_guide] Excess nitrogen or wet winter roots shortens shrub lifespan dramatically.[^rhs_lavender_guide][^illinois_lavender]

Regional extension guides disagree specifically on how to remediate heavy clay soils:

- **Mound/grit drainage vs. no-sand clay warning:** RHS advises planting into `20–30 cm` (`8–12 in`) raised mounds on clay or into `30–40 cm` containers blended with up to `25%` coarse grit and sheltered from winter rain.[^rhs_lavender_guide] Colorado State University explicitly warns growers **not** to mix sand or gravel into native clay soils — which reduces pore space and can set like concrete — and instead recommends `1/4-inch` bark amendment or building fully raised beds topped with gravel mulch.[^csu_lavender]
- **Organic mulch warning:** NC State warns that thick sawdust or damp organic wood-chip mulches trap crown humidity, encourage fungal rot, and shelter stem pests, aligning with UMass guidance to surface-mulch with coarse gravel or crushed stone held clear of the woody base.[^ncsu_lavender_prod][^umass_lavender]

## Propagation, planting & the green-wood pruning rule

Spring planting (April–May in temperate climates) outperforms autumn planting on damp sites because young roots establish before winter rain.[^rhs_lavender_guide] Space individual plants `60–90 cm` (`2–3 ft`) apart for dry-leaf airflow (or `30–45 cm` for tight dwarf hedges), and propagate clonal culinary cultivars vegetatively since seed grows unpredictably.[^ncsu_lavender_prod][^rhs_lavender_guide][^purdue_herbs] Take `10 cm` (`4 in`) non-flowering softwood or semi-ripe tip cuttings; NC State records rooting in `14 days` using `24–27 °C` (`75–80 °F`) bottom heat in 1:1 perlite:peat (or `95–100%` rooting in autumn semi-hardened cuttings in 1:1 coarse perlite:sterilized clay frit).[^ncsu_lavender_prod] Inspect nursery buys carefully: RHS classifies *Lavandula* as a high-risk host for quarantine bacterium *Xylella fastidiosa*, making clean local propagation or plant-passported stock essential.[^rhs_lavender_guide]

<a id="green-wood-pruning-boundary"></a>Immediately after summer bloom fades, shear spent floral stems together with roughly **`2.5 cm` (`1 in`, or about `1/3`) of leafy green shoot growth** to preserve a tight dome and avoid winter wind-split.[^rhs_lavender_guide][^csu_lavender] **Never cut hard back into bare, leafless brown old wood** below active leaf nodes: woody lavender stems lack vigorous dormant epicormic buds and rarely break new shoots from old bare wood, causing ragged crown collapse or shrub death.[^rhs_lavender_guide][^csu_lavender][^umass_lavender] In cold zones, do not dig up apparently lifeless crowns too early in spring — wait until sustained warm weather confirms whether green shoots are simply slow to break dormancy.[^csu_lavender]

## Diagnostics & harvest

Distinguish three common visual issues before acting:

1. **Sudden grey-brown wilting and black brittle roots in damp sites:** Root and crown rot triggered by saturated soil rather than drought; withhold irrigation, improve drainage or move healthy tips by cuttings rather than applying extra water.[^ncsu_angustifolia][^rhs_lavender_guide]
2. **Slow spring emergence vs. dead wood:** Wait for late-spring soil warming before pruning out winter-injured branches (`csu_lavender`).[^csu_lavender]
3. **White froth on shoots or metallic blue-green beetles:** Cuckoo spit (froghopper/spittlebug nymphs) and rosemary beetle feed on foliage; physically rinse froth with plain water or hand-pick beetles without spraying culinary plants.[^rhs_lavender_guide]

<a id="bud-stage-morning-harvest"></a>Harvest flower spikes on a **dry morning** once dew has evaporated and essential oil aroma concentrates before midday sun.[^rhs_edible_flowers][^csu_lavender] For bright culinary dried buds, cut stems when buds show deep colour and only the very first basal florets begin opening; harvesting closer to `50%` open suits distillation better, while fully blown blossoms shatter off the calyx during drying.[^ncsu_lavender_prod] Hang small airy bundles inverted out of direct sunlight (light bleaches flower pigments) for **`7–14 days`** until crisp from their `70–80%` fresh moisture, then strip dried calyces cleanly from stems into airtight jars.[^ncsu_lavender_prod][^illinois_lavender] Keep culinary quantities restrained to light aromatic pinches — concentrated lavender oil constituents (linalool/linalyl acetate) carry low-severity human gastrointestinal upset risks in concentrated ingestion and toxicity cautions for cats, dogs, and horses.[^ncsu_angustifolia][^pmc_13664862]

## Procedures & sources

- Site preparation, alkaline drainage, and green-wood pruning: [Establish and Prune Culinary Lavender](../procedures/establish-lavender-culinary.md)
- Pre-harvest checks, bud-stage morning cut, and drying: [Harvest, Dry, and Clean Culinary Lavender Buds](../procedures/harvest-lavender-culinary.md)
- Evidence audit, camphor chemotype comparisons, and gaps: [Culinary Lavender Research](../sources/lavender-culinary-research.md)

---

## References

[^pmc_9000678]: [Pokajewicz et al. (2022) — Lavandula angustifolia vs. L. × intermedia chemical & yield comparison (PMC9000678)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9000678/)
[^pmc_10096058]: [Pokajewicz et al. (2023) — Lavandula × intermedia morphology and camphoraceous chemistry review (PMC10096058)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10096058/)
[^pmc_13664862]: [Uçuk & Spence (2026) — Culinary suitability and cultivar/concentration effects in lavender gastronomy (PMC13664862)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13664862/)
[^rhs_lavender_guide]: [Royal Horticultural Society — Lavender Growing Guide (planting, alkaline drainage, pruning, Xylella, pests)](https://www.rhs.org.uk/plants/lavender/growing-guide)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)
[^rhs_award_lavenders]: [Royal Horticultural Society — 10 Award-Winning Lavenders (H5 L. angustifolia cultivars)](https://www.rhs.org.uk/plants/trials-awards/using-award-winning-plants/10-award-winning-lavenders)
[^rhs_angustifolia]: [Royal Horticultural Society — Lavandula angustifolia Plant Details](https://www.rhs.org.uk/plants/91398/lavandula-angustifolia/details)
[^grin_angustifolia]: [USDA GRIN-Global — Lavandula angustifolia Mill. Taxonomy (ID 21677)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=21677)
[^grin_intermedia]: [USDA GRIN-Global — Lavandula × burnatii (syn. L. × intermedia) Taxonomy (ID 405194)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=405194)
[^ncsu_lavender_prod]: [NC State Extension — Lavender History, Taxonomy, and Production](https://newcropsorganics.ces.ncsu.edu/herb/lavender-history-taxonomy-and-production/)
[^ncsu_angustifolia]: [NC State Extension Gardener Plant Toolbox — Lavandula angustifolia](https://plants.ces.ncsu.edu/plants/lavandula-angustifolia/)
[^csu_lavender]: [Colorado State University Extension — Growing Lavender in Colorado](https://extension.colostate.edu/resource/growing-lavender-in-colorado/)
[^umass_lavender]: [UMass Extension — Lavender Production in Massachusetts](https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/lavender-production-in-massachusetts)
[^illinois_lavender]: [University of Illinois Extension — Lavender](https://extension.illinois.edu/herbs/lavender)
[^purdue_herbs]: [Purdue University Extension — Growing Herbs (HO-28-W)](https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html)
