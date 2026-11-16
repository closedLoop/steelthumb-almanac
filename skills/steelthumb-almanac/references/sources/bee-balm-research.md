---
type: Source
title: 'Bee Balm Source Notes and Evidence Summary'
description: 'Verified primary taxonomic, USDA NRCS, Chicago Botanic Garden multi-year cultivar evaluation, university extension, and edible-flower safety sources for Monarda didyma and M. fistulosa.'
status: draft
sources:
  - id: itis-monarda-didyma
    title: 'ITIS Report: Monarda didyma L. (TSN 32283)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32283
  - id: itis-monarda-fistulosa
    title: 'ITIS Report: Monarda fistulosa L. (TSN 565311)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=565311
  - id: itis-citrus-bergamia
    title: 'ITIS Report: Citrus aurantium ssp. bergamia / Citrus x aurantium (TSN 524859)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=524859
  - id: ncsu-monarda-didyma
    title: 'NC State Extension Gardener Plant Toolbox: Monarda didyma'
    resource: https://plants.ces.ncsu.edu/plants/monarda-didyma/
  - id: ncsu-monarda-fistulosa
    title: 'NC State Extension Gardener Plant Toolbox: Monarda fistulosa'
    resource: https://plants.ces.ncsu.edu/plants/monarda-fistulosa/
  - id: cornell-bee-balm
    title: 'Cornell Home Gardening Growing Guide: Bee Balm (Monarda didyma)'
    resource: https://gardening.cornell.edu/homegardening/scene13fe.html
  - id: usda-modi
    title: 'USDA NRCS Plant Guide: Scarlet Beebalm, Monarda didyma'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf
  - id: usda-mofi
    title: 'USDA NRCS Plant Guide: Wild Bergamot, Monarda fistulosa'
    resource: https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf
  - id: cbg-monarda
    title: 'Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of Monarda'
    resource: https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf
  - id: uw-powdery-mildew
    title: 'UW-Madison Horticulture Extension / PDDC D0084: Powdery Mildew of Herbaceous Ornamentals'
    resource: https://hort.extension.wisc.edu/articles/powdery-mildew-herbaceous-ornamental/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: rhs-edible-flowers
    title: 'RHS Gardening: Edible Flowers Harvesting and Safety'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-taxonomy-and-bergamot-separation
      kind: descriptive
      statement: 'ITIS TSN 32283 (Monarda didyma), TSN 565311 (Monarda fistulosa), and TSN 524859 (Citrus x aurantium ssp. bergamia) establish separate Lamiaceae vs Rutaceae families alongside USDA NRCS Oswego-tea ethnobotany.'
      evidence:
        - source_id: itis-monarda-didyma
          relation: supports
          locator: TSN 32283 accepted classification
        - source_id: itis-monarda-fistulosa
          relation: supports
          locator: TSN 565311 accepted classification
        - source_id: itis-citrus-bergamia
          relation: supports
          locator: TSN 524859 Rutaceae classification
        - source_id: usda-modi
          relation: supports
          locator: Ethnobotanical origin of Oswego tea
    - id: source-mildew-trial-and-cultural-controls
      kind: descriptive
      statement: 'Chicago Botanic Garden 4-year trials across 41 selections, USDA NRCS Plant Guides, Cornell, NC State, and UW PDDC D0084 document full-sun airflow spacing (18-24 in), drought avoidance, cultivar mildew resistance, 2-4 year division cycles, and stem-sanitation disagreements.'
      evidence:
        - source_id: cbg-monarda
          relation: supports
          locator: 4-year powdery mildew ratings table, sun/compost protocol, 3-4 yr division
        - source_id: usda-modi
          relation: supports
          locator: 18-24 in spacing, 3-mo stratification, 2-3 yr division, NY/MI status
        - source_id: usda-mofi
          relation: supports
          locator: 3-4 in May-Aug tip cuttings (4-5 wk rooting) and dry-prairie tolerance
        - source_id: cornell-bee-balm
          relation: supports
          locator: 1 ft spring pinching, 2-3 yr center discard division, cold frame germination
        - source_id: uw-powdery-mildew
          relation: supports
          locator: Microclimate moisture/airflow/drip irrigation and infected debris destruction
        - source_id: ncsu-monarda-didyma
          relation: qualifies
          locator: 12-24 in winter stems left standing for native bees
        - source_id: ncsu-monarda-fistulosa
          relation: supports
          locator: Zones 3a-9b and clay/rocky adaptation
    - id: source-edible-flower-and-herb-drying
      kind: descriptive
      statement: 'Purdue HO-28 and RHS edible-flower guidelines ground dry-morning harvest, clean pesticide-free petals (>=3-month wait), insect rinse, pollen allergies, shaded drying, and botulism herb-in-oil avoidance.'
      evidence:
        - source_id: purdue-ho28
          relation: supports
          locator: Morning cut, <=1/3 rule, shade drying, C. botulinum oil prohibition
        - source_id: rhs-edible-flowers
          relation: supports
          locator: Monarda didyma culinary petals, pesticide exclusion, pollen warning
---

# Bee Balm (*Monarda didyma* & *Monarda fistulosa*) Research Notes

This source ledger indexes the verified taxonomic, extension, trial-garden, and postharvest safety sources underlying [bee balm](../crops/bee-balm.md) and its companion procedures ([establish](../procedures/establish-bee-balm.md), [maintain](../procedures/maintain-bee-balm.md), [harvest](../procedures/harvest-bee-balm.md)).

## Source synthesis & documented conflicts

<a id="source-taxonomy-and-bergamot-separation"></a>**Taxonomy and Citrus disambiguation**: ITIS TSN `32283` (*M. didyma*), TSN `565311` (*M. fistulosa*—noting old TSN `32284` is invalid synonymy), and TSN `524859` (*Citrus × aurantium* / *C. aurantium* ssp. *bergamia*) fix exact species boundaries so herb growers do not conflate North American mint-family **bergamot** with Rutaceae **bergamot orange** oil used in Earl Grey tea.[^itis-monarda-didyma][^itis-monarda-fistulosa][^itis-citrus-bergamia][^usda-modi]

<a id="source-mildew-trial-and-cultural-controls"></a>**Powdery mildew trials, division & preserved conflicts**: Hawke & Duthie's 4-year evaluation of `41` taxa at Chicago Botanic Garden provides empirical powdery-mildew ratings distinguishing `'Marshalls Delight'` (`<=5%`) and `'Raspberry Wine'` / `'Colrain Red'` (`<25%`) from susceptible older clones, backed by USDA NRCS (`pg_modi.pdf`, `pg_mofi.pdf`), Cornell, NC State, and UW PDDC D0084.[^cbg-monarda][^usda-modi][^usda-mofi][^cornell-bee-balm][^ncsu-monarda-didyma][^ncsu-monarda-fistulosa][^uw-powdery-mildew] Genuine cross-institutional disagreements are kept unaveraged across the bundle:
1. **Division cadence**: `2–3` years (`usda-modi`, `cornell-bee-balm`) vs `3–4` years (`cbg-monarda`).
2. **Winter stem handling**: Flush post-frost cut and off-bed destruction of diseased foliage (`cbg-monarda`, `uw-powdery-mildew`, `usda-modi`) vs retaining `12–24 in` dead hollow stems for solitary bees (`ncsu-monarda-didyma`, `ncsu-monarda-fistulosa`).
3. **Fertilization & soil pH**: Optional spring `10-10-10` on pH `6.0–7.0` (`usda-modi`) vs zero synthetic fertilizer on pH `7.4` clay-loam with leaf compost (`cbg-monarda`) and NC State acid `<6.0` to neutral `6.0–8.0` bounds.

<a id="source-edible-flower-and-herb-drying"></a>**Tisane & edible-flower safety**: Purdue HO-28 and RHS Gardening govern morning dry-dew picking, `<=1/3` mid-season defoliation, clean zero-pesticide nursery periods (`>=3` months), insect rinsing, pollen warnings, shade drying, and fresh-herb-in-oil botulism exclusion.[^purdue-ho28][^rhs-edible-flowers] Fresh/dried leaf yield weights (`g/plant`) and foliar mildew severity under partial-shade home cultivation outside Illinois trials remain undocumented gaps.

## Sources

[^itis-monarda-didyma]: ITIS Report: *Monarda didyma* L. (TSN 32283) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32283>
[^itis-monarda-fistulosa]: ITIS Report: *Monarda fistulosa* L. (TSN 565311) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=565311>
[^itis-citrus-bergamia]: ITIS Report: *Citrus aurantium* ssp. *bergamia* / *Citrus × aurantium* (TSN 524859) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=524859>
[^ncsu-monarda-didyma]: NC State Extension Gardener Plant Toolbox: *Monarda didyma* — <https://plants.ces.ncsu.edu/plants/monarda-didyma/>
[^ncsu-monarda-fistulosa]: NC State Extension Gardener Plant Toolbox: *Monarda fistulosa* — <https://plants.ces.ncsu.edu/plants/monarda-fistulosa/>
[^cornell-bee-balm]: Cornell Home Gardening Growing Guide: Bee Balm (*Monarda didyma*) — <https://gardening.cornell.edu/homegardening/scene13fe.html>
[^usda-modi]: USDA NRCS Plant Guide: Scarlet Beebalm, *Monarda didyma* — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_modi.pdf>
[^usda-mofi]: USDA NRCS Plant Guide: Wild Bergamot, *Monarda fistulosa* — <https://plants.sc.egov.usda.gov:443/DocumentLibrary/plantguide/pdf/pg_mofi.pdf>
[^cbg-monarda]: Chicago Botanic Garden Plant Evaluation Notes Issue 12: A Comparative Study of *Monarda* — <https://www.chicagobotanic.org/downloads/planteval_notes/no12_monarda.pdf>
[^uw-powdery-mildew]: UW-Madison Horticulture Extension / PDDC D0084: Powdery Mildew of Herbaceous Ornamentals — <https://hort.extension.wisc.edu/articles/powdery-mildew-herbaceous-ornamental/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^rhs-edible-flowers]: RHS Gardening: Edible Flowers Harvesting and Safety — <https://www.rhs.org.uk/herbs/edible-flowers>
