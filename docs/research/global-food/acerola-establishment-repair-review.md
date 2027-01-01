# Acerola identity and establishment repair

Codex, 2027-01-01. Working tree after `18abe03`. The previous turn made progress by repairing harvest guidance; this pass corrects identity and replaces the pooled cultivation recipe with a Brazilian prepared-ground transplant task. The global objective remains active and incomplete.

## Source inspection and findings

Read Kew POWO's accepted-name records for *Malpighia emarginata* and *M. glabra*, including the latter's heterotypic synonyms. Read the Malpighiaceae site's Malpighia Uses discussion and key, plus Notes and Credits. The accepted species are distinct; *M. punicifolia* L. is placed under *M. glabra*. Nursery misidentification is explicitly discussed. The old automatic synonym treatment could transfer growing advice to unidentified material and is removed.

Downloaded UH-CTAHR F_N-49, checked author/date information and read and visually inspected printed p. 3. The generic Cuttings passage lists acerola but does not independently substantiate the entire earlier acerola recipe. Table 1 p. 4 was inspected as extracted text only and not used as method evidence. No figures or air-layering instructions were adopted.

Downloaded Ana Lúcia Borges (technical editor) and coauthors, *Boas práticas agrícolas para produção orgânica de acerola*, Embrapa Documentos 253, June 2022. Checked publication/author pages and introductory scope; read pp. 45–52 and visually inspected pp. 46, 49 and 50. The new transplant task retains this Brazilian ground context and its actual physical steps. It starts after local site preparation and layout decisions, not with an invented universal soil-amendment recipe. Referenced predecessor trials were not independently inspected.

Also retrieved the 2023 *Sistema produtivo da acerola* chapter from the [Embrapa repository](https://ainfo.cnptia.embrapa.br/digital/bitstream/doc/1162484/1/Sistema-produtivio-acerola-2023.pdf). Inspected extracted passages around PDF pp. 75–79, printed pp. 84–88; other requested extracts were partly truncated and are not counted as inspected. These passages repeat parts of the 2022 guidance, include inconsistent hole-unit/depth wording, and provide additional layout alternatives. They are not adopted as independent corroboration or merged into the transplant task. Resolve original references and internal discrepancies before using that chapter operationally.

The [prior harvest review](acerola-harvest-repair-review.md) still describes the unchanged harvest Procedure and Source. Its crop/catalog snapshots describe the earlier partial edit, not today's whole collection. The [initial review](acerola-review.md) remains historical and is not rescaled into a current pass.

## Replacement claims and task boundaries

Retired the four remaining crop claims (`identity-emarginata`, `sweet-vs-tart-clones`, `nematode-root-sensitivity`, `stinging-leaf-hairs`) and all five old establishment compound claims (`rootstock-and-cuttings`, `soil-ph-liming`, `spacing-and-bees`, `feeding-and-pruning`, `diagnostics-nematodes-flies`). Their body anchors remain reachable; original assertions remain in Git history. They are replaced by one crop identity claim, four Guide claims and eight independently scoped transplant claims. Four quantities retain height, shade-reduction lead time, hole side length and initial water per plant. Initial irrigation is not a daily rate; planting-hole size is not collar burial depth.

The crop card links maintained task owners. Nursery identity and acclimation are checked before planting; local layout, soil amendments and drainage are explicit prerequisites. Physical planting ends with initial watering and follow-up. Settling and hardened-wall checks provide observable failure paths, corrective referral and a recheck; no root symptom is used to identify a nematode species. Crop maintenance, nursery propagation, commercial rootstock resistance and compatible pollinator choices remain research work. Long-term care and all container/protected/soilless routes remain incomplete.

## Rubric

Current dimensions I/S/F/C/Q/T/D/G/O/N, ratings 0–4; weights 10/10/15/5/10/15/10/5/10/10. The four rewritten/new concepts were reviewed against all thirteen new claims, all four quantities and their body passages. Unchanged harvest concepts retain their earlier scoped assessment; no new field or food-processing verification is asserted.

| Entity / scope | I/S/F/C/Q/T/D/G/O/N | Research /40 | Usefulness /40 | OKF /20 | Total |
| --- | --- | --- | --- | --- | --- |
| Crop / identity and route navigation | 4/4/4/4/3/2/3/4/4/4 | 40 | 27.5 | 20 | 87.5 |
| Guide / identity and propagation evidence | 4/4/4/4/4/3/3/4/4/4 | 40 | 33.75 | 20 | 93.75 |
| Procedure / prepared-ground transplantation | 4/4/4/4/3/3/3/4/4/4 | 40 | 31.25 | 20 | 91.25 |
| Source / inspected identity and transplant boundaries | 4/4/4/4/4/3/3/4/4/4 | 40 | 33.75 | 20 | 93.75 |

No identified release blocker within the declared draft scopes. Full research credit concerns source-specific statements and explicit exclusions, not proof of local performance. Crop deductions concern incomplete lifecycle care: inspect cultivar-specific irrigation, nutrition, pruning and pollination evidence. Guide deductions retain supplier authentication and full propagation-method gaps: obtain actual stock documentation and a matched protocol. Procedure deductions retain site/layout/amendment inputs and persistent-failure diagnosis: require a local agronomic plan and diagnostic sampling guidance before extending its scope. Source deductions retain uninspected predecessor experiments, regional operating inputs and unresolved older material; retrieve these before comparative or resistance claims. Structural/navigation credit depends on checks below. A strong scoped task score does not establish the requested global or full-lifecycle coverage.

## Skill feedback

The existing skill already requires identity/applicability, claim-level evidence and complete task boundaries. This repair applies those rules: retain a source's botanical name instead of silently calling different species synonyms, and do not treat inclusion in a general propagation list as support for a complete species recipe. No additional rule or automatic score conversion is needed. No agent-generated field report or verification event was added.

## Validation

Registry passed: 557 targets, 545 linked profiles and 22 system queues. Index passed: 3332 concepts across seven types. Canonical and independent temporary-copy checks passed on settled files: 3333 documents, 10739 claims and 20605 local references. Both checks reran after clarifying shade-reduction lead time rather than asserting a fixed acclimation duration. All 27 route-map records passed unchanged. Focused checks confirmed thirteen new claim anchors, four quantities, retention of all old explicit anchors and unrelated metadata, unchanged harvest files and 556 non-acerola target rows, and eight review links. Source/claim, numerical-basis and card/owner comparisons completed for this declared scope. No acerola entry occurs in the citation-fidelity ledger or route-map snapshots. Diff whitespace checks passed. Full OKF/PROV conformance, botanical authentication of live plants, agronomic replication, organic certification, food-process validation and global coverage remain untested.

## Knowledge snapshots

SHA-256 of the settled reviewed concepts; historical review files retain their original snapshots.

- `crops/acerola.md`: `45ccdfd49c9d6db934b8c912b9f9a5019465695e79f27ddf9a087cf035a79a88`
- `guides/acerola-identity-and-propagation.md`: `f6e7ffc99bbc09afa894d5dfe9db5f6970fe7cdd4c96818e675d91662d5edeaa`
- `procedures/establish-acerola.md`: `47c1441fba2f22c22a15d683cc5e6150b162bc7a07098812f7d521dbf59e6376`
- `sources/acerola-research.md`: `7813e553e8e87bbb2595e4b531ed439fe9d7574fa56eeb55ccfd402280003bf9`
