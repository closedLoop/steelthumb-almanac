---
id: /crops/konjac.md
title: 'Konjac (Amorphophallus konjac)'
type: Crop
status: draft
taxonomy:
  kingdom: Plantae
  family: Araceae
  genus: Amorphophallus
  species: Amorphophallus konjac
common_names:
  - konjac
  - konnyaku
  - devil's tongue
  - voodoo lily
  - elephant yam (Amorphophallus konjac)
  - snake palm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: root-and-allium
  links:
    establish: /procedures/establish-konjac.md
    harvest: /procedures/harvest-konjac.md
    research: /sources/konjac-research.md
  claims:
    - id: kj-raw-oxalate-toxicity-and-konnyaku
      kind: recommendation
      statement: >-
        NEVER eat raw Amorphophallus konjac corms, petioles, foliage, or
        berries, and wear gloves when handling fresh cut sap: every raw organ
        contains microscopic calcium oxalate raphide needle crystals and
        druses inside idioblasts up to 650 um long that pierce oral mucosa
        and trigger severe burning, swelling, and vomiting; human consumption
        requires washing, slicing/grating or drying/milling into flour,
        coagulating hydrated glucomannan with alkaline calcium hydroxide
        (slaked lime), and thorough boiling into insoluble konnyaku gel
        (while respecting dry-fiber hydration and choking safeguards).
      quantity:
        property: calcium_oxalate_idioblast_max_length
        value: 650
        unit: um
      evidence:
        - source_id: pmc-jain-2025-kgm
          relation: supports
          note: Documents 49–60% KGM content, calcium oxalate raphides and druses in idioblasts up to 650 um, drying/milling processing, and choking/GI cautions.
        - source_id: pmc-shimokawa-2025
          relation: supports
          note: Details hydrating KGM with calcium hydroxide (slaked lime) and heating to deacetylate konjac glucomannan into insoluble ~97%-water konnyaku gel.
        - source_id: pmc-pillay-2020-poisoning
          relation: supports
          note: Documents clinical poisoning (immediate vomiting and oral mucosal erythema) from raw A. konjac ingestion and dry noodle gastric-outlet obstruction.
        - source_id: pfaf-konjac
          relation: supports
          note: Warns against raw calcium oxalate needles and summarizes boiling and alkaline limestone solidification into konnyaku.
    - id: kj-shade-loose-soil-top-rooting
      kind: descriptive
      statement: >-
        Amorphophallus konjac is a deciduous, single-leaf Araceae perennial
        expanding 4 to 6 times per season up to 1–1.5 m tall whose active
        feeding roots emerge horizontally from the TOP of the corm; it thrives
        in rich, slightly acidic, sharply drained alluvial or humus-rich soil
        under 50%–75% dappled shade (25%–50% natural light), whereas heavy
        clay, poor drainage, 100% afternoon sun scorch, or 7% deep shade
        suppress yield and promote soft rot and southern blight.
      quantity:
        property: optimal_natural_light_fraction
        min: 25
        max: 50
        unit: percent
      evidence:
        - source_id: usda-grin-konjac
          relation: supports
          note: Establishes Amorphophallus konjac K. Koch (Araceae; syn. A. rivieri), native to Yunnan and Vietnam.
        - source_id: uw-extension-konjac
          relation: supports
          note: Documents horizontal root emergence from the top of the corm and need for deep planting in containers >= 2x corm width.
        - source_id: ncsu-konjac
          relation: supports
          note: Confirms dappled sunlight, afternoon scorch risk, intolerance of clay, active 68–77 °F growth optimum, and cultivar 'Black Sox'.
        - source_id: rhs-konjac
          relation: supports
          note: Records 1.0–1.5 m mature canopy height and spread.
        - source_id: pmc-li-2026-shade
          relation: supports
          note: Demonstrates optimal corm yield and photosynthesis at 25%–50% light (50%–75% shade) vs suppression at 100% sun and 7% deep shade.
        - source_id: pmc-single-leaf-growth
          relation: supports
          note: Documents 4–6x seasonal corm enlargement under single-leaf assimilation transferring carbon from decaying mother corm to daughter corm.
        - source_id: pfaf-konjac
          relation: supports
          note: Confirms slightly acidic, alluvial well-drained soil preference and clay intolerance.
    - id: kj-dry-dormant-storage-threshold-conflict
      kind: hypothesis
      statement: >-
        Once autumn foliage yellows completely, konjac requires total winter
        dryness to prevent wound-borne Pectobacterium aroidearum soft rot and
        Sclerotium rolfsii collar rot, but published safe dormant storage
        temperatures diverge slightly: UW-Madison Extension advises cool dry
        storage at 42–50 °F (~5.5–10 °C), whereas subtropical/food-crop
        guidance generally keeps dry storage at or above 45–50 °F (7–10 °C)
        and USDA hardiness estimates span Zones 7b–11a (NC State genus range)
        to Zones 6–11 (PFAF).
      quantity:
        property: dormant_dry_storage_temperature_wisc
        min: 42
        max: 50
        unit: degF
      evidence:
        - source_id: uw-extension-konjac
          relation: supports
          note: Explicitly prescribes dry winter dormant storage at 42–50 °F in pot or dry peat moss once foliage dies down.
        - source_id: ncsu-konjac
          relation: supports
          note: Recommends reducing winter water during dormancy and warns of Sclerotium rolfsii collar rot in wet soils (Zones 7b–11a on genus page).
        - source_id: pfaf-konjac
          relation: contradicts
          note: Lists hardiness to USDA Zone 6 under well-drained mulch, broader than NC State's warmer Zone 7b genus minimum.
        - source_id: frontiers-pectobacterium-rot
          relation: supports
          note: Documents Pectobacterium aroidearum soft rot entering field and stored corms through mechanical/pest wounds in wet conditions.
        - source_id: pmc-sclerotium-blight
          relation: supports
          note: Documents severe Sclerotium rolfsii southern blight susceptibility in A. konjac.
sources:
  - id: usda-grin-konjac
    title: 'GRIN-Global: Amorphophallus konjac K. Koch taxonomy record (#2948)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2948
  - id: ncsu-konjac
    title: 'NC State Extension Gardener Plant Toolbox: Amorphophallus konjac'
    resource: https://plants.ces.ncsu.edu/plants/amorphophallus-konjac/
  - id: uw-extension-konjac
    title: 'UW-Madison Horticulture Extension: Voodoo Lily, Amorphophallus konjac'
    resource: https://hort.extension.wisc.edu/articles/voodoo-lily-amorphophallus-konjac/
  - id: pfaf-konjac
    title: 'Plants For A Future (PFAF): Amorphophallus konjac database entry'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Amorphophallus+konjac
  - id: rhs-konjac
    title: 'Royal Horticultural Society (RHS): Amorphophallus konjac plant profile'
    resource: https://www.rhs.org.uk/plants/133125/amorphophallus-konjac/details
  - id: pmc-li-2026-shade
    title: 'Li et al. (2026): Light shading (50–75% shade) and A. konjac yield optimization'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13547013/
  - id: pmc-single-leaf-growth
    title: 'PMC (2023): Corm carbohydrate turnover and single-leaf 4–6x expansion in A. konjac'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10619727/
  - id: frontiers-pectobacterium-rot
    title: 'Zhang et al. (2022): Pectobacterium aroidearum bacterial soft rot in A. konjac'
    resource: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.868709/full
  - id: pmc-sclerotium-blight
    title: 'Duan et al. (2024): Sclerotium rolfsii resistance comparison in Amorphophallus'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11842328/
  - id: pmc-jain-2025-kgm
    title: 'Jain et al. (2025): Konjac glucomannan chemistry, 650 um oxalate idioblasts, and processing'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11885276/
  - id: pmc-shimokawa-2025
    title: 'Shimokawa et al. (2025): Alkaline calcium hydroxide coagulation into konnyaku gel'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12029870/
  - id: pmc-pillay-2020-poisoning
    title: 'Pillay et al. (2020): Raw Amorphophallus konjac calcium oxalate poisoning & GI cautions'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7790319/
---

# Konjac (*Amorphophallus konjac*)

Konjac (*Amorphophallus konjac* K. Koch, syn. *A. rivieri*, Araceae) is a cool-tolerant, deciduous perennial aroid producing a single mottled umbrella leaf (`1–1.5 m` tall/wide) above a subterranean glucomannan-rich corm (`49–60%` konjac glucomannan dry weight)[^usda-grin-konjac][^rhs-konjac][^pmc-jain-2025-kgm]. **Raw konjac is strictly toxic due to needle-like calcium oxalate raphides and requires alkaline calcium coagulation and boiling into *konnyaku***[^pmc-jain-2025-kgm][^pmc-shimokawa-2025][^pmc-pillay-2020-poisoning].

## Quick Reference

| Topic | Operational Guidance | Linked Docs & Notes |
|---|---|---|
| **Material** | Dormant sound *A. konjac* corms or spring-separated snake-like daughter offsets (e.g., `'Black Sox'`, `'HMY01'`); inspect bottom & top crown strictly free of sunken wet bacterial rot | [Research notes](../sources/konjac-research.md); distinct from relay-leaf *A. muelleri*[^pmc-single-leaf-growth] |
| **Site / Soil / Substrate** | **Dappled shade (`50%–75%` shade / `25%–50%` light)** shielded from harsh afternoon scorch; deeply loose, fertile, slightly acidic humus-rich alluvial mix—**NEVER plant in heavy wet clay** | `68–77 °F` (`20–25 °C`) summer optimum, `>= 60 °F` (`15 °C`) min active growth[^ncsu-konjac][^pmc-li-2026-shade] |
| **Planting / Depth / Pots** | Roots grow **horizontally out the TOP of the corm**: bury corm deep (`~1x` corm diameter below surface / `~15 cm`) inside a broad pot (`>= 2x` corm width); move potted starts outdoors once nights stay `> 55 °F` | Full workflow in [Establish konjac](../procedures/establish-konjac.md) |
| **Care / Dormancy / Sanitation** | Water evenly and feed heavy-feeding foliage through summer, then let leaf yellow **naturally** before withholding water completely at dormancy; store dry corms in pot/peat moss at cool stable temps (`42–50 °F` UW-Madison, preferring `>= 45–50 °F` / `7–10 °C` margin against chill rot) | Disinfect blades between corms; protect from wet rot slugs & wounds[^uw-extension-konjac][^frontiers-pectobacterium-rot] |
| **Diagnostics / Investigate** | Foul-smelling, mushy collapsing corm in wet soil or bin -> *Pectobacterium aroidearum* soft rot (cull cleanly, never compost with healthy tubers); white mycelial fan / mustard-seed sclerotia at petiole collar -> *Sclerotium rolfsii* southern blight; scorched blotched summer leaf margins -> excess direct afternoon sun (`100%` sun); sudden autumn dieback -> normal seasonal dormancy (NOT wilt—stop watering!) | Verify true senescence vs soft rot by squeezing crown firmness[^ncsu-konjac][^frontiers-pectobacterium-rot][^pmc-sclerotium-blight] |
| **Harvest & Postharvest / Processing** | Lift dormant autumn corms once leaf abscises dry; never crush or bruise skins; **gloves on**, peel/wash/slice/dry/mill to flour or grate clean flesh, then hydrate and heat with **calcium hydroxide (slaked lime)** to coagulate insoluble *konnyaku* | Full workflow in [Harvest and process konjac](../procedures/harvest-konjac.md) |
| **Safety / Toxins / Food Prep** | **TOXIC RAW**: all plant tissues hold razor-sharp calcium oxalate idioblasts (`up to 650 um`) causing oral burns and vomiting if eaten raw; hydrate KGM products fully and chew well to prevent gel choking or dry noodle GI bezoars | See [Raw toxicity & konnyaku claim](#kj-raw-oxalate-toxicity-and-konnyaku)[^pmc-jain-2025-kgm][^pmc-pillay-2020-poisoning] |
| **Sources & Gaps** | Strong NC State, UW-Madison, GRIN, RHS, shade-light (`PMC13547013`), soft-rot/blight pathology, `650 um` oxalate microscopy, and alkaline coagulation science; unresolved exact overwinter chill cutoff (`42–50 °F` vs `>= 45–50 °F`, Zone `6` vs `7b`), and missing open field NPK/bed-spacing metrics | Detailed gap log in [Konjac research](../sources/konjac-research.md) |

## Raw Calcium Oxalate Toxicity & Mandatory *Konnyaku* Processing

<a id="kj-raw-oxalate-toxicity-and-konnyaku"></a>
**NEVER** eat raw *Amorphophallus konjac* corms, petioles, foliage, or berries, and wear gloves when handling fresh cut sap: every raw organ contains microscopic calcium oxalate raphide needle crystals and druses inside idioblasts up to `650 um` long that pierce oral mucosa and trigger severe burning, swelling, and vomiting; human consumption requires washing, slicing/grating or drying/milling into flour, coagulating hydrated glucomannan with alkaline calcium hydroxide (slaked lime), and thorough boiling into insoluble *konnyaku* gel (while respecting dry-fiber hydration and choking safeguards)[^pmc-jain-2025-kgm][^pmc-shimokawa-2025][^pmc-pillay-2020-poisoning][^pfaf-konjac].

## Shaded Humus-Rich Culture & Top-Rooting Corm Anatomy

<a id="kj-shade-loose-soil-top-rooting"></a>
*Amorphophallus konjac* is a deciduous, single-leaf Araceae perennial expanding 4 to 6 times per season up to `1–1.5 m` tall whose active feeding roots emerge horizontally from the **TOP** of the corm; it thrives in rich, slightly acidic, sharply drained alluvial or humus-rich soil under `50%–75%` dappled shade (`25%–50%` natural light), whereas heavy clay, poor drainage, `100%` afternoon sun scorch, or `7%` deep shade suppress yield and promote soft rot and southern blight[^usda-grin-konjac][^uw-extension-konjac][^ncsu-konjac][^rhs-konjac][^pmc-li-2026-shade][^pmc-single-leaf-growth][^pfaf-konjac].

## Winter Dormancy & Preserved Storage Threshold Tension

<a id="kj-dry-dormant-storage-threshold-conflict"></a>
Once autumn foliage yellows completely, konjac requires total winter dryness to prevent wound-borne *Pectobacterium aroidearum* soft rot and *Sclerotium rolfsii* collar rot[^frontiers-pectobacterium-rot][^pmc-sclerotium-blight], but published safe dormant storage temperatures diverge slightly: UW-Madison Extension advises cool dry storage at `42–50 °F` (`~5.5–10 °C`)[^uw-extension-konjac], whereas subtropical/food-crop guidance generally keeps dry storage at or above `45–50 °F` (`7–10 °C`) to minimize chill-rot losses, and USDA hardiness estimates span Zones `7b–11a` (NC State genus page)[^ncsu-konjac] to Zones `6–11` (PFAF)[^pfaf-konjac]. Keeping dormant cured corms dry and around `45–50 °F` (`7–10 °C`) satisfies both cool sprout inhibition and low chilling-rot risk in most temperate garages/cellars.

For top-rooting deep planting, pot sizing, shade siting, and soft-rot prevention, follow [Establish konjac](../procedures/establish-konjac.md); for natural autumn senescence timing, dry winter curing, and safe *konnyaku* preparation, follow [Harvest and process konjac](../procedures/harvest-konjac.md).

[^usda-grin-konjac]: USDA-ARS GRIN-Global Taxon #2948 (*Amorphophallus konjac*) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2948
[^ncsu-konjac]: NC State Extension Gardener Plant Toolbox (*Amorphophallus konjac*) — https://plants.ces.ncsu.edu/plants/amorphophallus-konjac/
[^uw-extension-konjac]: UW-Madison Horticulture Extension: Voodoo Lily (*Amorphophallus konjac*) — https://hort.extension.wisc.edu/articles/voodoo-lily-amorphophallus-konjac/
[^pfaf-konjac]: Plants For A Future (PFAF): *Amorphophallus konjac* — https://pfaf.org/user/Plant.aspx?LatinName=Amorphophallus+konjac
[^rhs-konjac]: Royal Horticultural Society (RHS): *Amorphophallus konjac* — https://www.rhs.org.uk/plants/133125/amorphophallus-konjac/details
[^pmc-li-2026-shade]: Li et al. (2026), PMC13547013 — https://pmc.ncbi.nlm.nih.gov/articles/PMC13547013/
[^pmc-single-leaf-growth]: PMC10619727 (2023) Single-leaf *A. konjac* development — https://pmc.ncbi.nlm.nih.gov/articles/PMC10619727/
[^frontiers-pectobacterium-rot]: Zhang et al. (2022), *Front. Microbiol.* — https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.868709/full
[^pmc-sclerotium-blight]: Duan et al. (2024), PMC11842328 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11842328/
[^pmc-jain-2025-kgm]: Jain et al. (2025), PMC11885276 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11885276/
[^pmc-shimokawa-2025]: Shimokawa et al. (2025), PMC12029870 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12029870/
[^pmc-pillay-2020-poisoning]: Pillay et al. (2020), PMC7790319 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7790319/
