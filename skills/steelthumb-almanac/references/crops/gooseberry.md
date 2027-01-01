---
type: Crop
title: 'Gooseberry (Ribes uva-crispa and Ribes hirtellum)'
description: 'Cultivation hub for European (Ribes uva-crispa), American (Ribes hirtellum), and hybrid gooseberries: WPBR regional permit and buffer rules, open-goblet versus spur-cordon pruning, American powdery mildew triage, sawfly scouting, and green culinary versus ripe dessert picking.'
status: draft
sources:
- id: grin_uva_crispa
  title: 'USDA ARS GRIN-Global — Ribes uva-crispa L. (European gooseberry)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=31874
- id: grin_hirtellum
  title: 'USDA ARS GRIN-Global — Ribes hirtellum Michx. (American gooseberry)'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=31817
- id: ui_bul855
  title: 'University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West'
  resource: https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf
- id: omafra_22_033
  title: 'OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens'
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: umn_ribes
  title: 'University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden'
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden
- id: csu_7005
  title: 'Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries'
  resource: https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/
- id: osu_anr0162
  title: 'Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio'
  resource: https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio
- id: umass_diseases
  title: 'UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases'
  resource: https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases
- id: cornell_fq06
  title: 'Cornell Fruit Quarterly (2006) — Commercial Gooseberry Production in New York'
  resource: https://bpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/0/7265/files/2016/12/GooseberriesFQ06-16yk9at.pdf
- id: cornell_wpbr
  title: 'Cornell Berries IPM — White Pine Blister Rust'
  resource: https://blogs.cornell.edu/berries/ipm/pest-alerts/white-pine-blister-rust/
- id: cornell_cox_2014
  title: 'Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management'
  resource: http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf
- id: maine_wpbr
  title: 'Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)'
  resource: https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm
- id: ri_wpbr
  title: 'Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)'
  resource: https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf
- id: rhs_gooseberry_grow
  title: 'Royal Horticultural Society (RHS) — How to Grow Gooseberries'
  resource: https://www.rhs.org.uk/fruit/gooseberries/grow-your-own
- id: rhs_gooseberry_prune
  title: 'Royal Horticultural Society (RHS) — Gooseberries: Pruning and Training'
  resource: https://www.rhs.org.uk/fruit/gooseberries/gooseberry-pruning-and-training
- id: rhs_gooseberry_mildew
  title: 'Royal Horticultural Society (RHS) — Gooseberry Mildew (Podosphaera mors-uvae)'
  resource: https://www.rhs.org.uk/disease/gooseberry-mildew
- id: rhs_gooseberry_sawfly
  title: 'Royal Horticultural Society (RHS) — Gooseberry Sawfly: Identification and Control'
  resource: https://www.rhs.org.uk/biodiversity/gooseberry-sawfly
- id: umaine_4135
  title: 'University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables'
  resource: https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: gsb-species-split
    kind: descriptive
    statement: 'Cultivated gooseberries divide into large-fruited European types (Ribes uva-crispa L.), smaller mildew-resistant American types (Ribes hirtellum Michx.), and interspecific hybrids combining European berry size with American fungal tolerance.'
    evidence:
    - source_id: grin_uva_crispa
      relation: supports
      locator: 'European gooseberry accepted binomial Ribes uva-crispa L.'
    - source_id: grin_hirtellum
      relation: supports
      locator: 'American gooseberry accepted taxon Ribes hirtellum Michx.'
    - source_id: ui_bul855
      relation: supports
      locator: 'Tables 5 and 6 separating American and European cultivar groups'
    - source_id: omafra_22_033
      relation: supports
      locator: 'Size, hardiness, and mildew resistance trade-off between European and American cultivars'
  - id: gsb-wpbr-quarantine
    kind: recommendation
    statement: 'Verify state, provincial, and township White Pine Blister Rust (Cronartium ribicola) regulations before ordering or planting Ribes species, and keep at least 1,000 ft isolation from valuable five-needle white pines where permitted.'
    quantity:
      property: white-pine-buffer-distance
      unit: ft
      min: 900
      max: 1000
    applicability:
      conditions: 'North American districts permitting Ribes near Pinus strobus (some states/townships ban all Ribes outright)'
    evidence:
    - source_id: maine_wpbr
      relation: supports
      locator: 'Maine Ch. 1 complete Ribes quarantine in listed southern and central counties/towns'
    - source_id: ri_wpbr
      relation: supports
      locator: 'Rhode Island control towns, $50 permit, and 900 ft rule from >=1 acre five-needle pines'
    - source_id: cornell_cox_2014
      relation: supports
      locator: '1,000 ft pine buffer and emergence of Cr-resistance-breaking races'
    - source_id: osu_anr0162
      relation: qualifies
      locator: 'Ohio repealed OAC 901:5-43-01 Ribes restrictions in October 2021'
  - id: gsb-mildew-biocycle
    kind: descriptive
    statement: 'American gooseberry powdery mildew (Podosphaera mors-uvae) overwinters inside gooseberry buds and shoot tips (unlike blackcurrant, where spring infection arises primarily from fallen leaves), turning young white mycelium into brown felt that cracks berries and stunts tips.'
    evidence:
    - source_id: rhs_gooseberry_mildew
      relation: supports
      locator: 'Bud/shoot tip overwintering biology in gooseberry vs fallen-leaf overwintering in blackcurrant'
    - source_id: umass_diseases
      relation: supports
      locator: 'Early spring tip pruning and brown felty berry cracking'
    - source_id: ui_bul855
      relation: supports
      locator: 'Relative mildew susceptibility ranking placing European gooseberry highest'
  - id: gsb-harvest-dual-window
    kind: descriptive
    statement: 'Gooseberries offer both an unripe green culinary thinning stage (for pies, tarts, and 3 to 6 week cold storage near 31 to 33 F before ripening) and a late-summer sweet dessert picking when berries soften and color fully.'
    quantity:
      property: cold-storage-duration
      unit: wk
      min: 3
      max: 4
    applicability:
      conditions: 'Commercial fresh storage standard at 31 to 32 F and 90 to 95% RH (UMaine #4135); green-mature ''Firbob'' held at 0.5 C stored up to 6 weeks in Cornell trials'
    evidence:
    - source_id: rhs_gooseberry_grow
      relation: supports
      locator: 'Two-pass June green thinning and July–August soft dessert harvest'
    - source_id: cornell_fq06
      relation: supports
      locator: 'Green-mature storage at 0.5 C (up to 6 weeks on ''Firbob'') with normal ripening after warming'
    - source_id: ui_bul855
      relation: qualifies
      locator: 'Three-picking harvest warning that raw unripe berries are sour/unpalatable without cooking'
    - source_id: umaine_4135
      relation: supports
      locator: '31 to 32 F, 90 to 95% RH, 3 to 4 week storage life and 30.0 F freezing point'
---

# Gooseberry (*Ribes uva-crispa* & *Ribes hirtellum*)

For delayed delivery-to-planting, see [Ontario dormant bare-root holding](../procedures/hold-dormant-currant-gooseberry-stock.md); permanent establishment remains separately scoped.

## At a Glance & Quick Reference

<a id="gsb-species-split"></a>Cultivated gooseberries span two distinct botanical lineages plus modern hybrids: **European gooseberries (*Ribes uva-crispa* L.)**, celebrated in the UK for large, intensely aromatic red, yellow, green, or white dessert berries (`5–10+ g` / up to `1 oz`), and **American gooseberries (*Ribes hirtellum* Michx.)** alongside **European × American hybrids** (`'Captivator'`, `'Poorman'`, `'Pixwell'`, `'Hinnomaki Red'`, `'Jeanne'`, `'Jahn''s Prairie'`), prized across continental North America for strong hardiness (`Zones 3–8`) and tolerance of American powdery mildew[^grin_uva_crispa][^grin_hirtellum][^ui_bul855][^omafra_22_033][^cornell_fq06]. Unlike [blackcurrants](./blackcurrant.md) (`1-yr` wood cropping, unspined), gooseberries carry sharp nodal spines (`though a few selections such as 'Captivator' and 'Stanbridge' have reduced/sparse spines`), bear on `1-yr` shoots plus spurs on `2- and 3-yr` wood, and tolerate tighter open-goblet or espalier cordon training than vigorous [jostaberries](./jostaberry.md)[^ui_bul855][^rhs_gooseberry_prune][^omafra_22_033].

<a id="gsb-wpbr-quarantine"></a>**White Pine Blister Rust Legal Check:** Every cultivated *Ribes* is an alternate host for **white pine blister rust (*Cronartium ribicola*)**, capable of damaging five-needle pines such as eastern white pine (*Pinus strobus*)[^cornell_wpbr][^cornell_cox_2014]. Regional legality varies sharply—some jurisdictions lifted old bans (`New York 2003`; `Ohio rescinded OAC 901:5-43-01 Oct 2021`), whereas **Maine Chapter 1** still prohibits *all* *Ribes* inside listed southern/central townships and **Rhode Island (`250-RICR-40-10-2`)** bars all *Ribes* in designated control towns while requiring a **`$50` DEM permit and `900 ft` distance from `≥1 acre` white pine stands** elsewhere (`1,000 ft` buffer baseline recommended even where permitted)[^maine_wpbr][^ri_wpbr][^osu_anr0162][^cornell_cox_2014].

| Dimension | Practical Gooseberry Guidance | Key Disagreements & Limits |
| :--- | :--- | :--- |
| **Material & Propagation** | European (`'Invicta'`, `'Careless'`, `'Greenfinch'`), American/hybrid (`'Captivator'`, `'Poorman'`, `'Pixwell'`, `'Hinnomaki Red'`, `'Jeanne'`). American lines root from hardwood cuttings; European types need **stool/mound layering** in eastern US/Canada. | `RHS` roots UK hardwood cuttings easily (`30 cm`); `Cornell` & `OMAFRA` report poor NY/ON European hardwood rooting (`stooling preferred`). |
| **Site, Soil & pH** | Cool moist well-drained loam/clay loam (`pH 5.5–7.0`, `≥1,000 ppm Ca`); full sun in cool PNW/UK/MN vs **morning sun + light afternoon shade** in hot summers (`CSU`). **Avoid muriate of potash (`KCl`)**; potassium sulfate prevents leaf scorch. | Standing winter wet causes root decline; too much N (`poultry manure`) triggers soft mildew-prone shoots (`RHS`, `UMass`). |
| **Spacing & Support** | Bushes `3–5 ft` (`1.2–1.5 m`) in-row × `8–10 ft` rows on `10–15 cm` (`4–6 in`) clear leg; upright cordons `30–38 cm` (`1–1.25 ft`, `0.5 m` Cornell) against `2–3` horizontal wires (`60 & 120 cm`). Container `≥40 cm` (`John Innes No.3`). | Do not bury graft union on standard trunks (`R. aureum` understock sucks); strip low canes touching soil (`tip-rooting`). |
| **Pruning & Training** | Open-goblet bush (`8–10` main branches OR `9–12` renewal canes `3–4` each `1/2/3-yr`, cut `≥4-yr` wood); cut above **upward buds on drooping stems**. Cordons pruned **twice/yr** (winter spurs + June–July `5-leaf` pinch). | Wait until spring if `Podosphaera` twig blighting occurs, or tip-prune white/brown mildewed shoots off-site (`RHS`, `UMass`). |
| **Diagnostics & IPM** | **Powdery mildew** (white dust -> brown crust cracking fruit, overwinters inside buds/twigs); **Sawfly** (*Euura ribesii* green black-spotted larvae start hidden low in center); **Sedge cluster-cup rust**; **Anthracnose** yr 1–3 winter-kill risk. | Lightly mildewed berries **can be wiped and eaten safely** though turn brown cooked (`RHS`), vs heavily cracked bitter fruit (`UI`). **Never mix sulfur + oil or spray sulfur `>80 °F`** (`UMass`, `UI`). |
| **Harvest & Storage** | **Green culinary pick** (every 2nd berry in May–June, or 3 passes) OR **soft translucent ripe** dessert pick (July–Aug). Chill unwashed `31–32 °F, 90–95% RH` (`3–4 wk`; `'Firbob'` green up to `6 wk` at `0.5 °C`, freeze pt `30.0 °F`). | Wear leather gloves against thorns; remove **stems & tails** (`top-and-tail`) before cooking. Mechanical harvesting punctures thorny berries (`UI BUL 855`). |

## Linked Knowledge Modules

- [Establish gooseberry](../procedures/establish-gooseberry.md) — legal WPBR permit checks, five-needle pine and sedge isolation, propagation method by species, `pH 5.5–7.0` / `≥1,000 ppm` Ca nutrition, potassium sulfate preference, and bush vs cordon spacing.
- [Prune gooseberry](../procedures/prune-gooseberry.md) — open-goblet clear-leg framework, North American `9–12` renewal cane balance (`1/2/3-yr`), upward vs outward bud cuts for drooping cultivars, twice-yearly `5-leaf` summer spur pruning, and mildew shoot tip removal.
- [Harvest gooseberry](../procedures/harvest-gooseberry.md) — green culinary thinning vs three-pass ripe harvest, `'Firbob'`/`0.5 °C` post-storage ripening physiology, `31–32 °F` / `90–95% RH` cold storage, USDA Handbook 8 nutrients, and ergonomic spine care.
- [Gooseberry research sources](../sources/gooseberry-research.md) — full audit of twenty-three HTTP 200 primary sources across taxonomy, WPBR quarantine statutes, UK RHS, Cornell, OMAFRA, and US university extensions.

## Diagnostic Triage Highlights

- <a id="gsb-mildew-biocycle"></a>**Powdery white dust turning into tough purple-brown felt on shoot tips and berries:** **American gooseberry powdery mildew (*Podosphaera mors-uvae*)**, which—unlike [blackcurrant](./blackcurrant.md) overwintering on fallen leaves—overwinters **directly inside gooseberry buds and terminal twigs**[^rhs_gooseberry_mildew][^umass_diseases]. Tip-prune distorted white/brown shoot ends cleanly off-site (burn or landfill), avoid heavy manure nitrogen surges, maximize bush openness, and respect spray warnings (**do not apply sulfur above `80 °F` or within restricted oil intervals due to severe foliage burn**)[^rhs_gooseberry_mildew][^umass_diseases][^ui_bul855]. Note mild fungal spots rub off for kitchen use though fruit turns brown cooked (`RHS`), whereas deeply cracked scabby fruit should be culled (`UI`)[^rhs_gooseberry_mildew][^ui_bul855].
- **Rapid upward skeletonization starting inside the lower center of the bush (`April–September`):** check the undersides of lower interior leaves for pale green black-spotted larvae (`up to 20 mm`) of **common gooseberry sawfly (*Euura ribesii*)** or tiny *Pristiphora* larvae before defoliation clears upper branches (`up to 3–4 generations/season`; handpick early nests or encourage ground beetles/birds)[^rhs_gooseberry_sawfly][^ui_bul855].
- **Bright orange-yellow swollen pustule cups on leaves in spring *plus* wild sedges nearby:** **cluster-cup rust**, whose alternate hosts are **sedges (*Carex* spp.)** rather than pines (`clear sedges around the garden edge` — distinct from late-summer blister rust undersides!)[^ui_bul855].
- **Premature brown-spotted midsummer leaf drop in Years 1–3 triggering late-summer regrowth and winter cane death:** **anthracnose (*Drepanopeziza ribis*)**, especially damaging to newly established young gooseberries whose secondary leaf flush fails to harden before hard freezes (`rake & destroy/bury fallen leaves`)[^cornell_fq06][^umass_diseases].
- <a id="gsb-harvest-dual-window"></a>**Choice between hard green culinary thinning vs soft dessert picking:** match harvest stage to recipe—pick alternating green berries early (`May–June`) to double remaining dessert berry size (`RHS`), or run three passes over `4–6 weeks` (`UI BUL 855`), remembering green-mature fruit cold-stored at `31–33 °F` (`3–4 wk`, up to `6 wk` `'Firbob'`) continues ripening normally upon warming[^rhs_gooseberry_grow][^cornell_fq06][^ui_bul855][^umaine_4135].

## Evidence Gaps & Research Notes

Direct field-trial comparisons quantifying differential sulfur phytotoxicity ("sulfur-shy" cultivar lists) among European vs. American hybrids, cultivar-specific chill-hour thresholds below Zone 7, and updated post-2013 *vCr* virulent blister rust susceptibility rankings across North American nurseries remain incomplete.

[^grin_uva_crispa]: [USDA ARS GRIN-Global — Ribes uva-crispa L. (European gooseberry)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=31874).
[^grin_hirtellum]: [USDA ARS GRIN-Global — Ribes hirtellum Michx. (American gooseberry)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=31817).
[^ui_bul855]: [University of Idaho Extension (BUL 855) — Growing Currants, Gooseberries, and Jostaberries in the Inland Northwest and Intermountain West](https://agresearch.montana.edu/warc/documents_ADA_accessible/cold_hardy_fruits/Uof%20Idaho-%20growing%20currants%20gooseberries%20jostaberries.pdf).
[^omafra_22_033]: [OMAFRA (Publication 22-033) — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^umn_ribes]: [University of Minnesota Extension — Growing Currants and Gooseberries in the Home Garden](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-currants-and-gooseberries-in-the-home-garden).
[^csu_7005]: [Colorado State University Extension (Fact Sheet 7.005) — Currants, Gooseberries and Jostaberries](https://extension.colostate.edu/resource/currants-gooseberries-and-jostaberries/).
[^osu_anr0162]: [Ohio State University CFAES (ANR-0162) — Growing Currants, Gooseberries, and Jostaberries in Ohio](https://cfaes.osu.edu/fact-sheet/growing-currants-gooseberries-and-jostaberries-ohio).
[^umass_diseases]: [UMass Extension New England Small Fruit Management Guide — Currants & Gooseberries: Diseases](https://www.umass.edu/agriculture-food-environment/fruit/ne-small-fruit-management-guide/currants-gooseberries/pest-management/diseases).
[^cornell_fq06]: [Cornell Fruit Quarterly (2006) — Commercial Gooseberry Production in New York](https://bpb-us-e1.wpmucdn.com/blogs.cornell.edu/dist/0/7265/files/2016/12/GooseberriesFQ06-16yk9at.pdf).
[^cornell_wpbr]: [Cornell Berries IPM — White Pine Blister Rust](https://blogs.cornell.edu/berries/ipm/pest-alerts/white-pine-blister-rust/).
[^cornell_cox_2014]: [Cornell Fruit Expo (Cox 2014) — White Pine Blister Rust and Ribes Management](http://www.hort.cornell.edu/expo/proceedings/2014/Berries/Currant%20Production%20Cox.pdf).
[^maine_wpbr]: [Maine DACF — White Pine Blister Rust Quarantine Rule (Chapter 1)](https://www.maine.gov/dacf/mfs/forest_health/diseases/white_pine_blister_rust_rule.htm).
[^ri_wpbr]: [Rhode Island DEM — White Pine Blister Rust Regulations (250-RICR-40-10-2)](https://dem.ri.gov/sites/g/files/xkgbur861/files/pubs/regs/regs/agric/pinebls2.pdf).
[^rhs_gooseberry_grow]: [Royal Horticultural Society (RHS) — How to Grow Gooseberries](https://www.rhs.org.uk/fruit/gooseberries/grow-your-own).
[^rhs_gooseberry_prune]: [Royal Horticultural Society (RHS) — Gooseberries: Pruning and Training](https://www.rhs.org.uk/fruit/gooseberries/gooseberry-pruning-and-training).
[^rhs_gooseberry_mildew]: [Royal Horticultural Society (RHS) — Gooseberry Mildew (Podosphaera mors-uvae)](https://www.rhs.org.uk/disease/gooseberry-mildew).
[^rhs_gooseberry_sawfly]: [Royal Horticultural Society (RHS) — Gooseberry Sawfly: Identification and Control](https://www.rhs.org.uk/biodiversity/gooseberry-sawfly).
[^umaine_4135]: [University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf).
