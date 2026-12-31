---
type: Procedure
title: "Harvest, Dry, and Separate Carob Pods"
status: draft
sources:
  - id: icraf_carob
    title: "World Agroforestry (Orwa et al. 2009): Ceratonia siliqua Agroforestree Database"
    resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF
  - id: pmc_carob_drying
    title: "Benkovic et al. 2016 (PMC5253987): Assessment of Drying Characteristics and Texture of Carob Pods and Seeds"
    resource: https://hrcak.srce.hr/en/file/250766
  - id: fao_carob_gum
    title: "FAO/WHO JECFA 2008: Carob Bean Gum Chemical and Technical Assessment"
    resource: https://www.fao.org/fileadmin/templates/agns/pdf/jecfa/cta/69/Carob_bean_gum.pdf
  - id: pmc_carob_future
    title: "Martins-Loucao et al. 2024 (PMC11085513): Carob - A Mediterranean Resource for the Future"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/
  - id: pmc_carob_review
    title: "Dahmani et al. 2023 (PMC10537686): Exploring Carob (Ceratonia siliqua L.) Characteristics and Phytochemistry"
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/
  - id: morton_carob
    title: "Purdue NewCROP (Morton 1987): Carob"
    resource: https://www.hort.purdue.edu/newcrop/morton/carob.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: harvest
  relations:
    - predicate: applies_to
      target: /crops/carob.md
  claims:
    - id: harvest-carob-before-rain
      kind: recommendation
      statement: Gather mature dark-brown, leathery carob pods in dry late summer to early autumn before seasonal rains wet the sugar-rich pods on trees or ground and trigger mold and fermentation, while beating or picking selectively to avoid snapping emerging September-November blossom racemes.
      evidence:
        - source_id: pmc_carob_future
          relation: supports
          locator: Autumn rain yield and pod quality degradation
        - source_id: morton_carob
          relation: supports
          locator: Pre-rain dry pod harvest and blossom preservation
        - source_id: icraf_carob
          relation: supports
          locator: Concurrent Sept-Nov bloom on old wood
    - id: harvest-carob-dry-8-percent
      kind: descriptive
      statement: Benković et al. mention drying pods to around 8% moisture in their introduction to commercial
        processing.
      quantity:
        property: reported_processing_moisture
        value: 8
        unit: '%'
        basis: Approximate introductory figure; wet/dry basis not specified in that passage. Not a safe-storage
          acceptance limit.
      evidence:
      - source_id: pmc_carob_drying
        relation: supports
        locator: Introduction, printed page 433; distinguish from Drying experiment on pages 433–434
      applicability:
        conditions: Background description in a 2016 drying study; not a validated home-storage safety
          endpoint.
    - id: harvest-carob-kibble-separation
      kind: recommendation
      statement: Separate dried pods mechanically by kibbling into the sugar-rich pulp fraction (80-90% of pod mass, milled and roasted into carob flour/cocoa substitute) and the intact hard seed kernels (10-20% by mass), never attempting to grind unseparated stony seeds with culinary pulp flour.
      evidence:
        - source_id: pmc_carob_drying
          relation: supports
          locator: 80-90% pulp vs 10-20% seed mass and kibbling separation step
        - source_id: pmc_carob_future
          relation: supports
          locator: De-seeding/kibbling workflow and distinct pulp vs seed applications
    - id: harvest-carob-lbg-endosperm
      kind: descriptive
      statement: Commercial locust bean gum (carob bean gum, E410) is processed separately from carob pulp flour by dehusking the separated hard seeds (dilute sulfuric acid or thermal-mechanical peeling), eliminating the high-protein germ (embryo), and milling and screening the white galactomannan endosperm (~20 kg pure gum per 100 kg seeds).
      evidence:
        - source_id: fao_carob_gum
          relation: supports
          locator: Acid/thermal dehusking, germ removal, and endosperm LBG milling
        - source_id: icraf_carob
          relation: supports
          locator: ~20 kg pure dry gum per 100 kg seeds and galactomannan chemistry
        - source_id: pmc_carob_future
          relation: supports
          locator: Seed embryo caroubin (gluten substitute) distinct from E410 endosperm
    - id: harvest-carob-pod-diagnostics
      kind: recommendation
      statement: Inspect harvested and drying pods for entry holes and webbing of carob moth (Myelois ceratoniae), stunted pod distortion from carob midge (Asphondylia spp.), and white powdery patches of Oidium ceratoniae mildew, discarding infested, rain-stained, or fermented pods before milling.
      evidence:
        - source_id: icraf_carob
          relation: supports
          locator: Carob moth, midge, and Oidium powdery mildew diagnostics on pods
        - source_id: pmc_carob_review
          relation: supports
          locator: Condensed tannins and pod quality variability
---

# Harvest, Dry, and Separate Carob Pods

Applies to [Carob](../crops/carob.md).

## Timing dry-pod harvest while protecting autumn bloom

<a id="harvest-carob-before-rain"></a>Harvest pods roughly one year after bloom once pods have dried from green to tough, wrinkled dark brown (10–30 cm long) [^icraf_carob]. Complete harvest during dry late-summer or early-autumn weather **before first autumn rains**, because wetted 48–56%-sugar pods quickly sour, ferment, and mold both on branches and on the orchard floor [^pmc_carob_future] [^morton_carob] [^icraf_carob]. When knocking pods onto tarps with light poles or picking by hand, work carefully around branches and trunks older than 2 years so active September–November blossom racemes—which set the following year's harvest—are not bruised or knocked off [^icraf_carob] [^morton_carob].

## Drying evidence and unresolved storage endpoint

<a id="harvest-carob-dry-8-percent"></a>
Benković et al. mention drying pods to around 8% moisture in their introduction to commercial processing.[^pmc_carob_drying]

That introductory figure does not establish a universal threshold above which pods rapidly mold, or a guarantee of shelf stability below it. The experiment studied drying behaviour, not microbiological storage acceptance. Its laboratory oven conditions must not be presented as a validated household drying schedule. The retained anchor identifies the corrected claim for existing links.

Before planning storage, obtain a validated method for the actual pod form, moisture measurement basis, equipment, packaging and intended storage conditions. Record the chosen method and measurements; do not infer acceptance from appearance or elapsed drying time alone. A complete home drying/storage route remains unresolved. [Source inspection](../sources/carob-research.md#drying-evidence-correction).

## Kibbling separation: pod pulp flour vs. locust bean gum seed

<a id="harvest-carob-kibble-separation"></a>Process dry pods strictly by **kibbling** (coarse crushing and screening) rather than grinding whole unseeded pods—the flat, shiny 8-to-10-mm hard seeds must be separated cleanly from the sweet pulp to protect culinary grain mills and teeth [^pmc_carob_drying] [^pmc_carob_future] [^icraf_carob]:

- **Carob pulp / kibble fraction (80–90% of pod weight):** Contains 48–56% sugars and zero caffeine or theobromine; roasted and finely ground for sweet cocoa-substitute baking flour (`46%` sugar, `7%` protein in powder form) or steeped in water for traditional carob syrup and fermentations [^icraf_carob] [^pmc_carob_drying] [^pmc_carob_future].

<a id="harvest-carob-lbg-endosperm"></a>- **Carob seed / locust bean gum (LBG, E410, 10–20% of pod weight):** Seeds separated during kibbling undergo industrial dehusking (using thermal-mechanical cracking or dilute sulfuric acid to remove the hard brown seed coat), splitting and sifting away the yellow protein-rich **embryo/germ** (rich in B vitamins and water-insoluble `caroubin` protein), and milling the white translucent **endosperm** into **locust bean gum**—high-molecular-weight galactomannans yielding roughly 20 kg of pure gum per 100 kg of clean seeds for thickening ice cream, sauces, and dairy gels [^fao_carob_gum] [^pmc_carob_future] [^icraf_carob]. Home-scale growers lacking seed-endosperm equipment should screen out intact hard seeds for nursery rootstock propagation (orthodox dry storage at 5°C keeps viability up to 5 years) and mill only seed-free dried pulp [^icraf_carob].

## Postharvest culling diagnostics

<a id="harvest-carob-pod-diagnostics"></a>Sort pods before dry storage: cull pods showing larval frass and tunnels from **carob moth (*Myelois ceratoniae*)**, dwarfed early-galled pods from **carob midge (*Asphondylia* spp.)**, or powdery white **mildew (*Oidium ceratoniae*)** lesions [^icraf_carob]. Reject soft, damp, off-odor, or tannin-bitter unripe green-brown pods prior to flour grinding [^pmc_carob_drying] [^pmc_carob_review].

[^icraf_carob]: World Agroforestry (Orwa et al. 2009): *Ceratonia siliqua Agroforestree Database* (https://apps.worldagroforestry.org/treedb/AFTPDFS/Ceratonia_siliqua.PDF)
[^pmc_carob_drying]: Benkovic et al. 2016 (PMC5253987): *Assessment of Drying Characteristics and Texture in Relation with Micromorphological Traits of Carob (Ceratonia siliqua L.) Pods and Seeds* (https://hrcak.srce.hr/en/file/250766)
[^fao_carob_gum]: FAO/WHO JECFA 2008: *Carob Bean Gum Chemical and Technical Assessment* (https://www.fao.org/fileadmin/templates/agns/pdf/jecfa/cta/69/Carob_bean_gum.pdf)
[^pmc_carob_future]: Martins-Loucao et al. 2024 (PMC11085513): *Carob: A Mediterranean Resource for the Future* (https://pmc.ncbi.nlm.nih.gov/articles/PMC11085513/)
[^pmc_carob_review]: Dahmani et al. 2023 (PMC10537686): *Exploring Carob (Ceratonia siliqua L.): A Comprehensive Assessment...* (https://pmc.ncbi.nlm.nih.gov/articles/PMC10537686/)
[^morton_carob]: Purdue NewCROP (Morton 1987): *Carob* (https://www.hort.purdue.edu/newcrop/morton/carob.html)
