---
type: Crop
title: 'White Sapote: Subtropical Non-Latex Citrus Relative (Casimiroa edulis)'
description: >-
  Cultivation, Rutaceae non-latex identity, cool-subtropical thresholds, stigma-abortion and
  cross-pollination biology, bitter peel/bruise physiology, toxic seed warnings, and stem-clipped
  harvesting for Casimiroa edulis (white sapote).
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  botanical: >-
    Casimiroa edulis La Llave & Lex. (syn. Casimiroa sapota Oerst.; with woolly-leaved Casimiroa
    tetrameria Millsp. treated as allied species or variant), Rutaceae
  classification: >-
    Fruit and nut trees (medium-to-large subtropical evergreen drupe tree in the citrus family)
  cultivar_note: >-
    California and Florida grafted selections include 'Suebelle', 'Pike' (also preferred seedling
    rootstock), 'Dade', 'Wilson', 'Yellow', 'Blumenthal', 'Denzler', 'Golden'/'Max Golden'
    (woolly-leaved), 'McDill', 'Reinekie', 'Smathers', 'Gillespie', 'Maltby', and 'Coleman'.
  claims:
    - id: white-sapote-rutaceae-identity
      kind: descriptive
      statement: >-
        Unlike Sapotaceae milky-latex trees such as sapodilla (Manilkara zapota) and canistel
        (Pouteria campechiana), or Ebenaceae black sapote (Diospyros nigra), white sapote
        (Casimiroa edulis) is a non-latex member of the citrus family (Rutaceae) with palmately
        compound 3-7 leaflet leaves, yellow oil glands glistening in custard-like sweet pulp, and
        citrus-relative pest ecology (alternate host of African citrus psyllid Trioza erytreae).
      evidence:
        - source_id: grin_white_sapote
          relation: supports
          locator: Taxon Casimiroa edulis La Llave & Lex.; Rutaceae
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.1 (Family Rutaceae, palmate 3-7 leaflets, C. tetrameria note)
        - source_id: morton_white_sapote
          relation: supports
          locator: Section Description (Oil glands in pulp, C. tetrameria comparison)
        - source_id: pmc_white_sapote_psyllid
          relation: supports
          locator: Abstract & Intro (C. edulis Rutaceae alternate host for Trioza erytreae)
    - id: white-sapote-subtropical-chill-limits
      kind: descriptive
      statement: >-
        Adapted to Mexican-Central American highland subtropics with a cool or dry dormancy rest to
        induce flowering, mature trees tolerate drops to -3.3 °C (26 °F) in Florida and -6.7 °C
        (20 °F) in California (young trees killed at <=-4 °C / 24 °F), yet fail where cool coastal
        summers average 13.9-14.4 °C (57-58 °F, as near San Francisco) rather than >=18 °C (65 °F).
      quantity:
        property: mature tree frost survival limit in Florida
        value: -3.3
        unit: °C
      applicability:
        conditions: >-
          Woolly-leaved C. tetrameria is somewhat less cold-hardy than common C. edulis and often
          objectionably bitter in California.
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.2 (Cool/dry dormancy induction, 24 °F young vs 26 °F mature freeze limit)
        - source_id: morton_white_sapote
          relation: qualifies
          locator: Section Climate (20 °F CA vs 26 °F FL, Apr-Oct 65 °F SoCal vs 57-58 °F SF failure)
    - id: white-sapote-pollination-and-grafting
      kind: recommendation
      statement: >-
        Propagate grafted or budded cultivars ('Suebelle', 'Dade', 'Pike', 'Wilson', 'Yellow') onto
        vigorous 'Pike' or clean seedlings sown within 3 weeks of harvest (bearing in 3-4 yr vs 7-8
        yr from seed), plant >=7.6 m (25 ft) from structures due to spreading roots beyond the drip
        line, and interplant compatible pollinizers to counter aborted stigmas or male-sterile
        pollen that cause immature fruit drop.
      quantity:
        property: home landscape minimum spacing
        value: 7.6
        unit: m
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.1-4 (Functionally female flowers, 3-wk seed viability, 25 ft spacing, wide roots)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Pollination & Propagation (Aborted stigmas, 'Pike' stock, 3-4 vs 7-8 yr)
        - source_id: ctahr_fn49
          relation: supports
          locator: Table 1 (Marks Grafting XX as primary method for Casimiroa edulis)
    - id: white-sapote-clip-bruise-ripening
      kind: recommendation
      statement: >-
        Clip firm mature white sapotes before natural drop leaving a short stem stub (which falls off
        at eating ripeness) rather than twisting by hand, cushion single layers with foam because
        any bruise turns pulp dark and bitter and stem tears decay fast, ripen at 26-28 °C or
        68 °F holding (CTAHR notes field chilling 3/4-ripe trays vs Table 1 20 °C / 14-21 d), and
        refrigerate ripe fruit 7-14 days.
      quantity:
        property: ripe refrigerated storage window
        min: 7
        max: 14
        unit: days
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.5 (Clip stub, bruise bitterness, 26-28 °C ripen, 7-10 d fridge)
        - source_id: morton_white_sapote
          relation: supports
          locator: Section Harvesting (Twist spot rot, 'Pike' 1-mo-early flavor loss, >=2 wk fridge)
        - source_id: ctahr_fn36
          relation: qualifies
          locator: p.11 & Table 1 (3/4 ripe, 1-layer foam trays, field chill vs Table 1 20 °C / 14-21 d)
    - id: white-sapote-peel-seed-toxicity
      kind: recommendation
      statement: >-
        Peel and discard the thin bitter, resinous, inedible skin and all 1-5 hard seeds without
        chewing or crushing them into blends: Florida extension classifies seeds as poisonous, and
        phytochemical records confirm bitter, hypotensive, and narcotic seed compounds (casimiroedine,
        casimiroin, N-benzoyltyramine, N,N-dimethylhistamine) reported fatally toxic when eaten raw.
      evidence:
        - source_id: edis_white_sapote
          relation: supports
          locator: HS1054 p.2 (Bitter near peel; 1-5 seeds poisonous)
        - source_id: morton_white_sapote
          relation: supports
          locator: Sections Description & Toxicity (Inedible peel, casimiroedine & dimethylhistamine)
        - source_id: pmc_white_sapote_peel_seed
          relation: supports
          locator: Abstract & Intro (Furocoumarins, polymethoxyflavones, zapotin, phenolic peels/seeds)
sources:
  - id: grin_white_sapote
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9292
  - id: edis_white_sapote
    resource: https://journals.flvc.org/edis/en/article/download/116115/114292
  - id: morton_white_sapote
    resource: https://hort.purdue.edu/newcrop/morton/white_sapote.html
  - id: ctahr_fn36
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: ctahr_fn49
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: pmc_white_sapote_peel_seed
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
  - id: pmc_white_sapote_yoghurt
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
  - id: pmc_white_sapote_psyllid
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
---

# White Sapote: Subtropical Non-Latex Citrus Relative (*Casimiroa edulis*)

<a id="white-sapote-rutaceae-identity"></a>
White sapote (*Casimiroa edulis* La Llave & Lex.; *zapote blanco* or Mexican apple) is **NOT a botanical Sapotaceae**—meaning it shares no latex biology with [Sapodilla](sapodilla.md) (*Manilkara zapota*) or [Canistel](canistel.md) (*Pouteria campechiana*), nor is it an Ebenaceae relative of [Black Sapote](black-sapote.md) (*Diospyros nigra*)[^grin_white_sapote][^edis_white_sapote]. Instead, *Casimiroa edulis* is a non-latex **Rutaceae** tree native to central Mexican and Central American highlands (`600–2700 m`), bearing palmately compound (`3–7` leaflet) foliage, sweet custard-textured (`~15.6–22%` sugar) drupes flecked with tiny yellow essential-oil glands, and Rutaceae secondary metabolites (`limonoids` like obacunone, coumarins, polymethoxyflavones)[^morton_white_sapote][^pmc_white_sapote_peel_seed][^pmc_white_sapote_yoghurt]. Its citrus kinship even gives it shared phytosanitary relevance as an alternate host for African citrus psyllid (*Trioza erytreae*)[^pmc_white_sapote_psyllid].

## Quick Reference

| Aspect | Practice / Threshold | Source |
| :--- | :--- | :--- |
| **Material** | *Casimiroa edulis* (Rutaceae, non-latex; plus woolly-leaved *C. tetrameria* variant); grafted `'Suebelle'`, `'Pike'` (also vigorous stock), `'Dade'`, `'Wilson'`, `'Yellow'`, `'McDill'`, `'Reinekie'`, `'Gillespie'`, `'Coleman'`; some selections functionally female or pollen-sterile | [^grin_white_sapote][^edis_white_sapote][^morton_white_sapote] |
| **Site / Soil / pH** | Full sun, warmest non-flooding spot; thrives on sands, decomposed granite, clay, or limestone if well drained; highland subtropical cool/dry rest stimulates bloom; FL mature `-3.3 °C` (`26 °F`), CA `-6.7 °C` (`20 °F`), young killed `<= -4 °C` (`24 °F`); fails in cool summers (`13.9–14.4 °C`) | [^edis_white_sapote][^morton_white_sapote] |
| **Planting / Spacing / Propagules** | `>=7.6 m` (`25 ft`) from buildings/trees (lateral roots spread far past drip line); sow recalcitrant seed `<3 wk` for `'Pike'` stock; graft/bud warm season (`3–4 yr` to bear vs `7–8 yr` seedling; NZ uses air-layers; cuttings fail) | [^edis_white_sapote][^morton_white_sapote][^ctahr_fn49] |
| **Care / Pruning / Nutrition** | Citrus-style moderate N-P-K-Mg (`6-6-6` / `8-3-9`, no excessive adjacent lawn N); low water need once `>=4 yr`; head young California trees at `0.9 m` (`3 ft`) & cap height at `3.1–4.6 m` (`10–15 ft`) postharvest without stripping lower branches | [^edis_white_sapote][^morton_white_sapote] |
| **Diagnostics / Investigate** | Heavy flower drop / seedless pea-drop -> functionally female flowers, sterile pollen, or bee/pollinizer gap; raised brown corky peel splits -> white sapote **scab**; black bruised flesh spot + bitterness -> drop/thumb bruise; dark stem rot -> hand-twisting instead of clipping | [^edis_white_sapote][^morton_white_sapote][^ctahr_fn36] |
| **Harvest & Storage** | Pick firm mature (days before drop, CTAHR `3/4` ripe; avoid `'Pike'` `>1 mo` early) by **clipping with short stem stub** (stub detaches naturally when soft); foam-pad 1-layer trays; FL ripens `26–28 °C` then chills `7–14 d` vs CTAHR field chill / `20 °C` `14–21 d` Table 1 | [^edis_white_sapote][^morton_white_sapote][^ctahr_fn36] |
| **Safety / Toxins / Processing** | Thin skin often bitter/inedible & must be excluded; **1–5 seeds are poisonous** (`casimiroedine`, `N,N-dimethylhistamine`, `casimiroin`, fatally toxic raw per Morton); avoid syrup canning or plain frozen puree (USDA Albany found unsuitable) | [^edis_white_sapote][^morton_white_sapote] |
| **Sources / Gaps** | FL EDIS `HS1054`, Morton, GRIN, CTAHR `F_N-36`/`F_N-49`, and PMC food/peel/psyllid records (`sources/white-sapote-research.md`); cross-pollination S-allele charts & chilling-temperature reconciliation remain open | — |

<a id="white-sapote-subtropical-chill-limits"></a>
## Subtropical Climate Paradox & Woolly-Leaved Contrast

White sapote bridges citrus warmth and mild-winter chill differently from strictly lowland tropical sapotes: trees rely on a cool and/or dry period (`environmentally induced dormancy`) to trigger flowering once warmth or rain returns[^edis_white_sapote]. Mature Florida trees tolerate drops to `-3.3 °C` (`26 °F`), and acclimatized California trees survive `-6.7 °C` (`20 °F`, young trees killed at `-4 °C` / `24 °F`), thriving along coastal Southern California (`Apr–Oct` mean `~18 °C / 65 °F`) while **failing near San Francisco** (`Apr–Oct` mean `13.9–14.4 °C / 57–58 °F`) where summer heat is insufficient[^edis_white_sapote][^morton_white_sapote]. Growers also encounter woolly-leaved *Casimiroa tetrameria* (`yuy`), which has larger leaflets velvety-white underneath, 4-parted flowers, and knobby coarse fruit: Chandler judged it objectionably bitter in California and Morton notes it is less cold-hardy than *C. edulis*, yet South Florida growers sometimes prefer it for vigor and prolific double cropping[^morton_white_sapote][^edis_white_sapote].

<a id="white-sapote-pollination-and-grafting"></a>
## Root Extent, Grafting & Stigma-Abortion Pollination

Although trees look lush with glossy compound leaves, roots spread well past the canopy drip line (`plant >=7.6 m / 25 ft` from foundations, pavements, or heavy lawn fertilizer)[^edis_white_sapote]. Seeds must be sown within `3 weeks` of fruit extraction (often using vigorous `'Pike'` seedlings as rootstocks) and grafted or budded in summer because seedlings take `7–8 yr` vs `3–4 yr` for grafts, stem cuttings are very difficult to root (`NZ` growers occasionally succeed with air-layers)[^edis_white_sapote][^morton_white_sapote][^ctahr_fn49]. Crucially, flowers on some cultivars abort stigmas, carry sterile/scarce pollen, or behave functionally female; planting a pollinator partner (`'Suebelle'`, `'Wilson'`, `'Dade'`, `'Pike'`) alongside vigorous bee activity solves chronic premature fruit drop[^edis_white_sapote][^morton_white_sapote].

## Core Workflows

- **[Establish and Care for White Sapote](../procedures/establish-white-sapote.md)** — Avoiding rootbound containers, fresh `<3-wk` `'Pike'` rootstocks & warm-season grafting, `25 ft` spacing away from turf timers/heavy lawn N, California `0.9 m` heading vs Florida `3.1–4.6 m` postharvest topping, and cross-pollination setup.
- **[Harvest, Handle, and Troubleshoot White Sapote](../procedures/harvest-white-sapote.md)** — Mandatory short-stub stem clipping, single-layer foam cushioning to stop black bruise bitterness, FL `26–28 °C` ripening vs CTAHR field-cooling vs Table 1 `20 °C` discrepancies, scab/fruit-fly/scale triage, and toxic-seed/bitter-peel preparation rules.

<a id="white-sapote-clip-bruise-ripening"></a>
<a id="white-sapote-peel-seed-toxicity"></a>
## Harvest Fragility & Seed / Peel Safety

White sapote has **no hard rind shell** like sapodilla: thin green-to-golden peel bruises under slight finger pressure or ground fall, immediately blackening tissue and turning underlying flesh bitter[^edis_white_sapote][^morton_white_sapote]. Always clip fruits leaving a short stem stub (which detaches cleanly when ripe) rather than twisting by hand, cushion single-layer trays with foam, discard the bitter resinous skin, and **never eat, crush, or blend the `1–5` hard white seeds**—categorized as poisonous by UF/IFAS and documented to hold narcotic, hypotensive alkaloids (`casimiroedine`, `casimiroin`, `N-benzoyltyramine`, `N,N-dimethylhistamine`)[^edis_white_sapote][^morton_white_sapote].

[^grin_white_sapote]: USDA-ARS GRIN-Global Taxonomy, *Casimiroa edulis* La Llave & Lex. (Taxon 9292), https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9292
[^edis_white_sapote]: Crane, J.H. & Balerdi, C.F. (Nov 2005), *White Sapote Growing in the Home Landscape*, UF/IFAS Extension HS1054 (HS304), https://journals.flvc.org/edis/en/article/download/116115/114292
[^morton_white_sapote]: Morton, J.F. (1987), *White Sapote* (*Casimiroa edulis*), Fruits of Warm Climates, Purdue NewCROP, https://hort.purdue.edu/newcrop/morton/white_sapote.html
[^ctahr_fn36]: Love, K., Chen, N., & Paull, R.E. (July 2014), *Harvest and Postharvest Tips*, UH-CTAHR F_N-36, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
[^ctahr_fn49]: Love, K. et al. (July 2017), *Tropical Fruit Tree Propagation Guide*, UH-CTAHR F_N-49, https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^pmc_white_sapote_peel_seed]: Elkady, W.M. et al. (2017), *Chemical Profile and Biological Activity of Casimiroa Edulis Non-Edible Fruit's Parts*, PMC5788222, https://pmc.ncbi.nlm.nih.gov/articles/PMC5788222/
[^pmc_white_sapote_yoghurt]: Shalaby, A.S. et al. (2022), *Physicochemical, functional and sensory properties of probiotic yoghurt flavored with white sapote fruit (Casimiroa edulis)*, PMC9304470, https://pmc.ncbi.nlm.nih.gov/articles/PMC9304470/
[^pmc_white_sapote_psyllid]: *Does the African Citrus psyllid, Trioza erytreae, Represent a Phytosanitary Threat to the Citrus Industry in Mexico?* (2021), PMC8156214, https://pmc.ncbi.nlm.nih.gov/articles/PMC8156214/
