---
id: /sources/konjac-research.md
title: 'Konjac (Amorphophallus konjac) Research Notes and Source Assessment'
type: Source
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: root-and-allium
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

# Konjac (*Amorphophallus konjac*) Research Notes

This research dossier supports [Konjac](../crops/konjac.md), [Plant and grow konjac](../procedures/establish-konjac.md), and [Harvest and process konjac](../procedures/harvest-konjac.md).

## Evidence Synthesis & Methodological Notes

- **Botany, corm anatomy & shade physiology**: USDA-ARS GRIN-Global establishes *Amorphophallus konjac* K. Koch (Araceae, syn. *A. rivieri*)[^usda-grin-konjac], while RHS confirms mature `1–1.5 m` scale[^rhs-konjac]. UW-Madison Extension supplies the essential cultural morphology detail: feeding roots grow **horizontally out the TOP of the corm**, requiring planting roughly one corm-diameter deep (`~15 cm` per PFAF) inside containers `>= 2x` the corm's width[^uw-extension-konjac][^pfaf-konjac]. NC State Extension confirms dappled shade preference, afternoon scorch damage, complete clay intolerance, `60 °F` min / `68–77 °F` active growth optimum, heavy feeding, mealybugs, and `'Black Sox'`[^ncsu-konjac]. Light-regime trials (`Li et al., 2026`, citing `Qin et al., 2019`) pinpoint `25%–50%` natural light (`50%–75%` shade) as optimal over `100%` sun or `7%` deep shade[^pmc-li-2026-shade], while carbohydrate-turnover research confirms `4–6x` seasonal single-leaf corm expansion[^pmc-single-leaf-growth].
- **Pathology & preserved dormancy/hardiness tension**: *Pectobacterium aroidearum* soft rot entering via field/storage wounds (`Zhang et al., 2022`) and *Sclerotium rolfsii* southern blight (`Duan et al., 2024`, NC State) justify strict drainage and total dry winter dormancy[^frontiers-pectobacterium-rot][^pmc-sclerotium-blight][^ncsu-konjac]. Safe overwinter thresholds are preserved cleanly: UW-Madison states `42–50 °F` cool-dry winter storage (`ncsu-konjac` genus hardiness Zone `7b–11a`)[^uw-extension-konjac][^ncsu-konjac], whereas PFAF lists Zones `6–11`[^pfaf-konjac] and food-production cautions recommend keeping storage `>= 45–50 °F` (`7–10 °C`) as a dry chill-rot margin.
- **Raw toxicity & alkaline *konnyaku* chemistry**: `Jain et al. (2025)` document `49–60%` KGM alongside razor-sharp calcium oxalate raphides/druses in idioblasts up to `650 um` long, washing/drying/milling steps, and choking hazards[^pmc-jain-2025-kgm]; `Pillay et al. (2020)` document clinical human poisoning (immediate vomiting, oral mucosal erythema) from raw ingestion plus dry-noodle gastric obstruction[^pmc-pillay-2020-poisoning]; and `Shimokawa et al. (2025)` plus PFAF establish hydration + **calcium hydroxide (`slaked lime`)** alkaline heat-deacetylation forming ~97%-water insoluble *konnyaku*[^pmc-shimokawa-2025][^pfaf-konjac].
- **Excluded / inaccessible candidates**: Missouri Botanical Garden PlantFinder returned HTTP 302 (`0 bytes`), `PMC7295950` triggered an anti-bot reCAPTCHA wall, and `Notulae Botanicae` PDF returned HTTP 403; all were strictly excluded.

## Open Research Gaps

- **Missing standardized alkaline-coagulant stoichiometry & pre-boil kitchen ratio tables for small home batches of fresh corm vs. milled flour** -> **Affects household *konnyaku* preparation reproducibility** -> Locate peer-reviewed culinary food-chemistry recipes specifying exact fresh corm weight : `Ca(OH)2` grams : boiling time.
- **Missing quantitative chilling-injury respiration curve between `40 °F` (`4.5 °C`) and `50 °F` (`10 °C`) for dormant stored culinary corms** -> **Affects reconciling UW-Madison's `42–50 °F` range with subtropical `>= 45–50 °F` (`7–10 °C`) advice** -> Retrieve postharvest physiology trials tracking chill necrosis and KGM loss across `2–12 °C`.
- **Missing verified open-access field NPK fertilizer schedules (`kg/ha`) and row/hill spacing by seed-corm weight class (`50 g` vs `500 g`)** -> **Affects organic and field bed budgeting** -> Inspect open-access Yunnan/Japanese *A. konjac* extension monographs.

[^usda-grin-konjac]: USDA-ARS GRIN-Global Taxon #2948 — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=2948
[^ncsu-konjac]: NC State Extension Gardener Plant Toolbox (*Amorphophallus konjac*) — https://plants.ces.ncsu.edu/plants/amorphophallus-konjac/
[^uw-extension-konjac]: UW-Madison Horticulture Extension (*Amorphophallus konjac*) — https://hort.extension.wisc.edu/articles/voodoo-lily-amorphophallus-konjac/
[^pfaf-konjac]: Plants For A Future (PFAF): *Amorphophallus konjac* — https://pfaf.org/user/Plant.aspx?LatinName=Amorphophallus+konjac
[^rhs-konjac]: Royal Horticultural Society (RHS): *Amorphophallus konjac* — https://www.rhs.org.uk/plants/133125/amorphophallus-konjac/details
[^pmc-li-2026-shade]: Li et al. (2026), PMC13547013 — https://pmc.ncbi.nlm.nih.gov/articles/PMC13547013/
[^pmc-single-leaf-growth]: PMC10619727 (2023) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10619727/
[^frontiers-pectobacterium-rot]: Zhang et al. (2022), *Front. Microbiol.* — https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.868709/full
[^pmc-sclerotium-blight]: Duan et al. (2024), PMC11842328 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11842328/
[^pmc-jain-2025-kgm]: Jain et al. (2025), PMC11885276 — https://pmc.ncbi.nlm.nih.gov/articles/PMC11885276/
[^pmc-shimokawa-2025]: Shimokawa et al. (2025), PMC12029870 — https://pmc.ncbi.nlm.nih.gov/articles/PMC12029870/
[^pmc-pillay-2020-poisoning]: Pillay et al. (2020), PMC7790319 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7790319/
