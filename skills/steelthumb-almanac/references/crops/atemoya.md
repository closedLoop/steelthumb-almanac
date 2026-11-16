---
type: Crop
title: 'Atemoya (Annona x atemoya Mabb.): Hybrid Subtropical Growing Profile'
description: 'Inter-specific cherimoya x sugar apple hybrid combining cool-subtropical flavor with wider warm-subtropical adaptability, requiring cultivar-specific pollination and pruning, carpel-gap harvest before splitting, and toxic-seed exclusion.'
status: draft
sources:
  - id: grin-atemoya
    title: 'USDA-ARS GRIN-Global: Annona x atemoya Mabb. Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=454936
  - id: ifas-hs64
    title: 'UF/IFAS EDIS HS64: Atemoya Growing in the Florida Home Landscape'
    resource: https://journals.flvc.org/edis/en/article/download/116069/114252
  - id: ifas-hs1499
    title: 'UF/IFAS EDIS HS1499 (2026): Tropical Fruit Environmental Stress Matrix'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: qld-african-pride
    title: 'George & Nissen (2002) Queensland DPI / CSIRO: Tree Size and Vigour Control in Custard Apple cv. African Pride'
    resource: https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf
  - id: morton-atemoya
    title: 'Morton (1987) Fruits of Warm Climates: Atemoya'
    resource: https://hort.purdue.edu/newcrop/morton/atemoya.html
  - id: ctahr-fn38
    title: 'Paull & Chen (2014) UH-CTAHR F_N-38: Atemoya Postharvest Handling and Chilling Limits'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf
  - id: pmc-atemoya-crack
    title: 'Chen et al. (2019): Postharvest Fruit Splitting and Maturation Chemistry in African Pride Atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/
  - id: pmc-atemoya-chem
    title: 'Al Kazman et al. (2020): Phytochemistry, Esters, and Toxicity of Annona atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: atemoya-hybrid-range
      kind: descriptive
      statement: 'Atemoya (Annona x atemoya Mabb., an F1-derived hybrid of Annona cherimola x Annona squamosa first bred in Florida by P. J. Wester in 1907-1908) adapts across warmer, more humid subtropical lowlands than cherimoya and cooler frost-margin zones than strictly tropical soursop, thriving at 65 to 86 degrees F (18 to 30 degrees C) with bloom optimal near 22 to 32 degrees C and >=70% relative humidity.'
      applicability:
        conditions: 'Frost-free to mild-freeze warm subtropical regions such as South Florida, coastal Queensland, Israel, and Taiwan.'
      quantity:
        property: optimal_growing_temperature
        unit: degC
        min: 18
        max: 30
      evidence:
        - source_id: grin-atemoya
          relation: supports
          locator: 'Hybrid formula A. cherimola x A. squamosa'
        - source_id: morton-atemoya
          relation: supports
          locator: '1907-1908 Wester breeding history and lowland subtropical range'
        - source_id: ifas-hs1499
          relation: supports
          locator: 'Table 1 optimal 65-86 F temperature, freeze, and heat limits'
        - source_id: ifas-hs64
          relation: supports
          locator: '72-90 F and >=70% RH bloom requirement'
    - id: atemoya-cultivar-pollination-split
      kind: recommendation
      statement: 'Choose cultivars and pollination effort by climate: Gefner sets reliably without mandatory hand pollination in humid South Florida, whereas African Pride (Kaller) and Bradley set scant asymmetrical fruit without morning hand brushwork or nitidulid beetle attraction, and Page produces heavy crops that tend to split on the tree.'
      applicability:
        conditions: 'Subtropical home orchards and commercial blocks across Florida and Australia.'
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: 'Cultivar table (Gefner self-setting vs African Pride/Bradley vs Page splitting)'
        - source_id: ifas-garden-annona
          relation: supports
          locator: 'Florida backyard cultivar guidance'
        - source_id: pmc-atemoya-chem
          relation: supports
          locator: 'Global cultivar catalog (African Pride, Gefner, Pink''s Mammoth, Hillary White)'
    - id: atemoya-pruning-vigor-conflict
      kind: recommendation
      statement: 'Reconcile regional pruning advice by cultivar vigor and rootstock: Florida HS64 cuts back one-third to one-half of long shoots at March budbreak to hold 2.4 to 3.7 m canopies, whereas Queensland trials on vigorous African Pride show severe summer pruning or heavy heading flushes excess regrowth that cuts floral initiation and worsens woodiness and brown pulp unless controlled via dwarfing sugar-apple interstocks and moderate dormant pruning.'
      applicability:
        conditions: 'Vigorous bearing canopies managed under Florida vs Queensland subtropical pressures.'
      quantity:
        property: maintained_tree_height
        unit: m
        min: 2.4
        max: 3.7
      evidence:
        - source_id: ifas-hs64
          relation: supports
          locator: '8-12 ft canopy maintenance and March 1/3-1/2 shoot cutback'
        - source_id: qld-african-pride
          relation: qualifies
          locator: 'Severe pruning regrowth, woodiness/brown pulp increase, and interstock vigor control'
    - id: atemoya-carpel-gap-harvest-and-cold
      kind: recommendation
      statement: 'Harvest atemoya firm when dark green turns pale yellow-green with white-to-bluish bloom, carpel scales smooth, and creamy yellow shows in expanding inter-carpel spaces (before on-tree or ambient Day 2-3 ethylene-driven radial splitting); hold unripe fruit at 10 to 13 degrees C (never below 10 degrees C) and refrigerate only after full softening.'
      applicability:
        conditions: 'Commercial and home postharvest handling.'
      quantity:
        property: safe_unripe_storage_temp
        unit: degC
        min: 10
        max: 13
      evidence:
        - source_id: ctahr-fn38
          relation: supports
          locator: '10-13 C unripe storage at 90-95% RH, <10 C chilling injury, 100-300 uL/kg/h ethylene'
        - source_id: pmc-atemoya-crack
          relation: supports
          locator: '80% harvest index (~10% SSC), 3-4 d ambient ripening to 25% TSS, Day 2-3 splitting'
        - source_id: ifas-hs64
          relation: supports
          locator: 'Carpel-gap yellow harvest cue and 2-4 d ripe refrigeration'
    - id: atemoya-seed-and-acetogenin-safety
      kind: descriptive
      statement: 'Separate and discard every bitter black atemoya seed intact before eating or pureeing: while ripe fruit aroma comes largely from methyl and ethyl esters, atemoya seeds and leaves carry toxic alkaloids and annonaceous acetogenins (including bullatacin and parent-taxa annonacin) requiring strict seed exclusion, eye protection from crushed seeds, and avoidance of Annonaceae leaf infusions.'
      applicability:
        conditions: 'Fresh consumption, desserts, smoothies, and domestic fruit processing.'
      evidence:
        - source_id: pmc-atemoya-chem
          relation: supports
          locator: '94% pulp aroma esters vs seed/leaf acetogenins (bullatacin) and alkaloids'
        - source_id: morton-atemoya
          relation: supports
          locator: 'Seed toxicity and alkaloid cautions'
        - source_id: pmc-cap-dose
          relation: qualifies
          locator: 'Cumulative Annonaceae tea and chronic acetogenin neurotoxicity context'
---
# Atemoya (*Annona × atemoya* Mabb.)

Atemoya (*Annona × atemoya* Mabb.) is a deliberate interspecific hybrid between upland [cherimoya](cherimoya.md) (*A. cherimola*) and lowland [sugar apple](sugar-apple.md) (*A. squamosa*), first created in 1907–1908 by P. J. Wester and selected further in Florida, Queensland, and Palestine.[^grin-atemoya][^morton-atemoya][^pmc-atemoya-chem] Unpruned trees reach roughly 9–10 m (`~30 ft`), yet pruned backyard canopies stay compact (`2.4–3.7 m`) while yielding creamy, low-seed custard flesh richer in pineapple-vanilla esters (`94%` methyl/ethyl butanoate and hexanoate) than sugar apple.[^ifas-hs64][^pmc-atemoya-chem]

<a id="atemoya-hybrid-range"></a>
## Where Atemoya Fits Climatically

Atemoya bridges the thermal gap across its family: unlike cool-Andean [cherimoya](cherimoya.md) (which drops blossoms in humid lowlands and heat waves) and strictly equatorial [soursop](soursop.md) (damaged under ~10–15 °C), atemoya grows best between **65 and 86 °F (18–30 °C)**, blooms cleanly near **22–32 °C at ≥70% relative humidity** after a dry winter rest, and on mature trunks briefly survives mild frosts around **24–26 °F (-4.4 to -3.3 °C)** before lethal wood kill at `<=24 °F` (`28–29 °F / -2 °C` on young trees).[^ifas-hs64][^ifas-hs1499]

## Quick Reference

| Aspect | Practical Standard | Source Anchor |
| :--- | :--- | :--- |
| **Material** | *Annona × atemoya* Mabb. (`'Gefner'` self-setting in FL; `'African Pride'`/`'Kaller'`; `'Bradley'`; `'Page'` split-prone; `'Hillary White'`) | [^grin-atemoya][^ifas-hs64][^pmc-atemoya-chem] |
| **Site / Soil / Rootstock** | Full sun, wind-protected, flood-free sand to calcareous rockland; Fe-EDDHA + foliar Zn/Mn/B on high pH; pond apple incompatible direct; *A. squamosa* interstock dwarfs & cuts disorders | [^ifas-hs64][^ifas-hs1499][^qld-african-pride] |
| **Planting / Spacing / Propagules** | Grafted trees; FL standard `7.6–9.1 m (25–30 ft)` (mound `0.6–0.9 m` if damp); QLD commercial `<400 trees/ha` (`6 × 8 m`), tighter only with dwarfing interstock | [^ifas-hs64][^qld-african-pride] |
| **Care / Pruning / Pollination** | March budbreak `1/3–1/2` cut in FL (`2.4–3.7 m`), vs light dormant pruning on vigorous `'African Pride'`; morning hand-brush where natural set is `0–3%` (except FL `'Gefner'`) | [^ifas-hs64][^qld-african-pride] |
| **Diagnostics / Investigate** | **Mummies / small round exit holes**: *Bephratelloides* seed borer. **Firm brown internal specks/hard flesh**: `'woodiness'`/`'brown pulp'` on vigorous roots. **Peduncle split on `'Page'`/`'African Pride'`**: harvest delay or excess ethylene | [^ifas-hs64][^qld-african-pride][^pmc-atemoya-crack] |
| **Harvest & Postharvest** | Pick firm at 80% maturity (`~10% SSC`) as skin pales with bluish bloom and creamy-yellow inter-carpel gaps widen; ripen `3–4 d` ambient (`~25% TSS`), store unripe `10–13 °C` (never `<10 °C`) | [^ifas-hs64][^ctahr-fn38][^pmc-atemoya-crack] |
| **Safety / Toxins / Lookalikes** | Discard bitter black seeds unchewed (acetogenins incl. bullatacin + alkaloids); keep sap from eyes; avoid *Annona* leaf teas | [^pmc-atemoya-chem][^morton-atemoya][^pmc-cap-dose] |
| **Sources / Gaps** | Needs region-calibrated `'Gefner'` vs `'African Pride'` pruning trials outside South FL and SE Queensland; local *Nitidulidae* beetle bait longevity | [Research notes](../sources/atemoya-research.md) |

## Cultivation & Workflow

<a id="atemoya-pruning-vigor-conflict"></a>
Rootstock choice and canopy management must stay calibrated to cultivar vigor: sugar-apple seedling rootstocks reduce tree size compared with vigorous atemoya seedlings in Florida, whereas Queensland research resolves bacterial wilt (`*Pseudomonas*`) and vigor disorders (`'woodiness'` / `'brown pulp'`) on `'African Pride'` by inserting *A. squamosa* as a **dwarfing interstock** on cherimoya roots and avoiding heavy summer heading cuts.[^ifas-hs64][^qld-african-pride] Follow [Establish and Prune Atemoya](../procedures/establish-atemoya.md) for rootstock compatibility, Florida vs Queensland pruning schedules, calcareous Fe/Zn/Mn/B nutrition, and mounding.

<a id="atemoya-cultivar-pollination-split"></a>
Atemoya displays **protogynous dichogamy** (female stigma open Day 1 before Day 2 afternoon anther shed — watch for a well-known editorial slip in UF/IFAS `HS64` prose that accidentally prints `"protandry"` right beside Table 3 confirming female-first sequence).[^ifas-hs64] While `'Gefner'` frequently sets satisfactorily on its own in humid South Florida, `'African Pride'` and `'Bradley'` drop to **0–3%** natural set without sap beetles (*Nitidulidae*) or manual morning brushwork reaching **~50%**.[^ifas-hs64][^ifas-garden-annona] Follow [Hand-Pollinate Atemoya Flowers](../procedures/pollinate-atemoya.md) for cultivar selection, morning pollen brushing, and nitidulid pheromone trapping.

<a id="atemoya-carpel-gap-harvest-and-cold"></a>
Do not pick late or refrigerate green fruit hard: harvest when dark green fades to **yellow-green with a whitish/bluish surface bloom** and **creamy yellow widens between smooth carpels** — picking slightly before full tree-ripeness avoids pre-harvest splitting (`'Page'`) and Day 2–3 postharvest peduncle cracking (`'African Pride'`) driven by massive **100–300 µL/kg/h** climacteric ethylene output.[^ifas-hs64][^ctahr-fn38][^pmc-atemoya-crack] Keep unripe fruit at **10–13 °C** (`90–95% RH`) because `<10 °C` turns skin and flesh gray-brown.[^ctahr-fn38] Follow [Harvest and Ripen Atemoya](../procedures/harvest-atemoya.md) for bagging *Bephratelloides* borers, ethylene cracking prevention, and storage limits.

<a id="atemoya-seed-and-acetogenin-safety"></a>
## Safety: Seeds and Acetogenins

Treat seeds and leaves with the same caution required across [cherimoya](cherimoya.md), [sugar apple](sugar-apple.md), and [soursop](soursop.md): spit out or pick out every hard dark seed before eating or blending so toxic **alkaloids** and complex-I inhibitor **acetogenins** (including `bullatacin` isolated from *A. atemoya* and `annonacin` shared across parental *Annona* species) are never chewed, pulverized into purees, rubbed into eyes, or concentrated into homemade leaf teas.[^pmc-atemoya-chem][^morton-atemoya][^pmc-cap-dose]

## Linked Resources

- [Establish and Prune Atemoya](../procedures/establish-atemoya.md)
- [Hand-Pollinate Atemoya Flowers](../procedures/pollinate-atemoya.md)
- [Harvest, Ripen, and Store Atemoya](../procedures/harvest-atemoya.md)
- [Atemoya Research Notes](../sources/atemoya-research.md)

## References

[^grin-atemoya]: USDA-ARS GRIN-Global Taxonomy — *Annona × atemoya* Mabb. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=454936)
[^ifas-hs64]: Crane et al. (2005), UF/IFAS EDIS HS64 — Atemoya Growing in the Florida Home Landscape (https://journals.flvc.org/edis/en/article/download/116069/114252)
[^ifas-hs1499]: UF/IFAS EDIS HS1499 (2026) — Tropical Fruit Environmental Stress Matrix (https://journals.flvc.org/edis/en/article/download/139202/146093)
[^ifas-garden-annona]: UF/IFAS Gardening Solutions — Atemoya (https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/)
[^qld-african-pride]: George & Nissen (2002), Queensland DPI / CSIRO — Tree Size and Vigour Control in Custard Apple cv. *African Pride* (https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf)
[^morton-atemoya]: Morton (1987), *Fruits of Warm Climates* — Atemoya (https://hort.purdue.edu/newcrop/morton/atemoya.html)
[^ctahr-fn38]: Paull & Chen (2014), UH–CTAHR F_N-38 — Atemoya Postharvest Handling (https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf)
[^pmc-atemoya-crack]: Chen et al. (2019), *BMC Plant Biology* — Postharvest Fruit Cracking in *African Pride* Atemoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/)
[^pmc-atemoya-chem]: Al Kazman et al. (2020), *Molecules* — Phytochemistry and Toxicity of *Annona atemoya* (https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae Exposure and Atypical Parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)
