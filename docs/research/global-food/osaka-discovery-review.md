# Osaka traditional-vegetable discovery review

Codex, 2026-12-31; working tree after `45b44e0`. Previous goal turn was progress: Celina identity and food-batch limits were committed and pushed. This pass starts a new regional discovery queue while preserving the full global objective.

## Inspected origin

`osaka-prefecture-2026` is Osaka Prefecture's [なにわの伝統野菜](https://www.pref.osaka.lg.jp/o120090/nosei/naniwanonousanbutu/dentou.html), page ID 29193, updated 26 June 2026. Read its introduction, criteria and all 26 individual entries in original Japanese HTML. It reports the May 2026 addition of 河内一寸空豆. The prefectural list is the scope of this crosswalk, not a census of all Osaka food plants or a representation of every Japanese food culture.

Its recognition criteria include historical cultivation, identifiable planting-material provenance and production within the prefecture. Some entries have further stock, location or cultivation qualifications. Recognition is not conferred on any similar home-grown crop by inclusion in this Almanac. No logos, photographs, production dates, sizes, historical stories or recipes are reproduced here.

Other search results showed older totals or city-specific schemes. They were discovery leads only and were not used to override this dated prefectural page. The linked seed-shop list, certification rules and leaflet remain next-source leads, not inspected production evidence.

## Crosswalk and identity boundaries

[osaka-discovery.csv](osaka-discovery.csv) retains all 26 original names and their individual heading locators. These are source labels, not scientific taxa. Seven source entries lead to six new queued candidates; the other nineteen require local-selection or harvest-purpose review within existing hubs. Two shiro-uri entries share a discovery umbrella but must remain distinct selections in subsequent research.

The new candidate records are questions, not six verified new species. None receives a crop page or an inherited passing rubric merely because it has a name. Existing-hub mappings are provisional research destinations; they do not prove species identity, cultivar equivalence or local route completeness.

Keep the following distinctions when researching:

- Leafy brassica names need botanical and maintained-stock resolution before choosing an existing species hub.
- Pickling-melon selections need their own harvest endpoint and processing evidence; sweet-melon routes do not supply those decisions.
- A regional hot pepper cannot inherit a jalapeno or frutescens identity from pungency alone.
- Aquatic edible organs require species verification; similarity of English names is insufficient.
- Seedling, leaf, flowering-shoot, fresh-seed and storage-organ purposes remain separate from their parent crop's other uses.
- Named taro, onion, root and fruit selections need stock provenance and local methods, even when an appropriate broad crop hub exists.

The target registry contains six additional queued records. Existing next actions retain their earlier gaps and now point to this crosswalk. Earlier crop reviews remain intact; no existing horticultural claim was re-reviewed or promoted.

## Research sequence

1. Pilot **Suita kuwai**: inspect municipal/research-institute identity and propagation sources, authenticate starting material, establish a container or bed-water arrangement, nutrient/water management, lifting and cooking requirements. Do not borrow a Chinese-water-chestnut procedure.
2. Resolve the three leafy candidates, then author one complete local route before expanding the pattern. Preserve leaf and flowering-shoot purposes where relevant.
3. Resolve the two shiro-uri selections separately, including picking stage and tested preservation evidence.
4. Investigate the named pepper, then the existing crop hubs' local selections. Consult the prefecture's seed-material leads and current regional extension/research guidance.
5. For every collection, walk material selection, establishment, care, harvest and failure response; score all ten rubric dimensions and run standalone checks. Record climate and system evidence separately. A source's seasonal market window is not automatically a sowing calendar.

The regional queue covers home beds, containers, greenhouse and requested water-based systems as research questions. Assess support or missing evidence for each; do not invent settings to fill cells. Commercial or institutional trials need explicit household-scale interpretation. Osaka discovery does not close the Japan queue or the named Osaka anchor.

## Schema and tooling

The existing PDF crosswalk schema remains unchanged. The checker now also accepts an HTML schema: `source_id,source_locator,source_label,target_id,mapping_status`. This is a contributor convention outside OKF, not a new concept field. It avoids fictitious page numbers and calling common names taxa. Both schemas require nonempty values, unique source-entry keys, known target IDs and recognized mapping statuses. The checker proves joins only; it does not fetch or interpret a source, verify botanical mapping or establish exhaustive coverage.

## Rubric disposition and checks

No new OKF concept or complete crop route is published in this discovery pass. Crop rubric scoring awaits authored evidence; the queue is not a batch of passing references. The crosswalk was manually compared with the 26 entry headings in order. Exact local names are retained for retrieval; translations in candidate names are navigation labels.

Validation passed: inventory reconciliation (512 candidates, 494 linked profiles, 22 system queues); Osaka HTML crosswalk (26 joins: 7 new, 19 purpose-review); unchanged East Sudan PDF crosswalk (34 joins); nine invalid fixtures covering duplicate entries, unknown targets, blank locators, invalid statuses and a zero PDF page; review-document relative links; and `git diff --check`. No installed bundle files changed, so full bundle and standalone-install checks were not rerun. These checks establish registry consistency, not botanical accuracy or crop-route conformance. Full global, regional and system coverage remains unassessed.
