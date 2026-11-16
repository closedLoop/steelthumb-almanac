---
type: Procedure
title: "Thin, Harvest, and Cure Asian Persimmon"
status: draft
sources:
  - id: ctahr_persimmon
    title: "University of Hawaii CTAHR: Persimmon (CFS-PERS-3A)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-PERS-3A.pdf
  - id: ucdavis_persimmon
    title: "UC Davis Fruit & Nut Research: Persimmon Crop Profile"
    resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf
  - id: ucce_stanislaus_persimmon
    title: "UCCE Stanislaus County: Persimmon Care"
    resource: https://ucanr.edu/sites/default/files/2011-06/111656.pdf
  - id: uf_nfrec_persimmon
    title: "UF/IFAS NFREC: Persimmon, a Profitable Alternative Tree Fruit Crop for Florida and the Southeast"
    resource: https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/
  - id: morton_persimmon
    title: "Purdue NewCROP (Morton 1987): Japanese Persimmon"
    resource: https://www.hort.purdue.edu/newcrop/morton/japanese_persimmon.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: harvest
  relations:
    - predicate: applies_to
      target: /crops/persimmon-asian.md
  claims:
    - id: harvest-kaki-thin-and-prop
      kind: recommendation
      statement: Hand-thin excess fruit after natural early summer drop and prop heavy fruiting limbs before harvest sizing to curb biennial alternate bearing and prevent brittle scaffold breakage.
      evidence:
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: Thinning heavy sets for biennial bearing and limb safety
        - source_id: ctahr_persimmon
          relation: supports
          locator: Alternate bearing prevention and branch propping
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Thinning overloaded shoots
    - id: harvest-kaki-calyx-clip
      kind: recommendation
      statement: Harvest persimmons at full orange-red cultivar color by clipping the short stem cleanly right above the green 4-lobed calyx rather than pulling or twisting fruit from the shoot.
      evidence:
        - source_id: ctahr_persimmon
          relation: supports
          locator: Clipping with short stem and intact calyx to prevent tearing
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Hand clipping practices to preserve calyx
    - id: harvest-kaki-pcna-handling
      kind: recommendation
      statement: Market or serve PCNA cultivars such as Fuyu and Jiro while crisp and firm, storing briefly at room temperature or extending crispness under refrigeration.
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Non-astringent Fuyu crisp consumption and cold storage
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: PCNA crisp fresh eating window
    - id: harvest-kaki-pca-softening
      kind: recommendation
      statement: Cure or fully soften firm PCA cultivars such as Hachiya before raw consumption by holding at room temperature until jelly-soft, freezing for 24 to 48 hours and thawing, treating with CO2 or ethanol vapor, or peeling firm fruit for drying.
      quantity:
        property: freezer softening duration
        min: 24
        max: 48
        unit: hours
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Hachiya 24-48 hr freezer softening, refrigeration, and drying
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Commercial CO2 and ethanol de-astringency
        - source_id: morton_persimmon
          relation: supports
          locator: Historical alcohol/CO2/ethylene curing and hoshigaki drying
    - id: harvest-kaki-investigate-calyx-pests
      kind: recommendation
      statement: Lift the persistent green calyx when inspecting blemished fruit at picking to check for ant-protected mealybugs or scale versus abiotic sunburn dark spots that shorten storage life.
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Mealybugs/scale ant mutualism and sunburn storage loss
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Insects sheltering under the persistent calyx
---

# Thin, Harvest, and Cure Asian Persimmon

Applies to [Asian persimmon](../crops/persimmon-asian.md).

## Fruit thinning and limb support

<a id="harvest-kaki-thin-and-prop"></a>Wait for the initial post-bloom and early-summer fruit drop to settle, then hand-thin remaining clusters on overloaded shoots to improve fruit size, reduce biennial alternate bearing, and keep heavy fruiting wood from snapping; brace heavily loaded lateral scaffolds with padded props ahead of late-season sizing [^uf_nfrec_persimmon] [^ctahr_persimmon] [^ucdavis_persimmon].

## Calyx-clip harvest technique

<a id="harvest-kaki-calyx-clip"></a>Pick once fruit show uniform cultivar color and no green cast remains on the shoulders; always sever the fruiting pedicel cleanly with sharp clippers just above the 4-lobed calyx, keeping the calyx attached and flush-trimming any protruding stub so stem ends do not puncture neighboring fruit in field lugs [^ctahr_persimmon] [^ucdavis_persimmon]. Never twist or yank persimmons off the twig because tearing the calyx exposes flesh to decay and breaks brittle 1-year-old spurs [^ctahr_persimmon].

## PCNA crisp handling vs. PCA curing

<a id="harvest-kaki-pcna-handling"></a>Separate harvested lots strictly by cultivar group before storage or kitchen use: non-astringent **PCNA** varieties (`Fuyu`, `Jiro`, `Izu`) are ready immediately while crisp and firm, hold well in cool refrigeration to preserve crunch, and do not require de-astringency [^ucce_stanislaus_persimmon] [^uf_nfrec_persimmon].

<a id="harvest-kaki-pca-softening"></a>Treat firm **PCA** (`Hachiya`, `Tanenashi`, `Saijo`) or unpollinated **PVNA** lots before raw eating because soluble tannins cause severe puckering until cleared: ripen whole fruit at room temperature until uniformly custard-soft, freeze whole firm fruit for 24 to 48 hours to rupture tannin cells and soften upon thawing, apply controlled CO2 or ethanol vapor treatments to keep fruit crisp while polymerizing tannins, or peel and dry firm-picked astringent fruit (`hoshigaki` / sliced dried persimmon), which concentrates sweetness as astringency disappears [^ucce_stanislaus_persimmon] [^ucdavis_persimmon] [^morton_persimmon]. Refrigerated whole `Hachiya` store at least 1 month firm and 6 to 8 months frozen once peeled/pulped [^ucce_stanislaus_persimmon].

## Harvest-time diagnostics

<a id="harvest-kaki-investigate-calyx-pests"></a>Inspect culled or scarred fruit carefully: honeydew and white cottony insects tucked under the 4-lobed calyx signal ant-tended mealybugs or scale (manage by excluding ants from trunks), whereas sunken dark necrotic patches on sun-exposed shoulders reflect sunburn injury that remains edible but shrinks and spoils rapidly in storage [^ucce_stanislaus_persimmon] [^ucdavis_persimmon].

[^ctahr_persimmon]: University of Hawaii CTAHR: *Persimmon (CFS-PERS-3A)* (https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/CFS-PERS-3A.pdf)
[^ucdavis_persimmon]: UC Davis Fruit & Nut Research: *Persimmon Crop Profile* (https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf)
[^ucce_stanislaus_persimmon]: UCCE Stanislaus County: *Persimmon Care* (https://ucanr.edu/sites/default/files/2011-06/111656.pdf)
[^uf_nfrec_persimmon]: UF/IFAS NFREC: *Persimmon: A Profitable Alternative Tree Fruit Crop for Florida and the Southeast* (https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/)
[^morton_persimmon]: Purdue NewCROP (Morton 1987): *Japanese Persimmon* (https://www.hort.purdue.edu/newcrop/morton/japanese_persimmon.html)
