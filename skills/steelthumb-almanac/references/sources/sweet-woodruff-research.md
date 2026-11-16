---
type: Source
title: 'Sweet Woodruff Source Notes and Evidence Summary'
description: 'Verified ITIS taxonomy, US/UK horticulture extension records, Oregon spread warnings, coumarin biochemistry, EFSA TDI toxicology, and dicoumarol spoilage literature for Galium odoratum.'
status: draft
sources:
  - id: itis-woodruff
    title: 'ITIS Report: Galium odoratum (L.) Scop. (TSN 502715)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=502715
  - id: uw-woodruff
    title: 'UW-Madison Horticulture Extension: Sweet Woodruff, Galium odorata'
    resource: https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/
  - id: ncsu-woodruff
    title: 'NC State Extension Gardener Plant Toolbox: Galium odoratum'
    resource: https://plants.ces.ncsu.edu/plants/galium-odoratum/
  - id: cornell-woodruff
    title: 'Cornell Home Gardening Growing Guide: Sweet Woodruff (Galium odoratum)'
    resource: https://gardening.cornell.edu/homegardening/scenea6bc.html
  - id: pfaf-woodruff
    title: 'Plants For A Future: Galium odoratum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum
  - id: uw-lawn-groundcovers
    title: 'UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers'
    resource: https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: pmc-woodruff-coumarin
    title: 'Galium odoratum Chemistry, Melilotoside Hydrolysis to Coumarin, and Maibowle Safety (PMC13516820)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML
  - id: pmc-coumarin-tdi
    title: 'Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML
  - id: pmc-ruminant-coumarin
    title: 'Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/
  - id: pmc-dicoumarol-mold
    title: 'Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-rubiaceae-taxonomy-and-habitat
      kind: descriptive
      statement: 'ITIS TSN 502715 establishes Galium odoratum (syn. Asperula odorata) within Rubiaceae rather than Lamiaceae, while UW-Madison, NC State, Cornell, and PFAF confirm shade/juglone groundcover traits, Oregon invasiveness, and brittle rhizome containment requirements.'
      evidence:
        - source_id: itis-woodruff
          relation: supports
          locator: TSN 502715 Rubiaceae family placement and synonymy
        - source_id: uw-woodruff
          relation: supports
          locator: Whorled morphology, juglone tolerance, Oregon invasiveness, brittle-pull failure
        - source_id: uw-lawn-groundcovers
          relation: supports
          locator: Heavy shade performance vs low traffic tolerance
        - source_id: ncsu-woodruff
          relation: supports
          locator: High mowing containment, summer dormancy, blood-thinning caution
        - source_id: cornell-woodruff
          relation: qualifies
          locator: 1 ft division spacing and broad pH 4.3-8.3 range
        - source_id: pfaf-woodruff
          relation: contradicts
          locator: Calcareous soil preference vs acid extension tables
    - id: source-melilotoside-wilting-and-toxicology
      kind: descriptive
      statement: 'Peer-reviewed biochemical and toxicological papers (PMC13516820, PMC9509535) alongside Purdue HO-28 verify glycosidase-mediated melilotoside -> coumarin formation upon wilting/drying, EFSA 0.1 mg/kg bw/day TDI, and CYP2A6 hepatotoxicity boundaries.'
      evidence:
        - source_id: pmc-woodruff-coumarin
          relation: supports
          locator: Melilotoside hydrolysis, ~0.05% EO, EFSA TDI, EU Reg 1334/2008, simple vs 4-hydroxycoumarin
        - source_id: pmc-coumarin-tdi
          relation: supports
          locator: Dog NOAEL 10 mg/kg/day / 100 TDI, CYP2A6 vs CYP1A2/2E1 pathways, FDA ban
        - source_id: purdue-ho28
          relation: supports
          locator: Fast ventilated shaded herb drying and no oil preservation
    - id: source-dicoumarol-mold-and-anticoagulant-tension
      kind: descriptive
      statement: 'Toxicology records (PMC1680139, PMC9495094) establish moldy conversion of plant coumarins to hemorrhagic dicoumarol and reconcile biochemical simple-coumarin non-anticoagulant chemistry against extension/clinical anticoagulant precautions.'
      evidence:
        - source_id: pmc-dicoumarol-mold
          relation: supports
          locator: Moldy plant dicoumarol hemorrhage synthesis
        - source_id: pmc-ruminant-coumarin
          relation: supports
          locator: Classification of Galium odoratum among hemorrhagic coumarin species
---

# Sweet Woodruff (*Galium odoratum*) Research Notes

This source ledger catalogs the verified taxonomic, extension horticulture, phytochemical, and clinical/veterinary toxicology sources supporting [sweet woodruff](../crops/sweet-woodruff.md), [establish sweet woodruff](../procedures/establish-sweet-woodruff.md), and [harvest sweet woodruff](../procedures/harvest-sweet-woodruff.md).

## Source synthesis & documented conflicts

<a id="source-rubiaceae-taxonomy-and-habitat"></a>**Rubiaceae taxonomy, pH preference & containment**: ITIS TSN `502715` places *Galium odoratum* (L.) Scop. (syn. *Asperula odorata* L.) firmly in **Rubiaceae** (`6–8` whorled leaves, not opposite Lamiaceae mints).[^itis-woodruff][^uw-woodruff] UW-Madison and NC State provide matching shaded humus, juglone-tolerant groundcover, summer drought dormancy, Oregon invasive warnings, and rotary-mower / full-fork rhizome containment methods.[^uw-woodruff][^uw-lawn-groundcovers][^ncsu-woodruff] Two genuine disagreements are kept open:
1. **Soil pH preference**: Acid `<6.0` (`ncsu-woodruff`) and slightly acidic across `4.3–8.3` (`cornell-woodruff`) vs calcareous humus soil (`pfaf-woodruff`).[^ncsu-woodruff][^cornell-woodruff][^pfaf-woodruff]
2. **Stature & zone floor**: `6–12 in` tall × `1–2 ft` wide typical vs `3–6 in × 8–12 in` UW-Madison summary table; Zones `4a–9b` (`uw-woodruff`) vs `4a–8b` (`ncsu-woodruff`) vs `5–8` (`cornell-woodruff`, `-25 °C` PFAF).[^uw-woodruff][^ncsu-woodruff][^cornell-woodruff][^pfaf-woodruff]

<a id="source-melilotoside-wilting-and-toxicology"></a>**Wilting coumarin activation, drying & EFSA TDI**: Kiel phytochemical analysis `PMC13516820` explains why odorless fresh leaves become intensely fragrant only during wilting or drying (enzymatic breakdown of *cis*-/*trans*-melilotoside and lactonization to free coumarin; `~0.05%` volatile oil) and why drying temperature and duration shift final free coumarin levels, while Purdue HO-28 supports swift shaded ventilation drying and bans room-temperature fresh-herb-in-oil bottling.[^pmc-woodruff-coumarin][^purdue-ho28] Toxicological review `PMC9509535` details the `0.1 mg/kg bw/day` EFSA TDI (`dog NOAEL 10 mg/kg/day ÷ 100`), CYP2A6 slow-metabolizer epoxide hepatotoxicity risk, and US FDA ban as a direct food additive.[^pmc-coumarin-tdi] Batch coumarin concentrations across home-steeped *Maibowle* and home-dried woodland harvests remain unquantified outside German laboratory infusions.

<a id="source-dicoumarol-mold-and-anticoagulant-tension"></a>**Dicoumarol spoilage vs. anticoagulant interactions**: Veterinary hemorrhage reports (`PMC1680139`, `PMC9495094`) prove mold-spoiled coumarin plants convert safe simple coumarin into bleeding toxin **dicoumarol**, reconciling the nuanced tension between `PMC13516820` (un-spoiled simple coumarin ≠ 4-hydroxycoumarin warfarin) and `ncsu-woodruff` / `pfaf-woodruff` (warning against blood-thinning and high-dose circulatory drug conflict).[^pmc-dicoumarol-mold][^pmc-ruminant-coumarin][^pmc-woodruff-coumarin][^ncsu-woodruff][^pfaf-woodruff]

## Sources

[^itis-woodruff]: ITIS Report: *Galium odoratum* (L.) Scop. (TSN 502715) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=502715>
[^uw-woodruff]: UW-Madison Horticulture Extension: Sweet Woodruff, *Galium odorata* — <https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/>
[^ncsu-woodruff]: NC State Extension Gardener Plant Toolbox: *Galium odoratum* — <https://plants.ces.ncsu.edu/plants/galium-odoratum/>
[^cornell-woodruff]: Cornell Home Gardening Growing Guide: Sweet Woodruff (*Galium odoratum*) — <https://gardening.cornell.edu/homegardening/scenea6bc.html>
[^pfaf-woodruff]: Plants For A Future: *Galium odoratum* — <https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum>
[^uw-lawn-groundcovers]: UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers — <https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-woodruff-coumarin]: *Galium odoratum* Chemistry, Melilotoside Hydrolysis to Coumarin, and *Maibowle* Safety (PMC13516820) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML>
[^pmc-coumarin-tdi]: Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML>
[^pmc-ruminant-coumarin]: Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/>
[^pmc-dicoumarol-mold]: Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/>
