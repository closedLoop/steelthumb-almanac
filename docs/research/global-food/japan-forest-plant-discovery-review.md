# Japanese forest-production plant discovery

Codex, 2027-01-01; working tree after `dbb21f4`. Previous turn made progress with Tochigi wasabi transplantation. This increment reconciles the manual's complete fifteen-entry mountain-vegetable section and three-entry nut/fruit section against the current global registry. It adds fourteen research candidates, not fourteen verified edible species or complete growing routes.

## Source and inspection scope

`ffpri-forest-plants-2011`: **森林総合研究所 (Forestry and Forest Products Research Institute)**, *関東・中部地域で林地生産を目指す特用林産物の安定生産技術マニュアル*, January 2011. [Original publisher PDF](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf). The source was downloaded directly from the publisher in the preceding wasabi research and reopened locally for this discovery work.

Read title, introduction, contents and all eighteen chapter identity headings, their institutional credits and adjacent introductory material. Visually inspected the plant contents page (PDF page 4). The previous [wasabi review](wasabi-tochigi-review.md) owns deeper inspection of that chapter; this discovery pass does not recertify it. Text output spanning some other chapter bodies was truncated, so complete chapter review is not claimed. Growth/harvest tables and illustrations beyond the previously recorded wasabi work were not audited. No numerical production, food-preparation, economic or pesticide instruction is adopted here.

The manual is a Kanto/Chubu forest-production project selection. Its introduction describes work across thirteen research institutions. This is not an exhaustive Japanese food inventory, a catalog of all forest plants, or evidence for every climate and growing system. Historical collection/stock-availability directions are not imported as current sourcing recommendations. Its separate mushroom section remains to be reconciled; a repeated production-method entry must not become an extra taxon.

## Crosswalk decisions

The [crosswalk](japan-forest-plant-discovery.csv) preserves Japanese labels and historical botanical names, with both printed and one-based PDF page locators. PDF page = printed page + 7 for these eighteen chapters. The `source_taxon` column is source transcription, not an assertion of accepted taxonomy; whitespace and author punctuation are lightly normalized.

| Mapping | Entries | Reason |
| --- | --- | --- |
| Existing | Udo; field wasabi; sarunashi → hardy kiwi | Chapter identity agrees with the existing crop's declared species scope; new regional methods still need review |
| Purpose review | Kuri → chestnut | Source addresses *Castanea crenata* within the existing *Castanea* crop umbrella; no duplicate broad chestnut target |
| New | Ippon-warabi; ukogi; uwabamiso; oonarukoyuri; ooba-giboshi; koshiabura; zenmai; tamabuki; taranoki; hangonso; fuki; momijigasa; warabi; ginkgo seed | No dedicated target or crop owner found in registry-name and botanical-name searches |

Important unresolved joins:

- Ukogi's heading names *Acanthopanax sieboldianus*, while its text names Yama-ukogi and Hime-ukogi. Preserve a provisional group until modern identities and scope are resolved.
- Ooba-giboshi has differing Japanese spellings in contents and chapter heading; retain both in the source-label field. Its historical *Hosta Sieboldiana* label does not identify every ornamental hosta as the same food crop.
- Uwabamiso carries an older synonym in the chapter; retain it without promoting it to accepted taxonomy. Its chapter is credited to Yamanashi, not Niigata.
- Ippon-warabi, zenmai and warabi are separate source taxa and are not the existing *Matteuccia struthiopteris* ostrich-fern target. Do not transfer cooking instructions among them.
- Taranoki's *Aralia elata* differs from udo's *Aralia cordata*. Historical *Cacalia*, *Acanthopanax* and *Senecio* labels require current taxonomic review before profile authoring.
- Ginkgo's seed-food purpose is separate from leaf/medicinal purposes. Discovery does not establish safe preparation or an acceptable serving quantity.

All fourteen new registry records are `queued`, with blank profile/review fields and `unassessed` global coverage. Category assignments are administrative queues, not verified edible-part determinations. The original 557 registry rows remain unchanged. No new OKF concept is created from a name alone.

## Research order and gates

1. **Uwabamiso and taranoki:** resolve current identity and cultivated-stock availability, then inspect complete original establishment, harvest and preparation guidance. Preserve chapter institution, local conditions and food purpose before choosing a home or market-garden route.
2. **Other new candidates:** resolve taxa/groups, edible part and preparation requirements before authoring eating instructions. Where current food-safety evidence or cultivated material cannot support a route, record that limitation instead of treating historical inventory membership as approval.
3. **Existing four targets:** use the chapter as a regional research lead; maintain source- and cultivar-specific methods rather than replacing older owners automatically.
4. **Remaining discovery:** reconcile the mushroom section separately, then seek Japanese horticulture and food inventories selected for different regions/purposes. This project list cannot establish nationwide cultural or climate completeness.

Ground, greenhouse, container, hydroponic, aquaponic, aeroponic and microgreen suitability remains unassessed for new candidates. Do not infer a need to provide an operational method for every combination; evidence may establish incompatibility, uncertainty or a distinct use.

## Skill feedback and quality

The registry's hundreds of profiles did not cover these source entries. This reinforces the existing skill's regional inventory reconciliation and source-selection guidance. The concrete correction is this crosswalk and queue; no new schema, approval gate or redundant skill rule is needed.

Crop rubric dimensions I/S/F/C/Q/T/D/G/O/N are **NR** for all fourteen new candidates. No crop score or passing route is claimed. Discovery quality is assessed through original-source inspection, complete reconciliation of the declared sections, identity boundaries, preserved labels, concrete next actions and verified registry joins. Field performance, food safety and current taxonomy remain separate research gates.

## Validation

PASS: registry generation/validation (**571 candidates, 545 linked profiles, 22 system queues**); discovery checker (**18 joins: 14 new, three existing, one purpose-review**); original 557 registry rows preserved; fourteen queued/blank-profile/blank-review/unassessed records; eighteen unique target joins and correct page offsets; local documentation links; unchanged OKF bundle and route-map input; regenerated map and all 31 existing snapshots; current rubric-notation inventory (520 reviews, 61 notation inspections queued); diff whitespace. The map now counts 19 mapped targets and 552 unmapped targets; these are navigation counts only. No validator code changed. Bundle checks were not rerun because knowledge files are unchanged; their latest results are in the [wasabi review](wasabi-tochigi-review.md). Current taxonomy, food safety, growing-task rubrics and full OKF/PROV conformance are not established by these administrative checks.


Downloaded source PDF SHA-256: `65bbcb94257bb410ccde64b565c3beeb14bf4802ab0d944f8fee58ea62939440`. This identifies inspected bytes, not source accuracy or permission to redistribute the publication.
