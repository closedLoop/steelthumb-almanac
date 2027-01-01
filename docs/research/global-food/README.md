# Global food almanac research

Active objective: cover home- and market-garden food crops, microgreens, cultivated mushrooms, staples, gourmet ingredients, herbs and spices across the world's climates and food cultures, in homes, greenhouses, beds, aquaponics, hydroponics and aeroponics. This objective is not reduced to the current inventory or to crops familiar in English-language extension publications.

## Target registry and evidence meaning

[targets.csv](targets.csv) is the editable candidate registry; [targets.md](targets.md) is its generated readable view. The first inventory contains 440 candidate names/purposes, including all 34 crop hubs present at initialization. **This is not 440 verified species or 440 proven home-growing opportunities.** Named groups must be resolved into species, cultivar groups and edible purposes. Synonyms and overlapping purposes must be joined before totals can represent distinct crops. Microgreens are harvest-stage routes linked to their underlying crops, not new taxa. Existing pages cover limited conditions and remain `scoped-draft`, never globally complete by inheritance.

`editorial-candidate` means a research proposal whose identity, cultivation feasibility and food use still require inspection. `worldveg-genebank` means the crop group appears in the inspected WorldVeg collection overview, not that a cultivation protocol has been researched. `existing-bundle` points to a real file but does not certify its rubric score. The CSV is contributor administration, not an OKF schema extension or installable knowledge.

Inspected discovery evidence, 2026-09-27:

- [WorldVeg genebank overview](https://www.worldveg.org/what-we-do/worldveg-genebank/), paragraphs under “World's Largest Public Vegetable Genebank”: names its priority solanaceous, cucurbit, legume and traditional vegetable groups. This supports retaining African and Asian traditional vegetables in the research queue. It does not establish yield, climate fit or permission to obtain seed.
- [FAO, Agriculture food and nutrition for Africa, chapter 5](https://www.fao.org/4/w0078e/w0078e06.htm), chapter outline and “Food diversification”: identifies home gardens and underexploited traditional crops as parts of food diversification. Historical statistics and nutritional claims are not adopted here.
- [Maryland microgreen guide](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors), suitable vegetables and growing instructions, revised March 2026: provides the first indoor harvest-stage route. The guide's crop examples are leads for later crop-specific microgreen work, not proof of one interchangeable seed rate.

FAO's aquaponics PDF at `https://www.fao.org/4/i4021e/i4021e.pdf` and Penn State's home microgreens HTML returned reader errors during this pass. No cultivation claim is attributed to those unread artifacts. Seek publisher downloads or other primary guidance next.

## Coverage axes

[coverage.yaml](coverage.yaml) records the required climate, geographic/cultural and system research queues. These are planning dimensions, not new botanical or OKF taxonomies. Every target must be assessed against each axis. An unexamined combination is **unassessed**, not unsuitable and not supported. Do not fabricate a recommendation for every combination: use evidence to distinguish supported, conditionally feasible, unsuitable, conflicting and unresolved contexts. A controlled room does not inherit the outdoor climate of its street address.

Location names anchor discovery; neither nations nor cultures have one climate or one cuisine. Preserve local names and languages, cultivar, altitude, latitude/day length, seasonal rainfall, air/root temperatures, frost and heat exposure, humidity and disease pressure where relevant. Seek institutions and grower evidence within the place being described. Record traditional knowledge with named community/contributor credit and appropriate publication/reuse permission; a general regional source does not speak for every community.

Start with Oakland, Osaka, Nairobi, Ontario, Sweden, Sudan, Poland and Cyprus as explicitly requested anchors, while retaining all other regional queues. Verify precise locations within large regions before deriving calendars. Cultural use, species origin and present cultivation geography are separate claims.

## Review-backed route navigation

The [route evidence map](route-evidence-map.md) is a partial, snapshot-checked index into scoped reviews, using the existing target and context IDs. Its [contract](route-evidence.md) distinguishes mapping gaps from research gaps. It does not infer climate from country, create a suitability matrix, or change crop-level/global status. The initial two mappings are a pilot; older reviews still need manual scope inspection before backfilling. Run `python scripts/route_evidence_map.py` to detect stale references/output and `--write` to regenerate the navigation after reviewing inputs.

## Review notation and legacy assessments

The [review notation queue](review-rubric-queue.md) identifies current registry-linked assessments needing scale, representation or parsing inspection. Its [contract](review-rubric-inventory.md) distinguishes raw ratings, possible weighted points and deliberate NR assessments. Regenerate it with `python scripts/review_rubric_inventory.py --write` after changing registry review links or scanned reviews. A current report does not establish evidence quality or global completion.

## Work sequence and quality gates

1. Resolve duplicate identities and edible purpose. Examples needing immediate checks: ube versus the Dioscorea alata row; lulo versus naranjilla; Chinese versus garlic chives; roselle leaf/calyx versus hibiscus calyx. Keep cultivar and harvest-stage distinctions when they change the task.
2. Research a complete representative route for each new production method before expanding it: indoor microgreen tray; substrate-grown cultivated fungus; greenhouse bed; hydroponic nutrient film; deep-water culture; substrate fertigation; aquaponic media/raft; aeroponics. Do not label a pot of soilless compost as a complete recirculating hydroponic protocol.
3. Interleave region and crop groups: African traditional vegetables, East/Southeast Asian greens and gourds, South Asian pulses/spices, Andean roots/grains, Mediterranean/West Asian staples, temperate/cold-season crops, tropical fruit and Pacific staples. This is queue balancing, not a claim of exclusive cultural ownership.
4. Author in the existing concept-type organization. Crop hubs link to the authoritative procedures and systems; conditions belong on claims. Keep global research administration outside the bundle. The [cultivated-fungi convention](../../ontology.md#cultivated-fungi-convention) extends `Crop` without changing types or paths. Preserve the distinction between spawn, prepared blocks and fruiting, and do not treat strain names as plant cultivars.
5. For each route, inspect actual passages, quantify settings with their units/basis, and walk material → establish → maintain → harvest → investigate. Include edible-stage and preparation constraints where needed; mature edible fruit does not establish edible seedlings. Separate room/greenhouse operating requirements from local seasonal production guidance.
6. Apply the existing [rubric](../../../.agents/skills/build-crop-knowledge/references/RUBRIC.md), retaining all ten ratings and deductions. No automatic score from file presence, no generated claims from crop-name substitution, and no moving a route to reviewed with missing evidence. Run repository and standalone bundle checks. A passing partial draft does not close its unresolved contexts.
7. Reconcile the registry against regional crop inventories and specialist sources repeatedly; add omitted candidates. Completion requires evidence of coverage against those inventories and the requested axes, not merely exhausting this initial list.

The user also requests comprehensive organization. Preserve stable paths, source-keyed claims, cultivar boundaries, units, explicit adaptations and source/review/outcome distinctions. No numerical nutrient recipe, substrate treatment, aquaculture compatibility or pesticide instruction can be generalized from an unrelated system. No field results are asserted without supplied observations.

## Progress and continuation

The preceding goal turn made concrete progress: batch 2 added ten crop hubs and thirty procedures with a recorded review. Current inspection confirms 149 bundle documents before this global expansion. There was no pre-existing global registry in the worktree.

This pass establishes the global candidate/coverage registry and starts the first indoor microgreen route. [The route review](microgreens-pilot-review.md) records its exact status. Next work: finish identity reconciliation; inspect aquaponics and hydroponic primary manuals; build a cultivated-fungus pilot with explicit identity/substrate/hygiene/fruiting boundaries; then add African traditional vegetable and East Asian crop routes with local sources. The full objective remains active and far from complete.

Regenerate/check the inventory with `python scripts/global_food_inventory.py`. The script checks administrative integrity, not research truth, crop suitability, rubric fidelity or exhaustive world coverage.

## Cultivated-fungus continuation

The [oyster pilot review](oyster-pilot-review.md) adds a purchased-block first-flush route and records why substrate preparation, regional performance and repeat-flush rehydration remain unfinished. Four OKF pages were added. The registry now links 35 crop hubs; the candidate count remains 440. Next research should extend production methods and region-specific crop coverage, not multiply product-kit pages as a substitute for the global scope.

## African leafy vegetable continuation

The [regional review](african-leafy-review.md) adds leaf amaranth, spider plant and jute mallow, four procedures including shared transplant handling, and a source catalog. The registry links 38 crop hubs. The soil-bed routes retain South African source context; spider transplanting is conditional because sources conflict. Seed propagation, food preparation, regional transfer and controlled-environment systems remain open. Next work should resolve this propagation gap and establish an actual hydroponic or aquaponic route while continuing regional crop discovery.

## Aerated hydroponic lettuce continuation

The [hydroponic pilot review](hydroponic-lettuce-review.md) documents a home aerated DWC route linked from the existing leaf-lettuce profile: setup, seedling establishment, nutrient monitoring, picking and reset. Three concepts and 24 claims were added without inventing another lettuce taxon. Passive root-air-space rules remain separate. Crop-specific aquaponic, NFT and aeroponic procedures, regional feasibility and named nutrient/cultivar inputs remain open; the global objective is still active.

## Japan / Osaka komatsuna continuation

The [komatsuna pilot review](komatsuna-japan-review.md) adds a Japanese crop hub, Wakami cultivar and three growing procedures plus source notes. MEXT identity, Osaka’s March 2025 production manual, Japanese supplier instructions and regional pest research retain their individual scope. The registry now links 39 crop profiles. Container guidance remains partial; one Japanese collection does not close the Japan, Osaka, temperate-climate or greenhouse queues. Next work includes completing a consistent container branch, broadening East Asian crops, and continuing aquaponic/aeroponic research.

## Aquaponic media-bed lettuce continuation

The [aquaponic review](aquaponic-lettuce-review.md) assesses four concepts and 25 claims linked from the existing lettuce hub. The FAO manual that was inaccessible during initial discovery was subsequently downloaded from a GoFarm Hawai‘i mirror; its actual text supplies the evidence. The route starts with an established system and retains fish requirements, water-test interpretation and crop management as distinct decisions. New-system commissioning, species compatibility, supplementation, nursery inputs and regional climate control remain unfinished. The registry still links 39 crop profiles; no new lettuce taxon or globally completed system is counted. Next research should address these system dependencies alongside the remaining regional crops and aeroponics queue.

## Cowpea / East African pulse-and-leaf continuation

The [cowpea review](cowpea-review.md) adds five documents and 31 claims, with distinct Kenyan seed-crop, WorldVeg leaf-bed and Maryland shell-pea branches. Kew and NParks identify the species and related yard-long group; Kenyan leaf-handling guidance retains named University of Nairobi authors. Harvest timing disagreements, storage gaps and untested combinations remain visible. The registry now links 40 crop profiles; 440 candidate rows still do not represent verified distinct taxa. Next work includes named regional selections, complete storage/preparation, leaf-removal evidence and controlled-system routes, alongside the other regional and crop queues.

## Aeroponic method evidence and readiness continuation

The [aeroponic methods review](aeroponic-methods-review.md) adds four concepts and 23 claims: root-chamber system guidance, a readiness task, lettuce experiment comparison and source notes. Davis continuous-spray channels, Lucknow intermittent mist and CIP seed-potato equipment guidance remain distinct. Missing recipe volume and spray specifications prevent claiming a complete home aeroponic food route; entity rubric scores do not close that task gate. Existing lettuce and potato hubs link the work, with no additional crop counted. Next work is a complete reproducible crop/equipment/nutrient protocol, food harvest and reset, alongside the remaining regional crops and systems.

## Dill / Swedish culinary-purpose continuation

The [dill review](dill-review.md) adds six concepts and 19 claims with five inspected sources. Swedish krondill, fresh leaves and ripe seed retain different harvest endpoints; Runåbergs Mammuth remains distinct from similarly named selections. UK soil/pot and Utah guidance preserve their scopes. The registry now links 41 crop profiles; Swedish local adaptation, pot feeding, preservation and controlled systems remain unfinished. Next research should broaden regional crop coverage and resolve these concrete route gaps. The global objective remains active.

## Roselle / karkade and leaf-purpose continuation

The [roselle review](roselle-review.md) adds seven concepts and 30 claims from eight inspected sources. Two overlapping candidate purposes link one crop hub, bringing the registry to 42 linked profiles. Sudan trial methods, temperate cultivar flowering, tropical nursery guidance and leaf/calyx harvest remain distinct. Wet-year failure and harvest-mass confounding are retained. Complete local Sudan routes, pots, controlled systems and preservation are still open; no region or system queue is closed.

### Fava bean soil routes and regional evidence

Added a [fava bean collection](../../../skills/steelthumb-almanac/references/crops/fava-bean.md) with Windsor supplier identity, direct sowing, care/investigation and fresh/dry harvest endpoints. The [review](fava-bean-review.md) records seven concepts, nine sources and 25 claims. Santa Clara food production is separated from cover cropping; historical Cyprus trials and Ontario feed guidance retain their applicability limits. Preventive tip-pinching disagreement remains visible. Pot depth, stored-staple handling and controlled systems are still open; all global coverage remains unassessed.

### Okra: warm soil and protected pots

Added [okra](../../../skills/steelthumb-almanac/references/crops/okra.md), an Arka Anamika breeder profile, three procedures, regional guide and source catalog. The [author review](okra-review.md) covers 24 claims from six sources. Georgia direct sowing, UK young-plant pots and Indian climate/cultivar evidence retain different scopes. Nursery temperature disagreement, African source-access failure, greenhouse operating gaps and unfinished food/system routes remain explicit.

### Common buckwheat grain

Added [common buckwheat](../../../skills/steelthumb-almanac/references/crops/buckwheat.md), four procedures, a regional/processing guide and source catalog. The [review](buckwheat-review.md) covers 24 claims from Ontario, Missouri, Pacific Northwest and Polish guidance. Harvest and drying operations are separated from dehulling and food preparation. The moisture disagreement and household processing bottleneck remain explicit; microgreens and controlled systems are still queued.

Shiitake now has a scoped outdoor hardwood-log collection with an explicit wax-temperature conflict and separate incubation/forcing steps. See the [author review](shiitake-review.md); local strain, measured moisture, food processing and other systems remain open.

Saffron adds a soil-grown spice route through flower harvest, drying and dormant-corm renewal, with UK/Vermont differences retained. See the [author review](saffron-review.md); complete containers, greenhouse operation, analytical drying and broader cultural coverage remain open.

Fenugreek joins leaf and seed targets at one crop hub, with CO 1 and separate regional/protected-trial evidence. See the [author review](fenugreek-review.md); repeated leaf cutting, seed storage measurement and microgreen routes remain open.

### Ginger addition

[Ginger review](ginger-review.md) records seven draft concepts and 23 source-linked claims: Florida container establishment/care, distinct baby and mature harvest, partial mature storage, and separate Delaware/Tamil Nadu regional guidance. Baby storage has an unresolved temperature conflict; field depth, quantified curing and soilless routes remain open. This addition does not close any global coverage axis.

### Turmeric addition

[Turmeric review](turmeric-review.md) records seven draft concepts, including Suvarna, and 20 source-linked claims. Florida containers and Tamil Nadu field establishment remain distinctly scoped. Turmeric light settings, dried-spice endpoints, seed storage and soilless systems need further research; no global axis is closed.

### Pak choi addition

[Pak choi review](pak-choi-review.md) records six draft concepts and 18 source-linked claims, including Joi Choi F1. Distinct sowing depths, stage-specific harvest and maturity-clock wording remain explicit. Container depth/nutrients and complete soilless methods are unresolved; a UH hydroponic IPM deck is inspected orientation, not a production recipe.

### Shiso addition

[Shiso review](shiso-review.md) records five draft concepts and 20 claims from Japanese publisher guidance. Green/red leaf purposes, pot dimensions and physical picking are documented. Conflicting germination temperatures remain separate claim records; nutrient-label inputs and protected/soilless methods remain open. The perilla-seed target is not closed by leaf-shiso coverage.

### Identity reconciliation

[Identity decisions](identity-decisions.md) resolves three overlapping pairs into shared future research tracks: Chinese/garlic chives, lulo/naranjilla, and ube/Dioscorea alata. Six original discovery rows remain, with purpose/cultivar distinctions and explicit lead targets. They remain queued; no cultivation completion is inferred from identity.

### Garlic chives addition

[Garlic chives review](garlic-chives-review.md) records six draft concepts and 15 claims, including Green Road. Chinese-chives and garlic-chives rows now share one hub. Establishment-year recovery, retained cutting height and supplier-specific cut limits remain distinct; container, renewal and other product/system routes remain open.

### Pearl millet addition

[Pearl millet review](pearl-millet-review.md) records five draft concepts and 15 claims. Indian field guidance and Georgia depth/storage differences remain scoped separately; local cultivar/nutrient inputs, calibrated home storage and African methods are unfinished. The [research trail](pearl-millet-research.md) retains failed source access.

### Finger millet addition

[Finger millet review](finger-millet-review.md) records five draft concepts and 16 claims. Ugandan direct-sowing/thinning, East African blast hygiene and separately scoped Indian harvest methods are documented. Seed-rate conflict, precise sowing depth, irrigation and calibrated storage remain open; no global or system queue is closed.

### Grain sorghum addition

[Grain sorghum research packet](sorghum-grain-research.md) records inspected Ugandan and northeastern Nigerian production guidance plus FiBL alternatives. Depth and fertilizer ambiguities remain explicit; Sudan's country coverage is not inferred from the Sudan-savannah zone label. The [author review](sorghum-grain-review.md) now records five draft concepts and 18 claims. Local cultivar, nutrient placement, irrigation and measured food storage remain unfinished.

### Blackcurrant addition and currant scope

[Blackcurrant review](blackcurrant-review.md) records seven draft concepts and 16 claims, including Ben Sarek and stage-specific pruning. UK container and Ontario ground guidance remain separately scoped; Nordic overwintering and local cultivar/site suitability remain open. The original currant umbrella is retained, with explicit blackcurrant, redcurrant and whitecurrant rows; only blackcurrant links a draft profile.

### Chickpea addition

[Chickpea review](chickpea-review.md) completes the author assessment of five draft concepts and twelve claims. Supplier nursery establishment, UK green picking and dry-seed recovery retain separate applicability. Fertility and rotation disagreements, container setup, local inoculant choice and measured storage endpoints remain open. The registry now links 68 crop profiles; no global coverage axis is closed.

### Mungbean grain addition

[Mungbean review](mungbean-review.md) records six draft concepts and fourteen claims, including CO 9. Cambodian, Tamil Nadu and historical Upper Midwest establishment settings remain separate. Complete local inputs, containers, measured home drying, sprouts and microgreens remain unfinished. The registry links 69 crop profiles; no global coverage axis closes with this addition.

### Adzuki addition

[Adzuki review](adzuki-bean-review.md) records six draft concepts and thirteen claims, including Takii Tamba Dainagon. Japanese cultivar/season differences and generic-versus-supplier feeding remain visible. The pot route is partial; local nutrition, pests, calibrated storage and controlled systems remain open. The registry now links 70 crop profiles, without closing any global coverage axis.

### Global food, beverage, fungi and microgreen expansion, 2026-11-14

The target registry expanded from 458 to **497 candidate rows** (+39 additional citrus, brewing, caffeinated/herbal infusion, aperitif, spice, sweetener, coastal, and regional staple crops) and added **159 scoped-draft crop collections** (`blueberry` and `hops` pilots plus five coordinated authoring waves).

- **Registry coverage**: **496 / 497** candidate rows (**99.8%**) link to **485** distinct crop profiles in [targets.csv](targets.csv) (accounting for 11 shared-hub purpose/synonym pairs and keeping only the generic `currant` umbrella discovery row intentionally `queued`).
- **Bundle scale & verification**: **2,700** indexed concepts (`bundle_index.py`) across **2,701** OKF documents, **8,878** claims, and **16,459** local references (`check_bundle.py`).
- **Disambiguations**: [Identity decisions](identity-decisions.md) records explicit splits for `safou` vs. `african-plum`, `agretti` vs. `land-seaweed-salsola`, `chestnut-mushroom-cultivated-pholiota` vs. `chestnut` vs. `button-cremini-portobello`, `chicory-root` vs. `chicory-forcing`, `cape-gooseberry` vs. `ground-cherry`, `kapoor-temperate-tulsi` / `vana-tulsi` vs. `holy-basil`, and the `currant` umbrella.
- **Draft & unassessed boundaries**: All added collections remain `status: draft` with `global_coverage: unassessed`. Reaching >=95% breadth across the expanded food-and-drink registry provides initial sourced establishment, care/diagnostic, and harvest/processing routes, not completed global regional/system coverage or real field-report validation.


## Complete bundle navigation

The bundle index is generated from concept frontmatter by `python scripts/bundle_index.py --write`. It preserves index metadata and lists every concept under its declared type, sorted by title; crop pages remain the task-oriented entry points. Run `python scripts/bundle_index.py` without `--write` to detect stale titles, missing entries, misplaced sections or other differences from the complete catalog. Unknown concept types fail until an explicit section is added. This navigation check does not establish citation fidelity, route usability or global research completion.

After adding or renaming concepts, regenerate the index and run the bundle checker as usual. Generated descriptions come from each concept; improve the source page rather than hand-editing the catalog. See the [navigation audit](index-navigation-review.md) for the repair baseline and validation scope.


## East Sudan discovery reconciliation, 2026-12-31

[Regional inventory review](east-sudan-discovery-review.md) and [source-to-target crosswalk](east-sudan-discovery.csv) add seven previously unlisted candidates and flag three food-purpose gaps in existing targets. The registry now contains **506 candidates and 487 linked profiles**; new candidates remain queued and all global coverage remains unassessed. This is discovery progress, not a crop-route or regional completion claim.

Validate crosswalk joins with `python scripts/check_regional_discovery.py docs/research/global-food/east-sudan-discovery.csv`, then regenerate the target view with `python scripts/global_food_inventory.py`. Source inspection and identity/purpose decisions remain manual. Begin the new research queue with `grewia-tenax` as described in the review; preserve the remaining regional and system queues.

## Grewia tenax research increment, 2026-12-31

[Grewia tenax review](grewia-tenax-review.md) adds four draft concepts and six inspected claims: identified-stock identity, seed cleaning, browsing protection, nursery context and fruit-use/readiness boundaries. The registry now links **488 profiles across 506 candidates**. Complete establishment and fruit processing remain unresolved; no global coverage axis closes. Continue with the nursery and production evidence gaps in the review and the remaining East Sudan candidates.

## Grewia villosa research increment, 2026-12-31

[Grewia villosa review](grewia-villosa-review.md) adds four draft concepts and six inspected claims, keeping the Ethiopian presowing task, genus-level protection statement and fruit cues within their source scopes. A commercial identity discrepancy and inaccessible SANBI guidance remain explicit. The registry now links **489 profiles across 506 candidates**. Complete nursery, production and processing routes remain unresolved; global coverage is unassessed. Continue regional operational evidence work and the remaining dryland fruit candidates, including desert date.

## Desert-date research increment, 2026-12-31

[Desert-date review](desert-date-review.md) adds five draft concepts and ten inspected claims. Handbook preparation, experimental nursery settings and fruit-purpose care remain separate; source-specific ripeness descriptions and part-specific food-processing gaps are explicit. The registry now links **490 profiles across 506 candidates**. No global coverage axis closes. Continue regional operational evidence and the remaining East Sudan candidates, including Christ-thorn jujube.

## Christ-thorn jujube increment, 2026-12-31

[Christ-thorn review](christ-thorn-jujube-review.md) adds four draft concepts and eight inspected claims, with separate navigation from ordinary jujube. It preserves current identity, handbook preparation and the distinct branches of a recent propagation study. The contributor research skill now explicitly checks experimental branches before combining settings. The registry links **491 profiles across 506 candidates**; full nursery, mature production and food handling remain incomplete. No global coverage axis closes.

## Capsicum frutescens increment, 2026-12-31

[Capsicum frutescens review](capsicum-frutescens-review.md) adds seven draft concepts and sixteen inspected claims, including a named Tabasco supplier selection, nursery and planting routes, care and physical harvest. General UK guidance remains distinct from supplier-specific instructions; the feeding-stage difference is explicit. The registry now links **492 profiles across 506 candidates**. Regional bird-pepper identity, tropical calendars, mature container performance, full protected/soilless operation and preservation remain open; no global coverage axis closes.

## Osaka regional discovery, 2026-12-31

[Osaka discovery review](osaka-discovery-review.md) maps the prefecture's 26 named entries in [an HTML-source crosswalk](osaka-discovery.csv). Seven entries create six queued candidates; nineteen flag local-selection or purpose work in existing hubs. The registry now has **512 candidates and 494 linked profiles**. These are research mappings, not species counts or completed Osaka routes. Start with the Suita kuwai pilot in the review.

`python scripts/check_regional_discovery.py docs/research/global-food/osaka-discovery.csv` checks the new heading-locator format. The earlier East Sudan PDF format remains supported. Both are contributor administration; the installable bundle and its schemas are unchanged. All regional, climate and system coverage queues remain open.

## Cyprus food-map reconciliation

The [Cyprus discovery review](cyprus-discovery-review.md) records 18 research-owner joins from 17 plant-focused product entries in a government food map, plus explicit screening decisions for its remaining entries. Two missing candidates are queued; 15 existing-purpose reviews and one existing mapping preserve regional gaps. The [crosswalk](cyprus-discovery.csv) is administrative evidence, not a cultivation or processing protocol. Current totals belong to the generated registry; neither this selected map nor its reconciliation establishes complete Cyprus coverage.

## Australian discovery increment, 2026-12-31

The [Australian native-food discovery review](australian-native-food-discovery-review.md) and [source crosswalk](australian-native-food-discovery.csv) add fourteen queued candidates: thirteen AgriFutures project labels and a murnong identity group. The registry contains **528 candidates and 502 linked profiles** after this increment. Candidate counts are not species counts; no growing route or regional coverage closes. The review records the next lemon-myrtle research pilot and a skill update addressing commercial-inventory selection bias. Validate the crosswalk with `python scripts/check_regional_discovery.py docs/research/global-food/australian-native-food-discovery.csv`.

## Lemon myrtle research increment, 2026-12-31

The [lemon-myrtle review](lemon-myrtle-review.md) adds five draft OKF concepts and sixteen claims covering culinary-stock identity, nursery establishment, leaf picking and suspected-rust referral. The registry now links **503 profiles across 528 candidates**. Propagation, first-harvest readiness, drying/storage and protected or water-based systems remain incomplete. The original RIRDC report could not be recovered; inspected horticultural sources support only the stated partial scope. No regional or global coverage closes.

## Finger lime research increment, 2026-12-31

The [finger-lime review](finger-lime-review.md) adds four draft concepts and twelve claims for identity, regional establishment decisions and ripe-fruit picking. The registry now contains **528 candidates and 504 linked profiles**. Stock-specific planting/input details, cultivar/rootstock evidence, containers and food handling/storage remain open; no global or regional queue closes.

## Muntries research increment, 2026-12-31

The [muntries review](muntries-review.md) adds four scoped concepts and ten claims covering identity, supplier care/trellis guidance and controlled-pollination evidence. The registry now links **505 profiles across 528 candidates**. Nursery clone/donor selection, complete establishment, physical harvest and storage remain unresolved. The recovered RIRDC report supplies the next propagation-research lead; global and regional coverage remain unassessed.

## Muntries propagation follow-up, 2026-12-31

The [propagation review](muntries-propagation-review.md) adds three concepts and seven claims for semi-hardwood material preparation and interpretation of cutting/seed trials. The registry remains **528 candidates and 505 linked profiles**. Complete rooting, hardening, planting and food handling remain open. The research skill now explicitly checks propagation endpoints, denominators and solvent controls.

## Mountain pepper research increment, 2026-12-31

The [mountain-pepper review](mountain-pepper-review.md) adds four draft concepts and seven claims covering identity, leaf/berry purpose selection, sexed nursery stock and regional care checks. The registry now links **506 profiles across 528 candidates**. Establishment, separate harvesting and storage, and protected/water-based routes remain incomplete; no global coverage queue closes. Existing research skill rules handled these boundaries without further changes.

## Anise myrtle research increment, 2026-12-31

The [anise-myrtle review](anise-myrtle-review.md) adds four draft concepts and nine claims covering authority-specific botanical names, regional care and physical leaf picking. The registry now links **507 profiles across 528 candidates**. Nursery selection, propagation/establishment, sustainable harvest and preservation remain incomplete; no global queue closes. The research skill now preserves alternative taxonomic treatments and concept dates when reconciling crop names.

## Riberry research increment, 2026-12-31

The [riberry review](riberry-review.md) adds four draft concepts and nine claims for species identity, regional care, fruit-damage checks and physical hand harvesting. The registry now links **508 profiles across 528 candidates**. Nursery selection, propagation/establishment and food handling remain incomplete; container and protected/water-based routes are unassessed. No global coverage queue closes, and no additional skill rule was needed.

## Davidson plum research increment, 2026-12-31

The [Davidson-plum review](davidson-plum-review.md) adds four concepts and eight claims: a species-group hub plus D. jerseyana care and physical picking guidance. The registry now links **509 profiles across 528 candidates**; one group profile does not count as three completed species routes. Propagation, establishment, conflicting phenology and food handling remain open, as do the separate D. johnsonii and D. pruriens routes. No global coverage queue closes.

## Davidsonia jerseyana reproductive follow-up, 2026-12-31

The [reproductive-evidence review](davidson-reproductive-review.md) adds one Guide and three claims from the original 2004 recovery plan, qualifying season, germination and pollination assumptions. Counts remain **528 candidates and 509 linked profiles**. Original trial methods, complete nursery inputs and the other species' routes remain open; no global coverage queue closes.

## Lemon aspen research increment, 2026-12-31

The [lemon-aspen review](lemon-aspen-review.md) adds four concepts and eight claims for A. acidula identity, scoped cultivation, hand collection and comparison of historical cold-handling instructions. The registry now links **510 profiles across 528 candidates**. Propagation/establishment, white-aspen cultivation and complete food handling remain open; no global queue closes. The original quality sheet was visually checked, including its actual title and distinct freezing instruction.

## Desert lime research increment, 2026-12-31

The [desert-lime review](desert-lime-review.md) adds four concepts and six claims for species identity, grafted-stock questions, young-tree shelter and ripe-fruit collection. The registry now links **511 profiles across 528 candidates**. Rootstock-specific establishment, pruning and food handling remain open; no global coverage queue closes.

## Historical review navigation, 2027-01-01

The [navigation audit](review-navigation-audit.md) restores 35 missing registry links to existing scoped reviews. Research statuses and global coverage are unchanged; these links do not reassess later additions or establish complete growing routes.

## Japanese forest-plant discovery, 2027-01-01

The [discovery review](japan-forest-plant-discovery-review.md) and [chapter crosswalk](japan-forest-plant-discovery.csv) reconcile eighteen FFPRI regional plant entries: fourteen new research candidates, three existing targets and one chestnut purpose review. Historical names, unresolved food preparation and the manual's selection limits remain explicit. This adds no growing recommendation or regional-completeness claim. Current totals belong to the generated registry; the manual's mushroom section remains a separate reconciliation task.
