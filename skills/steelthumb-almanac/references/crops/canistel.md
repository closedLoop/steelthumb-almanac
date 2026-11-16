---
type: Crop
title: 'Canistel: Yellow-Fleshed Eggfruit of Thin Limestone and Acid Soils (Pouteria campechiana)'
description: >-
  Cultivation, recalcitrant seed decortication vs clonal grafting, calcareous iron drenches,
  bloom-period irrigation, cone pruning, stem-split prevention, and off-tree ripening for
  canistel (Pouteria campechiana, Sapotaceae).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Pouteria campechiana (Kunth) Baehni (syn. Lucuma campechiana Kunth, Lucuma nervosa A. DC.),
    Sapotaceae
  classification: Fruit and nut trees (tropical-to-warm-subtropical evergreen berry tree; eggfruit)
  cultivar_note: >-
    UF/IFAS Table 1 recommends 'Fairchild #1', 'Fitzpatrick' (remains greenish-yellow when mature),
    'Oro', and 'Trompo'; rates 'Bruce' marginal; and does not recommend 'Ross' (greenish-yellow),
    'Fairchild #2', 'Keisau', or 'USDA 1'.
  claims:
    - id: canistel-family-latex-and-lucuma-contrast
      kind: descriptive
      statement: >-
        Canistel (Pouteria campechiana) is a milky-latex Sapotaceae tree related to sapodilla
        (Manilkara zapota) rather than non-latex white sapote (Casimiroa edulis, Rutaceae) or
        chocolate-pulped black sapote (Diospyros nigra, Ebenaceae), and differs botanically from
        Andean lucuma (Pouteria lucuma), which UH-CTAHR F_N-49 erroneously lists beside eggfruit.
      evidence:
        - source_id: grin_canistel
          relation: supports
          locator: 'GRIN Taxon 102607: Pouteria campechiana (Kunth) Baehni, syn. Lucuma campechiana'
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.1-2 (Sapotaceae, abundant milky white latex, bisexual flowers)'
        - source_id: pmc_sapotaceae_review
          relation: supports
          locator: 'Mesoamerican Sapotaceae comparative laticifer review (M. zapota & P. campechiana)'
        - source_id: ctahr_fn49
          relation: qualifies
          locator: 'F_N-49 Table 1 (Prints Pouteria lucuma for Eggfruit/Canistel)'
        - source_id: nparks_canistel
          relation: qualifies
          locator: 'NParks 3086 (Syn. Pouteria lucuma / Lucuma nervosa cross-reference)'
    - id: canistel-recommended-nonproblem-status
      kind: descriptive
      statement: >-
        Unlike sapodilla—which UF/IFAS designates invasive in Central and South Florida—Pouteria
        campechiana is classified by the UF/IFAS Invasive Plant Assessment as not a problem
        species across North, Central, and South Florida and may be recommended for home planting.
      evidence:
        - source_id: ifas_assessment_canistel
          relation: supports
          locator: 'UF/IFAS Assessment Pouteria campechiana (North/Central/South: Not a problem; May be recommended)'
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.1-4 (Recommended cultivars Fairchild #1, Fitzpatrick, Oro, Trompo)'
    - id: canistel-cold-drought-limestone-tolerance
      kind: descriptive
      statement: >-
        Young canistel trees suffer injury or death below -1.6 °C (29 °F), whereas mature canopies
        tolerate brief freezes down to -5 °C (23 °F); trees adapt across acid sands, heavy clay,
        and shallow oölitic limestone (where alkaline pH induces iron chlorosis), tolerate short
        flooding, and benefit from a pre-bloom dry spell yet lose fruit size if drought-stressed
        during bloom and fruit fill.
      quantity:
        property: mature tree brief freeze threshold
        value: -5.0
        unit: °C
      applicability:
        conditions: >-
          Shallow infertile soils set heavy crops of small fruit while deep fertile soils set fewer
          larger fruit; failed to fruit in California and historically failed in Singapore per
          Morton despite NParks botanical cultivation records.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.2-4 & Tables 2-3 (-1.6/-5 °C cold limits, soil/flood/drought response, Fe chlorosis)'
        - source_id: morton_canistel
          relation: qualifies
          locator: 'Sections Climate & Soil (California & Singapore failures; var. palmeri 2.5 cm fruit)'
        - source_id: nparks_canistel
          relation: qualifies
          locator: 'NParks Flora 3086 (Cultivated tropical species record in Singapore)'
    - id: canistel-recalcitrant-seed-and-grafting
      kind: recommendation
      statement: >-
        Sow canistel seeds immediately within days of extraction because seeds are short-lived and
        recalcitrant (germinating in 2-5 months intact, or ~2 weeks if decorticated per Morton),
        and propagate recommended clones by side-veneer grafting, cleft grafting, or patch budding
        onto canistel (or Pouteria sapota) rootstocks spaced 6.7-7.6 m (22-30 ft) rather than
        relying on 3-6 year fruiting variable seedlings.
      quantity:
        property: seedling time to bearing
        min: 3.0
        max: 6.0
        unit: yr
      applicability:
        conditions: >-
          Air-layering is uncommon/slow for canistel in Florida practice; UH-CTAHR F_N-49 rates seed
          XX generally alongside air-layer/graft X ratings across its summary crop table.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.3-4 (Short-lived seed, 2-3 mo germ, veneer/cleft/patch bud, 6.7-7.6 m spacing)'
        - source_id: morton_canistel
          relation: qualifies
          locator: 'Section Propagation (3-5 mo intact vs 2 wk decorticated seed; P. sapota stock)'
        - source_id: ctahr_fn49
          relation: qualifies
          locator: 'F_N-49 Table 1 (Seed XX, Air Layer/Grafting X matrix)'
    - id: canistel-yellow-orange-clip-and-ripening
      kind: recommendation
      statement: >-
        Clip firm mature yellow-orange canistel fruit—or dull greenish-yellow fruit on
        'Fitzpatrick'—with clean secateurs before softening on the tree, because over-mature or
        cold-injured fruit splits at the stem end and drops; drain or wipe gummy stem-end latex,
        handle fragile thin skins gently, and ripen 3-10 days at 24-28 °C (76-82 °F) until uniformly
        soft with rich carotenoid-dense mealy egg-yolk pulp.
      quantity:
        property: off-tree ripening temperature lower bound
        value: 24.0
        unit: °C
      applicability:
        conditions: >-
          Upper ripening range extends to 28 °C (82 °F) over 3-10 days; freeze-dried pulp carries
          up to 1,004.35 ug/g beta-carotene dry weight (plus violaxanthin and zeta-carotene), 58 mg
          ascorbic acid, and 3.7 mg niacin per 100 g fresh weight.
      evidence:
        - source_id: edis_canistel
          relation: supports
          locator: 'HS1049 p.5-6 (Yellow-orange vs Fitzpatrick greenish-yellow, stem-end splitting, 3-10 d at 24-28 °C)'
        - source_id: morton_canistel
          relation: supports
          locator: 'Sections Harvesting & Food Uses (Fragile thin skin, latex chicle adulterant, 58 mg vit C / 3.7 mg niacin)'
        - source_id: pmc_canistel_carotenoids
          relation: supports
          locator: 'PMC11464659 (1,004.35 ug/g beta-carotene DW, violaxanthin, zeta-carotene)'
sources:
  - id: grin_canistel
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102607
  - id: edis_canistel
    resource: https://journals.flvc.org/edis/en/article/download/116113/114290
  - id: ifas_assessment_canistel
    resource: https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
  - id: morton_canistel
    resource: https://hort.purdue.edu/newcrop/morton/canistel.html
  - id: nparks_canistel
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3086
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_sapotaceae_review
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
  - id: pmc_canistel_carotenoids
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
---

# Canistel (*Pouteria campechiana*)

## Botanical Identity and the Three-Family "Sapote" Distinction

<a id="canistel-family-latex-and-lucuma-contrast"></a>
Canistel (*Pouteria campechiana*, also called eggfruit) is a milky-latex evergreen tree in **Sapotaceae**[^grin_canistel][^edis_canistel]. Among the four Almanac "sapote" crops, family membership predicts both tree physiology and harvest technique:

- **Sapotaceae (this crop and [Sapodilla](../crops/sapodilla.md))**: Canistel (*P. campechiana*) and [sapodilla](../crops/sapodilla.md) (*Manilkara zapota*) share abundant resinous white latex (`canistel latex was historically tapped to adulterate chicle`)[^edis_canistel][^morton_canistel][^pmc_sapotaceae_review]. Yet while sapodilla ripens inside brown scurf requiring a skin-scratch check, most commercial canistel clones signal maturity by bright yellow-orange peel (`with key green-peel cultivar exceptions`).
- **Disambiguation from Andean Lúcuma (*Pouteria lucuma*)**: *Pouteria campechiana* (`beaked golden custard-mealy flesh`) is distinct from cool-highland *P. lucuma*; UH-CTAHR `F_N-49` mistakenly prints *Pouteria lucuma* under its "Eggfruit / Canistel" row, and Singapore NParks notes legacy synonym cross-references[^grin_canistel][^ctahr_fn49][^nparks_canistel].
- **Rutaceae & Ebenaceae contrasts**: [White sapote](../crops/white-sapote.md) (*Casimiroa edulis*, Rutaceae) has oil glands with zero latex and sweet cream pulp often backed by bitter peel, whereas [black sapote](../crops/black-sapote.md) (*Diospyros nigra*, Ebenaceae) is a dioecious/polygamous tropical persimmon whose olive-green calyx-lifted berries soften to dark brown pudding.

<a id="canistel-recommended-nonproblem-status"></a>
Unlike [Sapodilla](../crops/sapodilla.md) (restricted as *Invasive* in Central and South Florida), the UF/IFAS Invasive Plant Assessment rates *Pouteria campechiana* **Not a problem species** across North, Central, and South Florida and notes it **may be recommended** for home orchards[^ifas_assessment_canistel].

## Quick Reference

| Attribute | Guidance |
| :--- | :--- |
| **Material** | *Pouteria campechiana* (syn. *Lucuma campechiana*, *L. nervosa*), Sapotaceae[^grin_canistel][^edis_canistel]. Graft/bud recommended Florida selections **`'Fairchild #1'`**, **`'Fitzpatrick'`** (`stays greenish-yellow when mature!`), **`'Oro'`**, or **`'Trompo'`**; avoid poor-quality `'Ross'`, `'Fairchild #2'`, `'Keisau'`, and `'USDA 1'`[^edis_canistel]. |
| **Site / Soil / Climate** | Mature trees endure brief drops to **`-5 °C` (`23 °F`)**, young trees to **`-1.6 °C` (`29 °F`)**[^edis_canistel]. Adaptable to acid sands, clays, and shallow oölitic limestone (`shallow infertile sites produce many small fruits; deep fertile sites produce fewer larger fruits`)[^edis_canistel]. Cool temperatures or a **pre-bloom dry spell** trigger flowering, while **irrigation from bloom through fruit fill prevents small fruit size**[^edis_canistel]. |
| **Planting / Spacing** | Sow recalcitrant seeds within **days** of extraction (`2–3 mo` FL / `3–5 mo` Morton intact; **`2 weeks` if hard coat is decorticated**) only for rootstock; veneer/cleft-graft or patch-bud clonal scions onto `P. campechiana` (`or P. sapota`) and space **`6.7–7.6 m` (`22–30 ft`)**[^edis_canistel][^morton_canistel][^ctahr_fn49]. |
| **Care / Pruning / Fertility** | Leave year 1 unpruned; head back year 2 spring, **remove central leader**, and prune lightly late summer to maintain a **`3.1–3.7 m` (`10–12 ft`)** open cone canopy[^edis_canistel]. Apply `6-6-6-2` or `8-3-9-3` scaling `0.25 -> 5.0 lb` (`<=20 lb/yr` max), cutting late-summer/early-fall N to promote fall bloom; treat high-pH calcareous chlorosis with **Apr–Sept soil chelated Fe drenches (`0.25–2.0 oz/tree/yr`)**[^edis_canistel]. |
| **Diagnostics / Investigate** | **Stem-end splitting + premature drop** -> picked too late or cold-stressed while hanging on tree; clip firm yellow-orange fruit earlier[^edis_canistel]. **Interveinal yellowing on limestone** -> alkaline iron lockup; apply soil chelated iron Apr–Sept[^edis_canistel]. **Rusty/scabby leaves, spots, fruit rot, or sudden wilt** -> screen for rust (*Acrotelium lucumae*), scab (*Elsinoë lepagei*), leaf spots (*Phyllosticta*/*Phyllachora*/*Gloeosporium*), anthracnose (*Colletotrichum gloeosporioides*), or waterlogged *Pythium* root rot, plus scales/mealybugs[^edis_canistel]. |
| **Harvest & Postharvest** | Clip firm **yellow-orange** fruit (`greenish-yellow on 'Fitzpatrick'`) rather than pulling[^edis_canistel]. Wipe/drain sticky stem-end latex, pad thin skin against tearing/bruising, and ripen **`3–10 days` at `24–28 °C` (`76–82 °F`)** until custardy-mealy[^edis_canistel][^morton_canistel]. Rich in `3.7 mg` niacin, `58 mg` vitamin C (`Morton`), and `1,004.35 ug/g` DW beta-carotene + violaxanthin (`PMC11464659`)[^morton_canistel][^pmc_canistel_carotenoids]. |
| **Safety / Toxins / Lookalikes** | Sticky white **Sapotaceae latex** oozes from stems and immature skins (`keep latex off clothing/knives and discard immature milky fruit`); do not confuse `P. campechiana` with wild `2.5 cm` *var. palmeri* or cool-climate *P. lucuma*[^edis_canistel][^morton_canistel][^ctahr_fn49]. |
| **Sources / Gaps** | Grounded across 8 verified primary sources (`GRIN 102607`, UF/IFAS `HS1049`, `UF/IFAS Assessment`, `Morton 1987`, `NParks 3086`, `CTAHR F_N-49`, `PMC12609538`, `PMC11464659`). Open gaps: quantitative chilling-injury temperatures for unripe fruit and objective maturity indices for green-peeled `'Fitzpatrick'`. |

## Climate, Seed Recalcitrance, and Orchard Management

<a id="canistel-cold-drought-limestone-tolerance"></a>
Canistel ranks slightly hardier to brief freezes than [black sapote](../crops/black-sapote.md) and [sapodilla](../crops/sapodilla.md) (`mature -5 °C / 23 °F`, `young -1.6 °C / 29 °F`), yet fails in cool coastal California (`Morton 1987`) and shows variable persistence in humid equatorial lowlands (`reported failing in early Singapore trials by Morton, yet logged as a tropical species by Singapore NParks`)[^edis_canistel][^morton_canistel][^nparks_canistel]. Calcareous rockland plantings succeed readily if high-pH iron chlorosis is corrected with soil chelated iron and dry seasons are divided cleanly: keep bloom induction drier, then irrigate once flowers open through fruit sizing[^edis_canistel].

<a id="canistel-recalcitrant-seed-and-grafting"></a>
Because seeds lose viability rapidly and trees raised from seed take `3–6 years` while varying widely in dryness/texture, sow fresh seeds immediately for rootstocks (peeling/decorticating the hard coat compresses germination from `2–5 months` down to **`~2 weeks`** per Morton) and veneer-graft, cleft-graft, or patch-bud `'Fairchild #1'`, `'Fitzpatrick'`, `'Oro'`, or `'Trompo'`[^edis_canistel][^morton_canistel][^ctahr_fn49]. Follow [Establishing and Maintaining Canistel](../procedures/establish-canistel.md) for cone pruning (`3.1–3.7 m` cap) and seasonal disease triage.

## Harvesting Firm Color Break and Ripening Off-Tree

<a id="canistel-yellow-orange-clip-and-ripening"></a>
Follow [Harvesting and Ripening Canistel](../procedures/harvest-canistel.md): unlike [sapodilla](../crops/sapodilla.md) (which lacks color break on brown scurf), most recommended canistels announce maturity by shifting to warm yellow-orange—except `'Fitzpatrick'` (and poor `'Ross'`), which mature greenish-yellow[^edis_canistel]. Clip firm fruit ahead of tree softening to dodge stem-end splitting and bruising, let latex clear, and ripen `3–10 days` at `24–28 °C` (`76–82 °F`) before brief chilled holding[^edis_canistel][^morton_canistel][^pmc_canistel_carotenoids]. See [Canistel Research Bibliography](../sources/canistel-research.md) for full provenance and gaps.

[^grin_canistel]: USDA-ARS GRIN-Global Taxonomy, *Pouteria campechiana* (Taxon 102607), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102607
[^edis_canistel]: UF/IFAS Extension HS1049, *Canistel Growing in the Florida Home Landscape*, https://journals.flvc.org/edis/en/article/download/116113/114290
[^ifas_assessment_canistel]: UF/IFAS Assessment of Non-native Plants, *Pouteria campechiana*, https://assessment.ifas.ufl.edu/assessments/pouteria-campechiana/
[^morton_canistel]: Morton (1987), *Fruits of Warm Climates*: Canistel, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/canistel.html
[^nparks_canistel]: Singapore NParks Flora & Fauna Web, *Pouteria campechiana* (3086), https://www.nparks.gov.sg/florafaunaweb/flora/3/0/3086
[^ctahr_fn49]: UH-CTAHR Extension Publication F_N-49, *Tropical Fruit & Nut Propagation*, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_sapotaceae_review]: PubMed Central PMC12609538, Comparative review of Mesoamerican Sapotaceae (*Manilkara zapota* & *Pouteria campechiana*), https://pmc.ncbi.nlm.nih.gov/articles/PMC12609538/
[^pmc_canistel_carotenoids]: PubMed Central PMC11464659, Carotenoid profile (`1,004.35 ug/g` beta-carotene DW) of *Pouteria campechiana*, https://pmc.ncbi.nlm.nih.gov/articles/PMC11464659/
