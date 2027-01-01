# Review-backed route navigation contract

The [map](route-evidence-map.md) locates scoped reviews by candidate and by the existing [coverage queues](coverage.yaml). Its editable input is [route-evidence.yaml](route-evidence.yaml). This is a contributor convention outside the OKF bundle. It introduces no crop fields, suitability assertions, new axes or duplicate crop-status inventory. The target registry still owns crop next actions; the linked review owns its assessment and deductions.

The initial two mappings are a pilot, not a census of the thousands of existing concepts. Both were checked against current reviews and selected knowledge files on 2027-01-01. They deliberately exercise a controlled indoor context and a regional outdoor context without inferring an outdoor climate from a country. Backfilling the remaining reviewed work requires inspecting each review and its actual task scope. No entry is generated from keyword matching, an institution's address, a rubric total or a filename alone.

## Record fields

| Field | Meaning |
| --- | --- |
| `id` | Unique lowercase hyphenated navigation record ID |
| `target_ids` | One or more existing candidate IDs; synonyms/purposes retain registry identity |
| `systems`, `climates`, `regions` | Context IDs already in coverage.yaml; empty lists are explicit non-assignment |
| `scope` | What the linked review actually inspected, including partial-task boundaries |
| `limits` | What this mapping does not establish; the review remains the detailed owner |
| `mapped_on` | ISO date string for manual mapping, not a horticultural verification date |
| `review` | Existing contributor review path and SHA-256 snapshot |
| `concepts` | Nonempty list of selected knowledge-file paths and SHA-256 snapshots |

Snapshots detect file changes, not source truth. They are byte hashes, so even formatting changes request inspection. They do not watch remote sources or prove every transitive dependency was reviewed. List all files material to the mapped scope and its reader decisions; distinguish dependencies from claims actually inspected. A mapped file is not automatically re-certified by the linked review. Supplement the file list when newly relevant dependencies are discovered.

The script validates field names, IDs, axis joins, dates, local path boundaries, duplicate IDs/paths and snapshots. It compares the generated report with current inputs by default. It never rewrites hashes automatically. On a stale snapshot, read the changes and decide whether the existing scope still holds, needs a new review, or should be removed from the map. Update hashes only after that decision, preserving its record in the contributor review or commit. Do not refresh hashes merely to silence a failure.

## Commands

```sh
python scripts/global_food_inventory.py
python scripts/route_evidence_map.py --write
python scripts/route_evidence_map.py
python scripts/route_evidence_map.py --target pea-shoots
python -m unittest discover -s scripts -p 'test_route_evidence_map.py'
```

`--write` regenerates navigation only after validation. Default mode detects stale output. The target query reports matching record IDs, not a growing recommendation. An unmapped target may already have substantial research; its mapping status is not its evidence status.

## Coverage interpretation and next work

The report counts records associated with individual axes. Multiple tags do not imply support for every Cartesian combination. A Swedish calendar cannot establish a whole Nordic cultural or climate range; controlled lighting does not inherit outdoor conditions. The map includes no completeness percentage or suitability label. Completing all map rows would still not complete the global almanac.

Next backfill one reviewed route at a time, preserving named material, season/system, task boundary, inspected evidence and unresolved decisions. Use missing mappings to locate reviews, then use the reviews to choose research gaps. Continue regional discovery beyond the current candidates and keep partial, conflicting, unsuitable and unassessed findings explicit in their substantive reviews. Only a separate requirement-by-requirement global audit could establish the requested comprehensive coverage.

## Recorded backfill reviews

- [Staples, Japanese goumi and watercress](route-backfill-staples-goumi-watercress.md): five manually scoped additions, including a postharvest task with unassigned cultivation axes.

- [Regional anise and mushrooms](route-backfill-anise-mushrooms.md): six manually scoped additions, preserving partial tasks and mixed-system limitations.

- [Couve, pigeon pea, mejiso, cress and tarragon](route-backfill-couve-mejiso-tarragon.md): eight scoped additions, including unassigned nursery configurations and distinct regional seed/harvest purposes.

- [Acerola](route-backfill-acerola.md): four distinct nursery, prepared-ground, framework-training and field-packing records, retaining incomplete continuation stages.
