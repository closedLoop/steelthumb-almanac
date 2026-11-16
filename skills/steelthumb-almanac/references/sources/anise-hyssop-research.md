---
type: Source
title: 'Anise Hyssop Source Notes and Evidence Summary'
description: 'Verified primary taxonomic, extension horticulture, herb postharvest, and phytochemical safety sources consulted for Agastache foeniculum.'
status: draft
sources:
  - id: itis-agastache
    title: 'ITIS Report: Agastache foeniculum (TSN 32440)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32440
  - id: uw-anise-hyssop
    title: 'UW-Madison Horticulture Extension: Anise Hyssop, Agastache foeniculum'
    resource: https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/
  - id: ncsu-anise-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Agastache foeniculum'
    resource: https://plants.ces.ncsu.edu/plants/agastache-foeniculum/
  - id: pfaf-anise-hyssop
    title: 'Plants For A Future: Agastache foeniculum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: rhs-edible-flowers
    title: 'RHS Gardening: Edible Flowers Harvesting and Safety'
    resource: https://www.rhs.org.uk/herbs/edible-flowers
  - id: pmc-alkenylbenzenes
    title: 'Alkenylbenzenes in Foods: Agastache foeniculum Essential Oil & Toxicology (PMC10255789)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10255789/fullTextXML
  - id: pmc-agastache-polyphenols
    title: 'Biological Properties and Polyphenols of Agastache Species (PMC10459224)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10459224/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-taxonomy-verified
      kind: descriptive
      statement: 'ITIS TSN 32440 establishes Agastache foeniculum (Pursh) Kuntze (syn. A. anethiodora, family Lamiaceae) as an accepted native North American species distinct from Hyssopus officinalis and Pimpinella anisum.'
      evidence:
        - source_id: itis-agastache
          relation: supports
          locator: Taxonomic status, synonymy, and continental North American origin
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Distinction from Hyssopus officinalis and Agastache rugosa cultivars
    - id: source-extension-cultivation
      kind: descriptive
      statement: 'UW-Madison and NC State Extension guides document full-sun sharp-drainage establishment, 1-3 ft spread, Zones 3a-8b vs 4a-8b adaptation, crown rot in wet soils, powdery mildew/rust risks, and deadheading vs self-seeding management.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Full-article description, culture, cultivars, and propagation guidance
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Cultural Conditions, Dimensions, Zones, and Problems tables
        - source_id: pfaf-anise-hyssop
          relation: qualifies
          locator: Ernest Small < -25 C hardiness correction and slug grazing note
    - id: source-harvest-postharvest
      kind: descriptive
      statement: 'Purdue HO-28, RHS edible-flower guidance, and UW-Madison define pre-lignification leaf/floret collection, timing split between pre-bloom and just-past-bloom drying cuts, clean pesticide-free flower sourcing, and dry shade preservation without room-temperature oil storage.'
      evidence:
        - source_id: purdue-ho28
          relation: supports
          locator: Perennial herb harvest, drying, and botulism-oil warning sections
        - source_id: rhs-edible-flowers
          relation: supports
          locator: Pesticide waiting period, morning harvest, salt-rinse and pollen cautions
        - source_id: uw-anise-hyssop
          relation: qualifies
          locator: Just-past-full-bloom oil peak for drying
    - id: source-phytochemistry-safety
      kind: descriptive
      statement: 'Peer-reviewed reviews in EuropePMC (PMC10255789, PMC10459224) establish estragole (40-93%) and chemotype-dependent methyleugenol (0.2-44%) concentrations alongside polyphenolics and justify moderate culinary use rather than essential-oil ingestion.'
      evidence:
        - source_id: pmc-alkenylbenzenes
          relation: supports
          locator: Agastache foeniculum chemotypes, hepatic bioactivation, and EU Reg 1334/2008 limits
        - source_id: pmc-agastache-polyphenols
          relation: supports
          locator: Phenolic acids and flavonoid constituents of A. foeniculum
---

# Anise Hyssop (*Agastache foeniculum*) Research Notes

This source sheet indexes the primary botanical, university extension, and peer-reviewed toxicological records supporting the [anise hyssop](../crops/anise-hyssop.md) crop profile and procedures ([establish](../procedures/establish-anise-hyssop.md), [harvest](../procedures/harvest-anise-hyssop.md)).

## Evidence inventory

<a id="source-taxonomy-verified"></a>**Botanical identity & nomenclature**: ITIS Report TSN `32440` fixes accepted nomenclature as *Agastache foeniculum* (Pursh) Kuntze (syn. *Agastache anethiodora*, Lamiaceae) native across continental Canada and the United States.[^itis-agastache] UW-Madison Horticulture Extension documents field distinctions separating *A. foeniculum* from Mediterranean *Hyssopus officinalis* and identifies nursery labeling pitfalls (`'Golden Jubilee'` = *A. rugosa*, `'Blue Fortune'` = sterile hybrid).[^uw-anise-hyssop]

<a id="source-extension-cultivation"></a>**Horticulture & regional disagreements**: UW-Madison and NC State Extension provide matching full-sun, sharp-drainage cultural baselines, `2–5 ft` height by `1–3 ft` spread bounds, crown/root rot susceptibility in wet soils, powdery mildew/rust sensitivity in humidity, and deadheading vs self-seeding renewal tradeoffs.[^uw-anise-hyssop][^ncsu-anise-hyssop] Three regional disagreements remain explicitly open rather than averaged: USDA zone floor (`3a` UW-Madison vs `4a` NCSU vs Ernest Small's `<-25 °C` note cited by PFAF over older `-5 to -10 °C` estimates), fertile height expansion (`2–4 ft` Upper Midwest vs `3–5 ft` NC Piedmont), and spring grazing pressure (slugs reported by PFAF vs young rabbits by UW-Madison).[^uw-anise-hyssop][^ncsu-anise-hyssop][^pfaf-anise-hyssop]

<a id="source-harvest-postharvest"></a>**Harvest & postharvest preservation**: Purdue HO-28 grounds morning dew-free harvest, `<=1/3` mid-season cut rules, shaded air-drying, and the room-temperature oil *C. botulinum* warning; RHS supplies chemical-free flower waiting periods and insect rinsing; UW-Madison adds the species-specific note that leaf essential oil for drying peaks just past full bloom.[^purdue-ho28][^rhs-edible-flowers][^uw-anise-hyssop]

<a id="source-phytochemistry-safety"></a>**Phytochemistry & dietary safety**: Open-access toxicological review PMC10255789 reports aerial EO (`0.1–0.3%`) dominated by estragole (`40–93%`) with wide chemotypic variation in methyleugenol (`0.2%` Canadian-stock line vs `28–44%`), while PMC10459224 profiles major flavonoids and hydroxycinnamic acids.[^pmc-alkenylbenzenes][^pmc-agastache-polyphenols] Exact home-tea extraction efficiency per gram of dry leaf remains unquantified here and is carried as an evidence gap.

## Sources

[^itis-agastache]: ITIS Report: *Agastache foeniculum* (TSN 32440) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32440>
[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^ncsu-anise-hyssop]: NC State Extension Gardener Plant Toolbox: *Agastache foeniculum* — <https://plants.ces.ncsu.edu/plants/agastache-foeniculum/>
[^pfaf-anise-hyssop]: Plants For A Future: *Agastache foeniculum* — <https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^rhs-edible-flowers]: RHS Gardening: Edible Flowers Harvesting and Safety — <https://www.rhs.org.uk/herbs/edible-flowers>
[^pmc-alkenylbenzenes]: Alkenylbenzenes in Foods: *Agastache foeniculum* Essential Oil & Toxicology (PMC10255789) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10255789/fullTextXML>
[^pmc-agastache-polyphenols]: Biological Properties and Polyphenols of *Agastache* Species (PMC10459224) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10459224/fullTextXML>
