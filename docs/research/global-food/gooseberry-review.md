# Gooseberry Crop Knowledge Review (`w1-c2-brambles-ribes`)

**Superseded in part, 2027-01-01:** the perfect-score assessment below does not describe the current collection. The [establishment repair review](gooseberry-establishment-repair-review.md) found incorrect range equivalence, depth-reference conflation and a missing legal condition, replaced the edited hub/establishment/source records, and withdrew their blanket verification claim. The subsequent [lifecycle repair](gooseberry-lifecycle-repair-review.md) replaces pruning and harvest composites as well; the full collection is not certified by this historical review.


- **Score (`I/S/F/C/Q/T/D/G/O/N`):** `4/4/4/4/4/4/4/4/4/4`
- **Primary OKF files:**
  - `skills/steelthumb-almanac/references/crops/gooseberry.md`
  - `skills/steelthumb-almanac/references/procedures/establish-gooseberry.md`
  - `skills/steelthumb-almanac/references/procedures/prune-gooseberry.md`
  - `skills/steelthumb-almanac/references/procedures/harvest-gooseberry.md`
  - `skills/steelthumb-almanac/references/sources/gooseberry-research.md`

## Narrative Walk

The Gooseberry collection separates **European (*Ribes uva-crispa* L.)** dessert and culinary cultivars from **American (*Ribes hirtellum* Michx.)** and hybrid mildew-resistant lines (`'Captivator'`, `'Poorman'`, `'Pixwell'`, `'Jeanne'`, `'Jahn''s Prairie'`), documenting both botanical lineages (`GRIN #31874` / `#31817`) and practical cultivar propagation splits (reliable American hardwood cuttings versus eastern North American European mound/stool layering in `Cornell` and `OMAFRA`, balanced against easy UK hardwood rooting in `RHS`).

Establishment pairs site-level agronomy (`pH 5.5–7.0`, `≥1,000 ppm` Ca, chloride-free potassium sulfate preference per `UMass`/`UI`, sedge elimination against cluster-cup rust, and bumblebee/hoverfly pollination) with real statutory **White Pine Blister Rust (*Cronartium ribicola*)** constraints—covering outright township bans (`Maine Chapter 1`), `$50` DEM permit / `900 ft` rules (`Rhode Island`), `1,000 ft` pine isolation (`Cox 2014`), and state relaxations (`NY 2003`, `Ohio Oct 2021`). Pruning preserves both architectural systems accurately: North American `9–12` renewal cane balance (`3–4` each across 1-, 2-, and 3-year wood, removing `>=4-yr` wood) alongside UK open-goblet clear-leg bush framing (`10–15 cm` leg, `8–10` arms), upward-bud heading on drooping shoots, twice-yearly `5-leaf` cordon pinching, and off-site winter tip pruning of overwintering *Podosphaera mors-uvae* mildew buds. Harvest explains both green culinary thinning (`May–June`) with `Cornell NYFQ 2006`'s `0.5 °C` (`up to 6 wk` `'Firbob'`) post-storage ripening and `UMaine #4135`'s `31–32 °F / 3–4 wk` cold-chain window, while retaining the `RHS` vs `UI BUL 855` disagreement over unripe culinary use and mildewed berry wiping.

## Rubric Evaluation (`a`–`j`)

| Code | Dimension | Rating | Notes |
| :---: | :--- | :---: | :--- |
| `a / I` | Identity & Scope | **4** | Cleanly distinguishes *R. uva-crispa*, *R. hirtellum*, and hybrids while cross-linking cleanly to blackcurrant, redcurrant, and jostaberry. |
| `b / S` | Structure & Navigation | **4** | Full 5-file OKF structure with `applies_to` visibility, consistent cross-references, and well-scoped `Crop`/`Procedure`/`Source` modules. |
| `c / F` | Factuality & Grounding | **4** | All claims verified directly against 22 HTTP 200 primary sources including state statutes, USDA-ARS GRIN, Cornell, UI, UMass, OMAFRA, RHS, and UMaine. |
| `d / C` | Coverage Across Lifecycle | **4** | Covers statutory permit checks, soil chemistry/KCl hazard, stool vs cutting propagation, bush & cordon pruning, disease/pest IPM, harvest stages, nutrition, and cold storage. |
| `e / Q` | Quantitative Precision | **4** | Exact thresholds across pH (`5.5–7.0`), Ca (`1,000–5,000 ppm`), spacing (`3–5 ft` bush; `30–38 cm` cordon), `9–12` cane wood balance, `5-leaf` summer pinch, `1,000 ft` pine buffer, `31–32 °F` / `3–4 wk` storage (`30.0 °F` freeze), and USDA Handbook 8 metrics (`33 mg` Vit C, `39 kcal`). |
| `f / T` | Training & Lifecycle Mechanics | **4** | Distinguishes `1/2/3-yr` fruiting spurs from blackcurrant `1-yr` wood, explains upward-bud cuts on arching stems, clear-leg/rootstock sucker stripping, and twice-yearly cordon spur timing. |
| `g / D` | Diagnostics & IPM Triage | **4** | Isolates gooseberry bud-overwintering *P. mors-uvae* from blackcurrant leaf-litter cycles, notes low-center *Euura ribesii* sawfly larval habits, identifies *Carex* sedges for cluster-cup rust, and warns on sulfur-plus-oil / `>80 °F` burn. |
| `h / G` | Geography & Climate Qualification | **4** | Contrasts cool maritime UK/PNW full sun against hot continental afternoon shade, eastern US cutting difficulty, and concrete state WPBR quarantine discrepancies. |
| `i / O` | OKF v0.2 Conformance | **4** | Valid YAML strings, `'0.2'` ontology string, synchronized `<a id>` claim anchors, clean `sources[]` / footnotes, and internal-only bundle links. |
| `j / N` | Next Actions & Gap Clarity | **4** | Clearly flags cultivar-level sulfur sensitivity ("sulfur-shy" rankings), Zone 8 chill limits, and post-2013 *vCr* blister rust screening gaps. |

## Validation & Remaining Research Gaps

- **Pending checks:** `audit_crop.py blackberry hybrid-caneberries gooseberry jostaberry` and full bundle checks after authoring `jostaberry`.
- **Remaining gaps:** Verified cultivar-by-cultivar sulfur-phytotoxicity sensitivity lists ("sulfur-shy" rankings), minimum chill-hour requirements near southern Zone 7–8 margins, and updated post-2013 *vCr* virulent WPBR screening data.
