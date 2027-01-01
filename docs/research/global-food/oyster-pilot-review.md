# Cultivated oyster mushroom pilot review

Reviewer: Codex, 2026-09-27; uncommitted working tree. Previous continuation classified as **progress**: the current registry, microgreen procedure and its review exist. This pass adds a fungal crop convention and four OKF documents, with 14 new claims. It is an author review, not independent replication or a revision-qualified verification event.

## Reviewed collection

[Crop hub](../../../skills/steelthumb-almanac/references/crops/oyster-mushroom.md), [fruiting procedure](../../../skills/steelthumb-almanac/references/procedures/fruit-oyster-mushroom-kit.md), [indoor block system](../../../skills/steelthumb-almanac/references/systems/indoor-mushroom-fruiting-blocks.md) and [source catalog](../../../skills/steelthumb-almanac/references/sources/oyster-mushroom-research.md). The registry's Pleurotus ostreatus candidate links to a practical oyster production hub; the delivered supplier kit's exact strain/taxonomy remains a label-confirmation task.

Source passages inspected: Cornell commercial-species and production-stage/environment discussion; North Spore two-page instruction PDF, oyster-kit care article and FAQ. All claim statements, quantitative settings and contested reboot passages were compared with those passages. Supplier pages share one origin. No Cornell linked video, chart, economic dataset or production calculator was reviewed. No commercial yield, profitability, comparative performance or therapeutic claim was imported.

## Task walk

- Material: labeled purchased oyster kit, already colonized; retain batch information and inspect arrival condition. It is distinct from spawn and raw substrate. Unexpected arrival color/odor has a supplier-contact action before opening.
- Establish: remove perforated panel, cut X while retaining flaps and packaging, choose humid indoor location outside direct sun. Kit temperature/RH/CO₂ ranges were not established by the inspected instructions; confirm actual strain settings before a controlled-room design or a climate-specific feasibility claim.
- Maintain: mist the cut area at least twice daily; source-specific loose humidity tent has ventilation holes and is removed at pinning. Neither a sealed bag nor hydroponic root nutrient dosing is substituted.
- Harvest: cap margins still slightly curled under; twist cluster at base or cut, remove substrate debris, cook thoroughly. Source timing estimates differ, so cap stage is used. No harvest weight or fixed first-flush day is promised.
- Investigate: distinguish no pins, dried pins and stringy growth; inspect moisture loss and ventilation before attributing cause; follow source moisture/airflow response and record subsequent growth. Color/odor/identity uncertainty remains a referral, not an edibility diagnosis.

Post-flush rehydration remains unresolved: the booklet's general 20-minute reboot and FAQ's hour-long dry-oyster instruction have separate descriptive claims and source-specific applicability. No averaged soak duration is recommended. Routine continuing care is documented without promising repeat harvest.

## Rubric result

Ratings use [the existing rubric](../../../.agents/skills/build-crop-knowledge/references/RUBRIC.md), I/S/F/C/Q/T/D/G/O/N order.

| Scope | Ratings | Research /40 | Usefulness /40 | Structure/navigation /20 | Total /100 |
| --- | --- | --- | --- | --- | --- |
| Purchased oyster-kit first-flush collection | 3/4/4/4/2/3/3/4/4/4 | 37.5 | 28.75 | 20 | 86.25 |

Deductions and next evidence: identity/applicability lacks the delivered kit's exact strain/taxonomic confirmation; card lacks calibrated temperature/RH/light/CO₂ and strain-specific timing; task completion covers purchased blocks but not substrate preparation or resolved repeat-flush rescue; diagnosis remains preliminary. Inspect exact strain instructions and regional production studies, and ask the supplier to reconcile stage-specific soaking advice before expanding those steps. Missing environmental targets prevent treating this as a complete controlled-room design.

Full source/fidelity/conflict ratings refer to inspected passages supporting the limited assertions, not to exhaustive fungal research. O/N ratings reflect typed relations, claim anchors, crop-card links and standalone checks. No hidden blocker within the first-flush supplier route, which remains a scoped draft. The global fungal/system/climate objective is **not complete**.

## Organization and validation

`Crop` now includes cultivated fungi in CONTEXT and the ontology; `Taxon` describes organism classification rather than only botanical classification. The existing types, directories and claim schema are retained. Strains are not silently treated as cultivars. Spawn, block preparation and fruiting are distinct tasks. No conflict with the bundle-layout ADR was found, and no irreversible architecture decision required another ADR.

Repository and standalone copied-bundle checks both passed: **156 documents, 439 claims, 1398 local references**. The registry check passed with 440 candidate records and 35 linked profiles. `git diff --check` passed. These are structural checks, not complete OKF conformance, PROV validation, food-safety testing or field trials. No garden or mushroom-growing outcome was supplied.

## Straw heat-treatment extension — 2026-12-31

Codex author review, working tree after `3594520`; five new claims. Scope: [straw preparation](../../../skills/steelthumb-almanac/references/procedures/heat-treat-oyster-straw.md), its crop navigation and source-catalog additions. Existing supplier claims were not re-reviewed. This does not renew the earlier whole-kit score or report a field outcome.

Read original Cornell “Four Methods” sections Oysters on Straw, Substrate Treatment and Inoculating and Packing, and NAMA “Preparation of Straw Substrate.” All five adopted claims were compared with the prose. No numerical figure/table supports these claims; photographs, linked manuals and underlying trials were not inspected. UF/IFAS SS662 retrieval failed; snippets supplied no claims. Publication dates remain unspecified.

Task walk: choose supplier-confirmed straw-compatible spawn and a complete subsequent protocol before committing a batch; choose one heat method; monitor its stated temperature basis and duration; drain/cool where established; hand off to the strain protocol. Cornell's substrate-temperature target is distinct from NAMA's water temperature. Cornell's temperature cooling branch is selected explicitly; its shortcut is not a substitute for measuring the hold. NAMA lacks a timing-start convention and cooling endpoint. No combined method, moisture percentage, equivalence, sterilization guarantee, spawn dose or successful culture is inferred. If the thermal record does not establish the hold, the procedure calls for marking the batch unconfirmed and resolving it with the provider rather than inventing a reheating remedy.

Entity ratings use I/S/F/C/Q/T/D/G/O/N. These assess the extension only; source-catalog task completion means locating evidence and its limits.

| Entity / scope | Ratings | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Remaining decision |
| --- | --- | --- | --- | --- | --- | --- |
| Crop navigation extension | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Named strain and complete raw-substrate route still needed. |
| Straw preparation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Obtain probe/load/timing details and inoculation handoff; NAMA cooling remains unresolved. |
| Source-catalog extension | 3/4/4/4/4/3/3/4/4/4 | 37.5 | 33.75 | 20 | 91.25 | Recover UF/IFAS original and named-strain methods; no comparative trial reviewed. |

No release blocker in the explicitly partial draft. Full source/fidelity scores apply only to adopted instructional claims, not global applicability. No new greenhouse, hydroponic, regional, food-storage or independent efficacy coverage is claimed. The crop remains globally unassessed. Priority: retrieve complete original spawn-to-fruiting instructions with dose/mass basis, container, incubation and contamination controls; resolve kit taxonomy/reboot separately.

Skill feedback: the existing requirement to retain temperature type and starting event caught a consequential water-versus-substrate distinction. No skill edit is needed for this increment; the existing rule applies directly.

Validation: repository and standalone copied-bundle checks passed with **2746 documents, 9069 claims and 17077 local references**. Index: **2745 concepts / 7 types**. Registry: **499 candidates, 487 linked profiles, 22 system queues**. Manual claim/body quantities and source locators were checked; `git diff --check` passed. Structural success does not establish complete OKF conformance, field efficacy or global coverage. The next retrieval lead is [UF/IFAS SS662](https://ask.ifas.ufl.edu/publication/SS662); its original remains uninspected.

## Inoculated-bag care extension — 2026-12-31

Previous turn: **progress**, committed/pushed `1792ff0`; clean worktree verified before this extension. Codex author review of the working tree; four new claims in [bag care](../../../skills/steelthumb-almanac/references/procedures/incubate-oyster-straw-bags.md), linked from crop and heat-treatment pages. The full global objective remains active.

The original [UF/IFAS PDF](https://ask.ifas.ufl.edu/publication/SS662/pdf) was retrieved and its protocol prose and publication note read. This resolves the preceding retrieval gap; the earlier failed HTML request remains historical. All adopted settings and actions were compared with their actual passages. No figure supplies an adopted claim, and no photograph inspection is claimed. The companion spawn-making paper and underlying studies remain unreviewed.

Task walk: begin with identified, already inoculated bags under a compatible complete protocol; monitor the incubation room, observe colonization before transition, establish fruiting conditions, inspect suspected contamination and remove affected bags. The source supplies general oyster instructions, not a named-strain trial. The editorial handoff requires provider confirmation before use. Room versus substrate temperature remains explicit. A stalled batch requires checking its records and preparation, not a fabricated rescue dose. This care page does not supply inoculation mass calculations or certify salvaged food.

Material gaps: the preparation dose lacks an explicit wet/dry mass definition; obtain that from the authors or spawn supplier before calculating a batch. Quantitative ventilation, light, strain suitability and harvest/food-handling routes remain unfinished. No average of the preceding thermal methods is created. No kit-only procedure is inherited by straw bags. No global, greenhouse or regional completion claim is made.

| Entity / extension only | I/S/F/C/Q/T/D/G/O/N | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction / next evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Crop navigation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Complete named-strain route remains open. |
| Bag-care procedure | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Confirm strain inputs, environmental control details and harvest handoff. |
| Heat-treatment handoff | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Linked care stages do not resolve preparation uncertainties. Prior thermal claims unchanged. |
| Source-catalog addition | 3/4/4/4/4/3/3/4/4/4 | 37.5 | 33.75 | 20 | 91.25 | Inspect companion methods and resolve dose basis; no independent replication. |

Usable partial drafts; no release blocker within declared scope. Scores concern these changes only and are not a complete renewal of historical supplier/thermal evidence reviews. No field attempt, outcome or revision-qualified verification event is invented. Existing skill rules cover the denominator and temperature distinctions; no skill change was needed.

Validation: repository and standalone copied-bundle checks passed (**2747 documents, 9073 claims, 17085 local references**). Index generation passed (**2746 concepts / 7 types**); inventory passed (**499 candidates, 487 linked profiles, 22 system queues**). Manual source/prose/claim quantity comparison and `git diff --check` passed. These checks do not establish exhaustive OKF conformance, global coverage, food safety or field efficacy.

## Wet-mass inoculation extension — 2026-12-31

Previous turn: **progress**, `094a8c3` committed/pushed; clean worktree verified. Codex author review of four new claims in [supplier inoculation](../../../skills/steelthumb-almanac/references/procedures/inoculate-oyster-straw-bags.md), navigation and source notes. Read the original Field & Forest preparation/inoculation/incubation/fruiting prose and confirmed it by direct HTML retrieval after the web tool labeled its result a rewritten summary. Diagram/video were not inspected; no claim depends on them. Publication date unspecified.

The task now has an explicit denominator and a documented beginner endpoint selected from the supplier's instructions. Mass calculation was checked arithmetically: spawn mass = 0.10 × prepared drained straw mass, excluding container mass. This is not a percentage of final mixture. Cooling retains the substrate-internal measurement basis. Packing uses the source's alternative layering method. Container/strain compatibility and hole diameter require provider confirmation; no numeric input is fabricated. The method is not silently merged with Cornell/NAMA heating or UF/IFAS care. Supplier humidity disagreement is visible in the source catalog; clarification is required before extending that full route.

| Entity / extension only | I/S/F/C/Q/T/D/G/O/N | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction / next evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Crop and existing-procedure navigation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Matched full production route remains open; older claims not re-reviewed. |
| Supplier inoculation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Confirm exact spawn/container and care instructions; no rescue protocol. |
| Source-catalog addition | 3/4/4/4/4/3/3/4/4/4 | 37.5 | 33.75 | 20 | 91.25 | Resolve internal humidity disagreement; no independent comparison inspected. |

Usable scoped drafts without a release blocker in their stated partial scope. No complete global route or field outcome is claimed. Skill rules already require explicit denominators, separate source methods and preserved conflicts; no skill edit needed.

Regional research lead: read the web tool's original two-page [ICAR North Goa extension folder 23/2019](https://cms.kvk7.in/assets/uploads/1718873503.Oyster%20Mushroom%20Cultivation.pdf), including preparation, spawning and cropping prose. It is a separate paddy-straw method, not confirmation of the supplier method. No claims from it are adopted in this increment. A direct download for visual layout/credit verification remained live without producing images and was deliberately canceled; it was not treated as a terminal failure or restarted. Next review should verify the folded-page attribution/layout, preserve the wet-straw dose basis, and inspect the full regional thermal-to-harvest route. Its chemical-treatment and food-storage statements require separate applicability review before any adoption.

Validation: repository and standalone copied-bundle checks passed (**2748 documents, 9077 claims, 17095 local references**). Index generation passed (**2747 concepts / 7 types**); inventory passed (**499 candidates, 487 linked profiles, 22 system queues**). Manual quantity/basis/locator checks and `git diff --check` passed. Structural checks do not establish exhaustive conformance, field efficacy, food safety or global completion.

## North Goa regional extension — 2026-12-31

Previous turn: **progress**, `666cfd8` committed/pushed; clean worktree verified. Codex author review of six new claims in [regional preparation](../../../skills/steelthumb-almanac/references/procedures/prepare-oyster-paddy-straw-goa.md), source notes and crop navigation. The original two-page PDF is now retrieved, rendered and visually inspected, resolving the prior layout/credit gap. The existing local PDF proved readable; a bounded retrieval also completed. No source images or full text are redistributed.

Read the actual folded-page sequence: preparation and spawning on page 2; cropping and publication credits on page 1. Claim support was compared with the source prose and the rendered layout. Attribution is now established by the credit panel rather than extraction order. The thermal branch is kept separate from the chemical method; the latter is not imported. Source statements about nutrition, storage, drying and repeated harvest are not adopted. The original dose ranges remain a paired batch specification, not an inferred fixed percentage. Bag gauge is not silently converted to thickness.

Task walk: confirm cultivated spawn identity and paddy-straw suitability; obtain the missing operational specifications; prepare the thermal batch, document its water temperature and hold, cool, weigh substrate/spawn against the source basis and select the documented bag option. Incubation settings retain the source's limited measurement detail. Before packing/production, filling, ventilation, moisture measurement, contamination handling and complete cropping instructions still require provider/local extension confirmation. This is not a complete spawn-to-food protocol, and North American parameters are not automatically inherited. An unconfirmed thermal hold or abnormal colonization requires recording and referral rather than an invented corrective dose.

| Entity / extension only | I/S/F/C/Q/T/D/G/O/N | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction / next action |
| --- | --- | --- | --- | --- | --- | --- |
| Crop regional navigation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Named strain and complete regional route remain open. |
| North Goa preparation | 3/4/4/4/3/2/3/4/4/4 | 37.5 | 27.5 | 20 | 85 | Confirm load/probe/timing, moisture and bag ventilation; complete cropping handoff. |
| Source-catalog addition | 3/4/4/4/4/3/3/4/4/4 | 37.5 | 33.75 | 20 | 91.25 | No comparative trial reviewed; seek strain-specific regional evidence. |

Usable partial drafts; no release blocker within declared scope. These scores do not renew the earlier methods' reviews, certify food safety, report field outcomes or close a global region/system queue. The source's region is evidence of instructional scope, not a guarantee for every tropical climate. Existing skill requirements adequately cover layout inspection, units, source alternatives and uncertainty; no skill change was needed.

Validation: repository and standalone copied-bundle checks passed (**2749 documents, 9083 claims, 17104 local references**). Index generation passed (**2748 concepts / 7 types**); inventory passed (**499 candidates, 487 linked profiles, 22 system queues**). Manual source/claim/body quantity and attribution comparison and `git diff --check` passed. Structural success does not prove complete OKF conformance, field efficacy or global coverage.
