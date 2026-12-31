---
type: Source
title: 'Research Notes and Source Synthesis: Basil Microgreens'
description: Scoped home-tray evidence, cultivar trial observations and unresolved basil microgreen system
  and storage questions.
status: draft
sources:
- id: vt_basil_mucilage
  title: The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks
  resource: https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: uconn_downy_mildew
  title: Downy Mildew on Basil in the Greenhouse (EXT034) — UConn Extension
  resource: https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/
- id: ncsu_fusarium_basil
  title: Fusarium Wilt of Basil — NC State Extension Growing Small Farms
  resource: https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/
- id: rutgers_fs1283
  title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension
    (FS1283)'
  resource: https://extension.rutgers.edu/fs1283
- id: larsen-blue-2022
  title: Lack of Blue Light Regulation of Antioxidants and Chilling Tolerance in Basil (Larsen et al.,
    2022)
  resource: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.852654/full
- id: larsen-far-red-2023
  title: Far-red light during cultivation improves postharvest chilling tolerance in basil (Larsen et
    al., 2023)
  resource: https://www.sciencedirect.com/science/article/pii/S0925521422004008?via%3Dihub=
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — UMD (updated May 8, 2026)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: sdsu_microgreens
  title: Growing Microgreens at Home — SDSU (updated October 17, 2022)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: li-mats-2024
  title: Hydroponic Fiber Mats Altered Shoot Growth and Mineral Nutrient Composition of Five Herbal Microgreens
    — Li, Arthur, Bi and White (2024)
  resource: https://www.mdpi.com/2311-7524/10/12/1298
- id: fayezizadeh-floating-2023
  title: Biochemical Compounds, Antioxidant Capacity, Leaf Color Profile and Yield of Basil (Ocimum sp.)
    Microgreens in Floating System — Fayezizadeh et al. (2023)
  resource: https://www.mdpi.com/2223-7747/12/14/2652
- id: simonaviciute-2026
  title: Modulation of Phytochemical Composition and Antioxidant Capacity in Basil Microgreens by Light
    Intensity and Nutrient Solution — Simonavičiūtė et al. (2026)
  resource: https://www.mdpi.com/2223-7747/15/4/545
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: basil-seeding-density-divergence
    kind: descriptive
    statement: Johnny’s 2017 trial reports distinct rounded sowing, yield and maturity averages for Italian
      Large Leaf, Red Rubin and Dark Opal; they are not a controlled color-group comparison.
    evidence:
    - source_id: johnny_yield_trial
      relation: supports
      locator: Page 1 basil rows and rounding note; page 2 trial methods and maturity limitations
    applicability:
      conditions: At least three sowings per variety over mid-August to late October 2017; seed spread
        by eye, outliers excluded, first true-leaf harvest. Not a guaranteed home yield or optimum density.
  - id: fiber-mat-study-scope
    kind: descriptive
    statement: Li et al. studied basil labeled “opal” on four fiber mats; their pooled fertigation effect
      is not a basil-specific dose optimum.
    applicability:
      conditions: Mississippi greenhouse, two 2021 experiments; not a validated home recipe or comparison
        with peat.
    evidence:
    - source_id: li-mats-2024
      relation: supports
      locator: Sections 2.1–2.4, 3.3 and 4.1; Tables 2–3
  - id: floating-study-scope
    kind: descriptive
    statement: Fayezizadeh et al. compared basil accessions in floating culture; nutrient concentration
      was a cultivation condition, not an optimized experimental factor.
    applicability:
      conditions: Mixed Ocimum cultivars/genotypes; second-leaf-stage context. Do not transfer all accessions
        to Ocimum basilicum or equate with first-leaf home harvest.
    evidence:
    - source_id: fayezizadeh-floating-2023
      relation: supports
      locator: Sections 3 (yield discussion) and 4.1, Plant Materials and Cultivation System
  - id: fulvio-ebb-flow-scope
    kind: descriptive
    statement: The Fulvio rockwool experiment compares light–nutrient treatments; it does not establish
      an optimized cultivation regime.
    applicability:
      conditions: Single cultivar, fixed photoperiod with varying PPFD and DLI; reported harvest age is
        not a universal readiness cue.
    evidence:
    - source_id: simonaviciute-2026
      relation: supports
      locator: Sections 4.1–4.2 and 5; Table 5
---
This dossier records reviewed passages and remaining evidence gaps for [Basil Microgreens](../crops/basil-microgreens.md) (*Ocimum basilicum* L., microgreen stage).

## Home-route evidence

The [establishment task](../procedures/establish-basil-microgreens.md) combines UMD's short-cycle soilless-mix care with IFAS small-seed sowing/light covering and USU's basil no-presoak instruction. These are scoped extension recommendations, not a tested integrated recipe. UMD advises no added fertilizer; SDSU instead describes feeding and a later three-to-four-true-leaf endpoint. The selected first-leaf home route does not merge those nutrient schedules. Inert mats and longer-grown basil need separate assessment.[^umd_microgreens][^sdsu_microgreens][^ufl_microgreens][^usu_microgreens]

<a id="basil-seeding-density-divergence"></a>
## Cultivar trial observations

Johnny's 2017 trial reports these rounded averages per 1020 tray:[^johnny_yield_trial]

| Cultivar / trial part number | Seed (g) | Cut yield (oz) | Maturity (days) |
| --- | --- | --- | --- |
| Italian Large Leaf / 944M | 6.5 | 7.5 | 19 |
| Red Rubin OG / 924MG | 6 | 5.5 | 25.5 |
| Dark Opal / 902M | 5 | 6 | 25.5 |

The study sowed each variety at least three times over mid-August–late October, spread seed by eye, excluded obvious outliers and harvested at first true leaf. Values are rounded to half units. Weather varied; no cultivar-by-date raw data or uncertainty intervals are supplied here. These observations neither identify a universal color effect nor validate one density, yield or co-sowing offset for other conditions.[^johnny_yield_trial]

USU's separate general-guidance basil row lists 28 g/1020 tray, no presoak, 4–7 days covered and an estimated 12–16 days to harvest.[^usu_microgreens] It is not a matched comparison against Johnny's trial. Its general temperature guidance does not identify a root-zone probe location, and its inspected page gives no 200 mL/day irrigation rule. The maintained home route uses a visible emergence cue rather than combining blackout schedules.

<a id="basil-postharvest-chilling-exception"></a>
## Remaining evidence gaps

Penn State's original growing page was inaccessible in this pass; its earlier yield and nutrient attributions are withheld pending inspection. Current supplier product pages and the production tech sheet were not rechecked. The dossier does not infer optimal aroma from lower density. See the [storage boundary](#storage-scope), [mucilage boundary](#mucilage-scope) and [seed-treatment comparison](#seed-treatment-scope). Microgreen composition and recirculating-system settings require their own evidence.

[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^uconn_downy_mildew]: [UConn Extension: Downy Mildew on Basil in the Greenhouse (EXT034)](https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/)
[^ncsu_fusarium_basil]: [NC State Extension: Fusarium Wilt of Basil](https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/)
[^rutgers_fs1283]: [Rutgers Cooperative Extension FS1283: Basil Postharvest Handling and Food Safety](https://extension.rutgers.edu/fs1283)

<a id="storage-scope"></a>
## Storage source scope, reviewed 2026-12-31

Opened Rutgers FS1283's harvest and storage sections. Its material includes fresh-market leaves, stems and whole plants; it supplies no identified basil-microgreen storage trial. The [harvest task](../procedures/harvest-basil-microgreens.md#chilling-safe-storage-54-55f) therefore does not adopt its herb temperature as a microgreen optimum. Earlier catalog-wide confidence language does not establish that transfer.

The e-GRO PDF was inaccessible in this pass. Its earlier chilling and afternoon-harvest assertions have not been freshly verified. Next evidence must identify crop stage, cultivar, package, time/temperature history and a quality endpoint separately from food safety. Other claims in this collection remain outside this review.

<a id="light-study-stage"></a>
## Plant stage in the primary chilling studies

Larsen et al. (2022) harvested Dolly/Rosie plants 35 or 40 days after sowing and sampled three leaf pairs, excluding oldest and youngest underdeveloped leaves. These are detached leaves from transplanted plants, not whole microgreen shoots.[^larsen-blue-2022]

The far-red study used Emily, transplanted and grown for a further three or five weeks depending on the treatment. It likewise sampled three leaf pairs rather than microgreen shoots. These experiments do not directly establish a microgreen light recipe or holding duration.[^larsen-far-red-2023]

The [harvest task](../procedures/harvest-basil-microgreens.md) now uses a visible-stage cue and general home handling. The cultivar comparison above retains its trial limits; inert and recirculating systems still need separate growing evidence.

[^larsen-blue-2022]: Larsen et al. (2022), Methods, Experimental Set-Up and Postharvest Storage and Sampling, DOI 10.3389/fpls.2022.852654: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2022.852654/full
[^larsen-far-red-2023]: Larsen et al. (2023), §§2.1–2.3, DOI 10.1016/j.postharvbio.2022.112232: https://www.sciencedirect.com/science/article/pii/S0925521422004008?via%3Dihub=

<a id="mucilage-scope"></a>
## Mucilage evidence boundary

The Virginia Tech repository abstract (Welbaum, Barney and Zhou, 2017) reports hydration-induced mucilage, seed anchoring and a comparison after chemical removal of mucilage. Its fourfold water-content difference is not a statement that mucilage holds four times its dry weight.[^vt_basil_mucilage] No irrigation dose, healthy-halo diagnostic or universal prohibition of seed treatment follows. The linked presentation was inaccessible in this review; detailed methods were not inspected.

<a id="seed-treatment-scope"></a>
## Seed-treatment source comparison

UConn EXT034 (May 2024), Management, advises asking seed suppliers about steam treatment and notes difficulty with hot-water treatment because of gelatinous exudate.[^uconn_downy_mildew] NC State's historical Fusarium page instead describes hot-water treatment when tested seed is unavailable, with germination and stickiness cautions; testing reduces risk without guaranteeing infection-free seed.[^ncsu_fusarium_basil] These pages concern basil disease management, not validated sanitation of microgreens eaten raw. The [establishment task](../procedures/establish-basil-microgreens.md#steam-treated-and-clean-seed-selection) therefore requests supplier information without prescribing a treatment. Cornell was inaccessible in this pass and supplies no fresh verification.

[^umd_microgreens]: [Growing Microgreens and Baby Greens Indoors — UMD (updated May 8, 2026)](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).

[^sdsu_microgreens]: [Growing Microgreens at Home — SDSU (updated October 17, 2022)](https://extension.sdstate.edu/growing-microgreens-home).


<a id="fiber-mat-study-scope"></a>
## Fiber-mat evidence

Li et al. tested BioStrate, hemp, jute and MicroMat in drainage-less trays. After uncovering, one treatment received a single 120 mL application containing 100 mg/L nitrogen; controls received water. This is a treatment description, not a repeated feeding schedule.[^li-mats-2024]

The reported overall fresh-weight response was pooled across five herbs and differed between experiments. It does not establish a basil-specific dose optimum. The cover instruction describes shoots reaching 3–4 inches, whereas Table 3 reports much shorter basil harvest heights. Clarify that transition and ongoing irrigation before publishing an executable mat route. Mineral analyses use dry tissue; they do not directly describe a fresh serving.[^li-mats-2024]

<a id="floating-study-scope"></a>
## Floating-culture evidence

Fayezizadeh et al. used 105-cell trays with equal-volume cocopeat/perlite, 48.5 g seed/m² and quarter-strength modified Hoagland solution at EC 0.5 ± 0.1 dS/m and pH 6 ± 0.2. The study compares accessions, not nutrient doses; these are experimental conditions, not established optima.[^fayezizadeh-floating-2023]

Its discussion places harvest at the second-leaf stage. Do not merge its yield or composition with first-leaf harvest data. The inspected cultivation section does not give a complete replenishment, aeration or sanitation schedule. Confirm those operations and accession identities before turning this into a reusable procedure. Laboratory antioxidant assays do not establish health outcomes.[^fayezizadeh-floating-2023]

## System decisions still open

The [home soilless-mix route](../procedures/establish-basil-microgreens.md) remains available. Mat and floating evidence adds documented cultivation contexts, but not a complete operating route. Neither establishes aquaponic or aeroponic instructions. Next evidence should resolve water management and harvest transitions in the named arrangements, preserving cultivar, medium, nutrient formulation and measurement basis.

[^li-mats-2024]: [Hydroponic Fiber Mats Altered Shoot Growth and Mineral Nutrient Composition of Five Herbal Microgreens — Li, Arthur, Bi and White (2024)](https://www.mdpi.com/2311-7524/10/12/1298).

[^fayezizadeh-floating-2023]: [Biochemical Compounds, Antioxidant Capacity, Leaf Color Profile and Yield of Basil (Ocimum sp.) Microgreens in Floating System — Fayezizadeh et al. (2023)](https://www.mdpi.com/2223-7747/12/14/2652).


<a id="fulvio-ebb-flow-scope"></a>
## Rockwool ebb-and-flow evidence

Simonavičiūtė et al. grew ‘Fulvio’ in rockwool pots, started nutrient irrigation after five dark days, flooded/drained daily and harvested 21 days after sowing. Solutions were replenished without complete replacement. These operations describe the experiment, not a universal schedule.[^simonaviciute-2026]

The fixed 12-hour photoperiod means PPFD treatments also changed DLI. Six pots were pooled per biological replicate; analytical repeats are not extra growing replicates. The conclusion explicitly withholds a cultivation optimum. Before adopting a procedure, resolve flood depth/duration, replenishment composition and treatment-specific EC targets; Table 5 displays an EC range without separate treatment-specific values in the inspected rendering. Do not substitute a chronological harvest date for observed leaf stage.[^simonaviciute-2026]

[^simonaviciute-2026]: [Simonavičiūtė et al. (2026), Methods §§4.1–4.2, Table 5 and Conclusions](https://www.mdpi.com/2223-7747/15/4/545).
