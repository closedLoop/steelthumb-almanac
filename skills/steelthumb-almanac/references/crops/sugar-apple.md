---
type: Crop
title: Sugar Apple
description: 'Semi-deciduous dry-tolerant tropical Annona fruit tree (Annona squamosa L., sweetsop) grown for separable sweet creamy carpels; thrives on well-drained hot sites with humid bloom, strict spring-only pruning, and carpel-gap maturity harvest before tree splitting.'
status: draft
sources:
  - id: grin-squamosa
    title: 'GRIN-Global Taxonomy: Annona squamosa L. (Taxon 3503)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3503
  - id: ifas-hs38
    title: 'UF/IFAS Extension EDIS HS38: Sugar Apple Growing in the Florida Home Landscape (2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116065/114248
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: morton-sugar
    title: 'Purdue NewCROP: Sugar Apple (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/sugar_apple.html
  - id: pmc-squamosa-div
    title: 'In-situ Characterization of Wild Annona squamosa L. Genotypes (PMC13247051)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/
  - id: pmc-squamocin
    title: 'Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds (PMC13466299)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/
  - id: pmc-cap-dose
    title: 'Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism (PMC10092620)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: sugar-apple-climate-drainage
      kind: descriptive
      statement: Sugar apple (Annona squamosa L.) is a small (4.6 to 6.1 m) semi-deciduous tropical tree best adapted to 23 to 34 °C (73 to 94 °F) with >=70% RH during bloom; it tolerates seasonal dry spells far better than soursop or cherimoya but dies within 7 to 10 days of soil flooding and is killed by freezing below -1 to 0 °C (young) or -2.2 to -3.3 °C (mature).
      applicability:
        conditions: Frost-free warm tropical and dry-winter subtropical soils with free drainage.
      quantity:
        property: optimum-growing-temperature
        unit: °C
        min: 23.0
        max: 34.0
      evidence:
        - source_id: grin-squamosa
          relation: supports
          locator: Accepted species Annona squamosa L. and warm-American native distribution
        - source_id: ifas-hs38
          relation: supports
          locator: p. 1-2 tree height 15-20 ft, optimum 73-94 °F (23-34 °C), >=70% RH, 7-10 day flood lethality, freeze bounds
        - source_id: ifas-hs1499
          relation: qualifies
          locator: Table 1 gives narrower 75-86 °F optimum and 28-29 °F mature freeze damage range alongside flood/salt intolerance
    - id: sugar-apple-protogyny-conflict
      kind: descriptive
      statement: 'Although Florida extension fact sheet HS38 refers to sugar apple dichogamy in passing text as "protandry," its own flowering table and Florida Annonaceae entomology confirms female stigmas are receptive first on Day 1 before anthers shed pollen on Day 2 morning/evening (protogynous dichogamy), so dry air (<70% RH) or scarce nitidulid beetles limits natural fruit set to 0-3% without morning brush pollination.'
      applicability:
        conditions: Spring to summer flowering flushes in arid climates or urban yards low in sap beetles.
      evidence:
        - source_id: ifas-hs38
          relation: qualifies
          locator: p. 6 text mislabels protandry while Table 4 documents Day 1 Female receptive -> Day 2 Male pollen shedding
        - source_id: ifas-eny834
          relation: supports
          locator: p. 1 Annonaceae flowers advance from female to male phase; beetle visits govern fruit set
        - source_id: ifas-garden-annona
          relation: supports
          locator: Notes cultivars such as LeahReese require hand pollination for reliable cropping
    - id: sugar-apple-maturity-split
      kind: recommendation
      statement: Harvest sugar apple only after the creamy-white or yellowish interspaces (bright pink on purple-red selections) swell and become visible between separating carpel tubercles while the fruit remains firm; picking solid dark-green fruit turns the rind black and hard, whereas leaving ripe fruit on the tree invites splitting and crumble.
      applicability:
        conditions: Field maturity monitoring from summer through late autumn.
      evidence:
        - source_id: ifas-hs38
          relation: supports
          locator: p. 7 green vs purple-red carpel interspace color cues and failure of immature fruit to ripen
        - source_id: morton-sugar
          relation: supports
          locator: Harvesting section warning against premature blackening/hardening vs on-tree splitting
    - id: sugar-apple-seed-toxicity
      kind: recommendation
      statement: Keep intact glossy brown-black seeds completely uncrushed and discard them cleanly when serving sweetsop pulp, avoiding eye contact with seed residue and avoiding Annona squamosa leaf infusions or seed powders, because the seeds concentrate nanomolar-potent neurotoxic and teratogenic acetogenins led by squamocin (LC50 = 75 nM) as well as irritating alkaloids.
      applicability:
        conditions: Culinary deseeded serving, juice straining, and medicinal/herbal safety precautions.
      evidence:
        - source_id: pmc-squamocin
          relation: supports
          locator: Toxicity-guided isolation identifies squamocin as principal toxicant in A. squamosa seeds (LC50 75 nM, neurotoxicity 20-40 nM)
        - source_id: morton-sugar
          relation: supports
          locator: Toxicity section noting seed sap causes severe eye inflammation/blindness and abortifacient/insecticidal alkaloids
        - source_id: pmc-cap-dose
          relation: supports
          locator: Cohort reporting 75% fruit and 27.2% infusion exposure in Caribbean degenerative parkinsonism series
---

# Sugar Apple (*Annona squamosa*)

Sugar apple (*Annona squamosa* L., also called sweetsop or *saramuyo*)[^grin-squamosa][^ifas-hs38] is a compact, semi-deciduous tropical tree prized across dry-winter lowlands and warm coastal gardens for sweet, snow-white custard-like segments that part cleanly around each glossy dark seed at ripeness[^ifas-hs38][^morton-sugar]. Within the edible *Annona* guild, sugar apple bridges strictly humid-evergreen [soursop](soursop.md) and cool-highland [cherimoya](cherimoya.md): it tolerates seasonal drought, sandy soils, and oolitic limestone better than its wet-tropical cousins, yet dies rapidly if waterlogged for a week and demands warm sunny summers (23–34 °C) with humid bloom (>70% RH)[^ifas-hs38][^ifas-hs1499][^morton-sugar].

<a id="sugar-apple-climate-drainage"></a>
## Quick Reference & Diagnostic Summary

| Aspect | Practical Standard |
| --- | --- |
| **Material** | Seedlings grow fairly uniform (`~30 d` germ; viability 3–4 yr dried), though cleft/veneer grafts lock superior clones like `'Lessard Thai'` (green, `227–454 g`), `'Kampong Mauve'` / `'Purple'` (purplish-red, `136–398 g`), `'LeahReese'`, and Egyptian `'Abd El Razik'`[^ifas-hs38][^ifas-garden-annona][^morton-sugar]; skip `'Cuban/Brazilian Seedless'` (splits poorly, low quality)[^ifas-hs38]. |
| **Site / Soil / pH** | Full sun, wind-sheltered warm pocket; well-drained sand, rocky loam, or porous limestone; tolerates moderately poor droughty soils (`12.6–29.4 °Brix` wild plasticity)[^ifas-hs38][^pmc-squamosa-div]. **Zero tolerance for flooding** (7–10 d kills trees) or saline irrigation[^ifas-hs38][^ifas-hs1499]. |
| **Planting & Spacing** | Space 4.6–6.1 m (15–20 ft) standard in full sun, or 3.0 × 3.0 m (10 × 10 ft) in arid climates to trap canopy humidity[^ifas-hs38][^morton-sugar]. Plant level on sandy ground or build a 0.6–0.9 m high drainage mound over shallow water tables; leave 15 cm mulch-free collar ring[^ifas-hs38]. |
| **Pollination & Pruning** | <a id="sugar-apple-protogyny-conflict"></a>**Protogynous dichogamy:** Day 1 stigma receptive before Day 2 pollen shed (correcting the word "protandry" used in UF/IFAS HS38 text despite its own Day 1-female Table 4)[^ifas-hs38][^ifas-eny834]. Natural set sits near 0–3% without nitidulid sap beetles (*Carpophilus* spp.); morning hand-brush pollination (sunrise–11 AM) pushes set toward 50%[^ifas-hs38]. **Prune ONLY in early spring when sap flows (March), NEVER while dormant/autumn**, cutting back 1/3–1/2 prior shoots to hold 2.4–3.7 m height[^ifas-hs38][^morton-sugar]. |
| **Diagnostics & Pests** | Check young `1.5–5.5 cm` fruits for tiny dark sap-oozing pinpricks and later 2 mm black exit holes of *Annona* seed borer (*Bephratelloides cubensis*) leading to dry black fruit mummies[^ifas-hs38][^ifas-eny834]; manage plumose scale (*Morganella longispina*) in stem crotches, pink mealybug + ant honeydew, and hard pre-split drought checking followed by heavy rain cracking[^ifas-hs38][^morton-sugar]. |
| **Harvest & Storage** | <a id="sugar-apple-maturity-split"></a>Clip with stem stub **only once separating carpels widen to show creamy-white/yellow seams (or bright pink between purple lobes)**[^ifas-hs38][^morton-sugar]. Too early -> stays rock-hard and turns black; too late -> splits apart on the tree[^morton-sugar]. Ripen warm until yielding gently, then refrigerate ripe fruit only 2–4 days; **avoid chilling unripe fruit <=4 °C** (black skin injury)[^ifas-hs38][^morton-sugar]. |
| **Safety & Toxins** | <a id="sugar-apple-seed-toxicity"></a>**Discard bitter dark seeds whole**—never blend or crack them—and shield eyes from crushed seed sap[^morton-sugar]. Seeds concentrate nanomolar neurotoxic/teratogenic **squamocin** (`LC50 = 75 nM`, motor/neurological defects at `20–40 nM`) plus annonacin and aporphine alkaloids; avoid herbal leaf/seed teas[^pmc-squamocin][^pmc-cap-dose][^ifas-garden-annona]. |
| **Linked Bundle Docs** | [Establish Sugar Apple](../procedures/establish-sugar-apple.md) • [Pollinate, Prune & Diagnose Sugar Apple](../procedures/pollinate-sugar-apple.md) • [Harvest, Ripen & Handle Sugar Apple Safely](../procedures/harvest-sugar-apple.md) • [Sugar Apple Research Ledger](../sources/sugar-apple-research.md) |

## Footnotes

[^grin-squamosa]: USDA-ARS GRIN-Global Taxonomy, *Annona squamosa* L. (Taxon 3503), [GRIN](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3503).
[^ifas-hs38]: Crane, J. H., Balerdi, C. F., & Maguire, I. (2005), *Sugar Apple Growing in the Florida Home Landscape (HS38)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116065/114248).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^morton-sugar]: Morton, J. F. (1987), *Sugar Apple — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/sugar_apple.html).
[^pmc-squamosa-div]: Rajpoot, S. K., et al. (2026), *In-situ characterization of wild Annona squamosa L. genotypes reveals rich genetic diversity and elite selections*, Scientific Reports via PMC, [PMC13247051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/).
[^pmc-squamocin]: Qi, C., et al. (2026), *Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds*, via PMC, [PMC13466299](https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders via PMC, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
