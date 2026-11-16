---
type: Crop
title: 'Anise Hyssop: Crop Profile'
description: 'Botanical identity, clump-perennial site and drainage needs, self-seeding vs deadheading tradeoffs, harvest before lignification, and alkenylbenzene safety for Agastache foeniculum.'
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
    - id: botanical-identity
      kind: descriptive
      statement: 'Anise hyssop is Agastache foeniculum (Pursh) Kuntze (syn. Agastache anethiodora, family Lamiaceae), a short-lived herbaceous perennial native to North America rather than Mediterranean true hyssop (Hyssopus officinalis) or Apiaceae anise (Pimpinella anisum).'
      evidence:
        - source_id: itis-agastache
          relation: supports
          locator: TSN 32440 taxonomic hierarchy and native distribution
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Introduction and botanical contrast with Hyssopus officinalis
    - id: clump-dimensions-and-habit
      kind: descriptive
      statement: 'Plants form upright 2-4 ft (up to 5 ft) tall by 1-3 ft wide clumps with square stems, coarsely toothed ovate leaves whitish beneath, and 3-6 in terminal lavender-blue flower spikes.'
      quantity:
        property: mature_plant_height
        unit: ft
        min: 2
        max: 5
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Description section (2-4 ft tall, 1-3 ft wide, 3-6 in spikes)
        - source_id: ncsu-anise-hyssop
          relation: qualifies
          locator: Dimensions (3-5 ft tall, 1.5-3 ft wide)
    - id: cultivar-identity-split
      kind: descriptive
      statement: 'Nursery cultivars sold near Agastache foeniculum differ genetically: Golden Jubilee is Korean mint (Agastache rugosa, Zones 5-9, weakly attractive to pollinators) while Blue Fortune is a sterile hybrid requiring vegetative propagation.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Additional Information / Cultivars section
    - id: drainage-and-sun-requirement
      kind: recommendation
      statement: 'Grow in full sun with sharply well-drained sandy, gravelly, or loamy soil; soggy poorly drained beds cause crown and root rot, while deep shade induces legginess and lodging.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Culture section (sun, well-drained soil, wet soil root rot)
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Cultural Conditions and Problems (root rot in poorly drained soil)
    - id: cold-hardiness-range
      kind: descriptive
      statement: 'Extension profiles place hardy range at USDA Zones 3a-8b (UW-Madison) to 4a-8b (NCSU), and dormant crowns survive below -25 C despite older secondary lists citing -5 to -10 C.'
      quantity:
        property: minimum_winter_temperature
        unit: C
        value: -25
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Quick table USDA Hardiness Zones 3a-8b
        - source_id: ncsu-anise-hyssop
          relation: qualifies
          locator: Attributes section USDA Zones 4a-8b
        - source_id: pfaf-anise-hyssop
          relation: qualifies
          locator: Summary and Ernest Small hardiness correction (< -25 C)
    - id: deadheading-vs-self-seeding
      kind: recommendation
      statement: 'Deadheading spent spikes prolongs bloom and limits nuisance volunteers, whereas leaving late spikes uncut feeds goldfinches and sustains short-lived clumps via self-sown seedlings.'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Culture and Propagation sections
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Care and propagation self-seeding notes
    - id: alkenylbenzene-moderation
      kind: recommendation
      statement: 'Use anise hyssop leaves and flowers in moderate culinary and tisane amounts and avoid ingesting distilled essential oil because aerial essential oil (0.1-0.3%) is dominated by estragole (40-93%) and chemotype-dependent methyleugenol (0.2-44%).'
      evidence:
        - source_id: pmc-alkenylbenzenes
          relation: supports
          locator: Agastache foeniculum essential oil composition and estragole/methyleugenol safety section
        - source_id: pmc-agastache-polyphenols
          relation: qualifies
          locator: Phenolic acids and flavonoids profile
    - id: harvest-timing-split
      kind: descriptive
      statement: 'Fresh leaves and florets are gathered anytime before stems lignify, whereas drying timing differs between UW-Madison guidance (just past full bloom for peak leaf oil) and general Purdue HO-28 herb guidance (just before flower buds open, max one-third top removal).'
      evidence:
        - source_id: uw-anise-hyssop
          relation: supports
          locator: Uses section (leaves to be dried harvested just past full bloom)
        - source_id: purdue-ho28
          relation: qualifies
          locator: Harvesting Perennial Herbs section (just before flowering, <=1/3 growth)
        - source_id: ncsu-anise-hyssop
          relation: supports
          locator: Culinary and edible seed uses
---

# Anise Hyssop (*Agastache foeniculum*)

**Anise hyssop** (*Agastache foeniculum* (Pursh) Kuntze) is a short-lived, clump-forming perennial in the mint family (Lamiaceae), grown for its sweet licorice- and anise-scented leaves, long-blooming lavender-blue nectar spikes, and nutty edible seeds.[^itis-agastache][^uw-anise-hyssop]

## Botanical identity and lookalikes

<a id="botanical-identity"></a>*Agastache foeniculum* (syn. *Agastache anethiodora*) is native to prairie margins, open woodlands, and disturbed soils across northern and central North America.[^itis-agastache][^uw-anise-hyssop] Do not confuse it with **[true hyssop](hyssop.md)** (*Hyssopus officinalis*), a woody Mediterranean subshrub with narrow entire leaves and pungent sage-camphor foliage grown on dry calcareous banks, nor with annual **[anise](anise.md)** (*Pimpinella anisum*), an Apiaceae seed herb unrelated to the mint family.[^uw-anise-hyssop]

<a id="clump-dimensions-and-habit"></a>Unlike fast-running *Mentha* species, straight *A. foeniculum* forms neat upright clumps `2–4 ft` tall by `1–3 ft` wide in Upper Midwest trials (reaching `3–5 ft` in fertile Piedmont beds) from a small taproot and short rhizomes.[^uw-anise-hyssop][^ncsu-anise-hyssop] Square stems carry opposite, coarsely toothed ovate-to-lanceolate leaves with pale, faintly felted undersides, topped from July into September by dense `3–6 in` cylindrical spikes of tubular two-lipped flowers.[^uw-anise-hyssop]

<a id="cultivar-identity-split"></a>Watch seed and nursery labels closely: `'Golden Jubilee'` (chartreuse foliage) is actually Korean mint (*Agastache rugosa*, rated Zones 5–9 rather than Zone 3–4 and noticeably less attractive to pollinators), whereas `'Blue Fortune'` is a sterile *A. foeniculum × A. rugosa* hybrid that produces no viable seed and must be propagated vegetatively.[^uw-anise-hyssop]

## Quick reference

| Topic | Operational Summary |
| --- | --- |
| **Material** | *Agastache foeniculum* (Lamiaceae); choose straight species or true *A. foeniculum* selections for cold-hardy seed-grown stands; use clonal division/cuttings for `'Blue Fortune'`.[^uw-anise-hyssop] |
| **Site, Soil & pH** | Full sun (`>=6 hr`) best; tolerates light shade. Sharp drainage (loam, sand, rocky soil), neutral pH tolerated across mildly acidic to alkaline soils; avoid winter-wet clay.[^uw-anise-hyssop][^ncsu-anise-hyssop] |
| **Planting & Spacing** | Space `12–36 in` (`1–3 ft`) for mature clump width and leaf airflow; surface-sow light-requiring seed or divide established clumps in spring or early autumn.[^uw-anise-hyssop][^pfaf-anise-hyssop] |
| **Care & Turnover** | Mulch lightly away from crown; protect emerging spring shoots from slugs and rabbits. Deadhead spent spikes to extend bloom or leave spikes standing to self-seed short-lived crowns.[^uw-anise-hyssop][^pfaf-anise-hyssop] |
| **Diagnostics** | Yellowing, wilting crowns with blackened bases in heavy soil -> wet crown/root rot (improve drainage). White powder or rust pustules on lower leaves -> high humidity/overcrowding (thin, move to sun, avoid overhead watering).[^uw-anise-hyssop][^ncsu-anise-hyssop] |
| **Harvest & Prep** | Pinch tender pre-woody tips and edible florets fresh anytime; dry cut stems in shade (see bud vs just-past-full-bloom timing note below) and bag drying spikes for nutlets.[^uw-anise-hyssop][^purdue-ho28] |
| **Safety & Chemistry** | Contains estragole (`40–93%` of EO) and variable methyleugenol (`0.2–44%` of EO); keep culinary leaf/tea intake moderate and do not ingest distilled essential oil.[^pmc-alkenylbenzenes] |
| **Related Guides** | [Establish anise hyssop](../procedures/establish-anise-hyssop.md) · [Harvest & dry anise hyssop](../procedures/harvest-anise-hyssop.md) · [Source notes](../sources/anise-hyssop-research.md) |

## Site, hardiness, and management conflicts

<a id="drainage-and-sun-requirement"></a>Sharp drainage matters more than high fertility. Give clumps full sun (`>=6 hr`) on sandy, gravelly, or well-drained loam so crowns stay dry over winter; poorly drained or waterlogged soils cause fatal crown and root rot, while rich shaded beds promote tall stems that flop and develop foliar powdery mildew, rust, or leaf spots.[^uw-anise-hyssop][^ncsu-anise-hyssop] Established taprooted clumps handle moderate drought without supplemental irrigation.[^uw-anise-hyssop][^pfaf-anise-hyssop]

<a id="cold-hardiness-range"></a>Hardiness estimates span USDA Zones `3a–8b` in Wisconsin Extension guidance and Zones `4a–8b` in North Carolina Extension profiles.[^uw-anise-hyssop][^ncsu-anise-hyssop] Older secondary databases sometimes listed `-5 to -10 °C`, which PFAF explicitly flags as an underestimate based on Canadian NRC documentation of winter survival below `-25 °C`.[^pfaf-anise-hyssop]

<a id="deadheading-vs-self-seeding"></a>Because individual crowns are short-lived perennials (often peaking for `2–4` years), self-seeding is both a weed-management chore and your built-in stand-renewal mechanism.[^uw-anise-hyssop] Deadhead fading spikes cleanly where tidy borders or strict cultivar genetics matter; conversely, leave late spikes uncut in herb beds or pollinator borders so goldfinches eat part of the seed crop and remaining nutlets sprout spring replacements that are simple to pull or transplant.[^uw-anise-hyssop][^ncsu-anise-hyssop]

## Harvest timing and safety

<a id="harvest-timing-split"></a>Pinch fresh licorice-scented leaves and violet flower florets anytime for salads, chilled drinks, or steeped tisanes before summer stems lignify and become woody below the upper nodes.[^uw-anise-hyssop][^pfaf-anise-hyssop] Extension drying recommendations diverge slightly and are preserved separately: UW-Madison specifically advises harvesting foliage **just past full bloom** when anise-hyssop leaf essential oil reaches its peak, whereas Purdue HO-28 general perennial-herb practice harvests on a calm dry morning **just before flowers open** and takes no more than one-third of leafy top growth in a mid-season cut.[^uw-anise-hyssop][^purdue-ho28] Dry harvested stems out of direct sun, avoid room-temperature fresh herb-in-oil infusions (botulism risk), and save mature oval nutlets from bagged late-summer flower heads for baking.[^purdue-ho28][^ncsu-anise-hyssop]

<a id="alkenylbenzene-moderation"></a>Chemical analyses explain why moderation matters: aerial *A. foeniculum* yields `0.1–0.3%` essential oil typically dominated by **estragole** (`40–93%`) alongside chemotype-dependent **methyleugenol** (`0.2%` reported in Canadian-origin material grown in Finland, up to `28–44%` in other chemotypes), in addition to antioxidant polyphenolics such as caffeic acid, *p*-coumaric acid, quercetin, hyperoside, and rutoside.[^pmc-alkenylbenzenes][^pmc-agastache-polyphenols] Both estragole and methyleugenol are genotoxic/carcinogenic alkenylbenzenes activated via hepatic 1'-hydroxylation and prohibited as direct added substances under EU Regulation 1334/2008; occasional culinary leaf, blossom, seed, and herbal tea use fits traditional consumption, while concentrated essential oil ingestion and chronic high-dose extracts should be avoided.[^pmc-alkenylbenzenes]

## Sources and references

[^itis-agastache]: ITIS Report: *Agastache foeniculum* (TSN 32440) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=32440>
[^uw-anise-hyssop]: UW-Madison Horticulture Extension: Anise Hyssop, *Agastache foeniculum* — <https://hort.extension.wisc.edu/articles/anise-hyssop-agastache-foeniculum/>
[^ncsu-anise-hyssop]: NC State Extension Gardener Plant Toolbox: *Agastache foeniculum* — <https://plants.ces.ncsu.edu/plants/agastache-foeniculum/>
[^pfaf-anise-hyssop]: Plants For A Future: *Agastache foeniculum* — <https://pfaf.org/user/Plant.aspx?LatinName=Agastache+foeniculum>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-alkenylbenzenes]: Alkenylbenzenes in Foods: *Agastache foeniculum* Essential Oil & Toxicology (PMC10255789) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10255789/fullTextXML>
[^pmc-agastache-polyphenols]: Biological Properties and Polyphenols of *Agastache* Species (PMC10459224) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC10459224/fullTextXML>
