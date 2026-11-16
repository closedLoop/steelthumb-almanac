---
type: Source
title: 'Hyssop Source Notes and Evidence Summary'
description: 'Verified ITIS taxonomy, US/UK horticulture extension guides, agronomic yield literature, and pinocamphone epilepsy toxicology records for Hyssopus officinalis.'
status: draft
sources:
  - id: itis-hyssop
    title: 'ITIS Report: Hyssopus officinalis L. (TSN 32536)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32536
  - id: ncsu-hyssop
    title: 'NC State Extension Gardener Plant Toolbox: Hyssopus officinalis'
    resource: https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/
  - id: cornell-hyssop
    title: 'Cornell Home Gardening Growing Guide: Hyssop (Hyssopus officinalis)'
    resource: https://gardening.cornell.edu/homegardening/scene825e.html
  - id: pfaf-hyssop
    title: 'Plants For A Future: Hyssopus officinalis'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis
  - id: uw-anise-hyssop
    title: 'UW-Madison Horticulture Extension: Anise Hyssop, Agastache foeniculum'
    resource: https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: pmc-hyssop-review
    title: 'Hyssopus officinalis L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/
  - id: pmc-hyssop-genus
    title: 'Taxonomy, Morphology, and Chemotypes of Genus Hyssopus (PMC11207324)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11207324/fullTextXML
  - id: pmc-eo-epilepsy
    title: 'Essential Oils and Epilepsy: Pinocamphone Neurotoxicity of Hyssopus officinalis (PMC6556313)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6556313/fullTextXML
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: source-taxonomy-and-lookalike-separation
      kind: descriptive
      statement: 'ITIS TSN 32536 and UW-Madison Horticulture Extension separate introduced woody Mediterranean Hyssopus officinalis from native herbaceous North American Agastache foeniculum.'
      evidence:
        - source_id: itis-hyssop
          relation: supports
          locator: TSN 32536 Lamiaceae accepted taxonomy
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Morphological and culinary distinction between Hyssopus and Agastache
    - id: source-calcareous-drainage-and-pruning
      kind: descriptive
      statement: 'NC State, Cornell, and PFAF corroborate sharp well-drained soil to prevent soggy-clay root rot, spring-over-fall woody pruning, nematode susceptibility, and pH tolerance spanning 5.0-7.5 despite calcareous preference.'
      evidence:
        - source_id: ncsu-hyssop
          relation: supports
          locator: Neutral/alkaline soil, nematode warning, 1-3 ft spread, Zones 4a-9b
        - source_id: cornell-hyssop
          relation: qualifies
          locator: pH 5.0-7.5 tolerance, spring cutback, hedge spacing
        - source_id: pfaf-hyssop
          relation: supports
          locator: Dry calcareous ground, -25 C hardiness, winter rot, Apr/Jul cuttings
    - id: source-agronomy-and-postharvest
      kind: descriptive
      statement: 'Agronomic review PMC12899879 and Purdue HO-28 provide field yields (5-32 t/ha fresh; 0.67-3.26 t/ha dry; 200-400 kg/ha honey; ~10 yr productive span), essential oil peaks at full bloom vs <=1/3 early-bloom culinary trimming, shaded drying, and botulism-safe oil exclusions.'
      evidence:
        - source_id: pmc-hyssop-review
          relation: supports
          locator: 30-70 cm height, flower forms, 30 vs 50 cm rows, ~10 yr stand life, EO/yield metrics
        - source_id: purdue-ho28
          relation: supports
          locator: Early-bloom <=1/3 trim, shaded ventilation drying, botulism oil rule
    - id: source-pinocamphone-neurotoxicity
      kind: descriptive
      statement: 'Systematic toxicology review PMC6556313 alongside PMC12899879 and PMC11207324 link high cis- and trans-pinocamphone ketones (up to 65.4% and 53.0%) with human seizures from internal or topical hyssop essential oil.'
      evidence:
        - source_id: pmc-eo-epilepsy
          relation: supports
          locator: Human seizure case syntheses and 0.13 g/kg convulsive animal threshold
        - source_id: pmc-hyssop-review
          relation: supports
          locator: Pinocamphone isomer concentration ranges
        - source_id: pmc-hyssop-genus
          relation: supports
          locator: Subspecies and chemotype differences across Hyssopus
---

# Hyssop (*Hyssopus officinalis*) Research Notes

This ledger documents the primary taxonomic, extension, agronomic, and neurotoxicology literature backing [hyssop](../crops/hyssop.md), [establish hyssop](../procedures/establish-hyssop.md), and [harvest hyssop](../procedures/harvest-hyssop.md).

## Source synthesis & documented tensions

<a id="source-taxonomy-and-lookalike-separation"></a>**Identity & lookalike isolation**: ITIS TSN `32536` fixes *Hyssopus officinalis* L. (introduced throughout temperate US and Canada), while UW-Madison separates this woody linear-leaved Mediterranean subshrub cleanly from native *Agastache foeniculum* (`anise-hyssop`).[^itis-hyssop][^uw-anise-hyssop]

<a id="source-calcareous-drainage-and-pruning"></a>**Soil pH, hardiness & woody renewal**: NC State, Cornell, and PFAF agree firmly on sharp drainage to avoid wet-clay crown rot and on avoiding autumn hard pruning in favor of spring green-bud trimming.[^ncsu-hyssop][^cornell-hyssop][^pfaf-hyssop] Genuine cross-source nuances remain unaveraged: calcareous/alkaline soil (`6.0–8.0+`, PFAF/NCSU) vs Cornell's `pH 5.0–7.5` tolerance on fast-draining beds; USDA Zones `4a–9b` (NCSU) vs `3–10` (Cornell) and `-25 °C` dormant winter tolerance (PFAF); and home multi-year woody replacement (Cornell) vs ~10-year commercial field life (PMC12899879).[^ncsu-hyssop][^cornell-hyssop][^pfaf-hyssop][^pmc-hyssop-review]

<a id="source-agronomy-and-postharvest"></a>**Yield & harvest timing**: Commercial Central European field evaluations report `5–32 t/ha` fresh herb (`0.67–3.26 t/ha` dry), `200–400 kg/ha` honey potential, `30–50 cm` row spacing, and essential oil peaks (`0.3–1.8%`, up to `7%`) at full bloom, whereas Purdue HO-28 supports `<=1/3` early-bloom cuts for softer culinary leaves and strict shade drying without room-temperature oil bottling.[^pmc-hyssop-review][^purdue-ho28]

<a id="source-pinocamphone-neurotoxicity"></a>**Neurotoxicology & chemotype variability**: `PMC6556313` establishes acute tonic-clonic convulsion risk from *Hyssopus* EO internally and topically (`0.13 g/kg` convulsive in animals), driven by *cis*- (`4.68–65.40%`) and *trans*-pinocamphone (`1.30–53.0%`) across chemotypes (`PMC12899879`, `PMC11207324`).[^pmc-eo-epilepsy][^pmc-hyssop-review][^pmc-hyssop-genus] Non-pinocamphone low-ketone *decumbens* chemotype transfer into standard home nursery seed lots remains an open empirical gap.

## Sources

[^itis-hyssop]: ITIS Report: *Hyssopus officinalis* L. (TSN 32536) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32536>
[^ncsu-hyssop]: NC State Extension Gardener Plant Toolbox: *Hyssopus officinalis* — <https://plants.ces.ncsu.edu/plants/hyssopus-officinalis/>
[^cornell-hyssop]: Cornell Home Gardening Growing Guide: Hyssop (*Hyssopus officinalis*) — <https://gardening.cornell.edu/homegardening/scene825e.html>
[^pfaf-hyssop]: Plants For A Future: *Hyssopus officinalis* — <https://pfaf.org/user/Plant.aspx?LatinName=Hyssopus+officinalis>
[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-hyssop-review]: *Hyssopus officinalis* L.: Agronomy, Yield, Flower Forms, and Phytochemistry (PMC12899879) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC12899879/>
[^pmc-hyssop-genus]: Taxonomy, Morphology, and Chemotypes of Genus *Hyssopus* (PMC11207324) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11207324/fullTextXML>
[^pmc-eo-epilepsy]: Essential Oils and Epilepsy: Pinocamphone Neurotoxicity of *Hyssopus officinalis* (PMC6556313) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6556313/fullTextXML>
