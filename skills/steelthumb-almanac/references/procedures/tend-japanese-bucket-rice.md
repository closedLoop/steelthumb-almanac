---
type: Procedure
title: Tend Japanese bucket rice through heading
description: Stage-specific water management and kit-feeding limits in JA’s soil-container route.
status: draft
sources:
- id: ja-bucket-tillering
  title: JA Group — 植え替え～植え替え後の成長（分げつ）の変化、中干しの仕方と注意点
  resource: https://life.ja-group.jp/education/bucket/column/advice03
- id: ja-bucket-water
  title: JA Group — 水管理のポイント
  resource: https://life.ja-group.jp/education/bucket/column/advice12
- id: ja-bucket-heading
  title: JA Group — 幼穂から穂になる過程の見分け方、夏休みの水管理などの注意点
  resource: https://life.ja-group.jp/education/bucket/column/advice04
- id: ja-bucket-fill
  title: JA Group — 穂が出てからお米になるまで
  resource: https://life.ja-group.jp/education/bucket/column/advice06
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: rooting
    kind: recommendation
    statement: After regrouping seedlings, keep only small puddles in the mud’s hollows until the plants
      root.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-tillering
      relation: supports
      locator: 植え替えの手順
  - id: rooted-water
    kind: recommendation
    statement: Once rooted, water may reach about one-third of seedling height.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-tillering
      relation: supports
      locator: 植え替えの手順, final paragraph
    quantity:
      property: water_to_seedling_height_fraction
      unit: fraction
      value: 0.3333333333333333
      basis: Approximate relative water height after rooting; not a fixed depth.
  - id: drain-stage
    kind: recommendation
    statement: JA places midseason drainage before young panicles form, around 50–60 cm plant height and
      about 20 stems.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-tillering
      relation: supports
      locator: 中干しの注意点
    quantity:
      property: plant_height_at_drainage_check
      unit: cm
      min: 50
      max: 60
      basis: Approximate stage cue together with about 20 stems, before young panicle formation.
  - id: skip
    kind: recommendation
    statement: Skip midseason drainage if young panicles have already formed.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-tillering
      relation: supports
      locator: 中干しの注意点
  - id: end-drain
    kind: recommendation
    statement: Empty the bucket for midseason drainage and end the drying when surface cracks or a gap
      between soil and bucket appears.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-water
      relation: supports
      locator: 中干しとその直後
  - id: refill
    kind: recommendation
    statement: After midseason drainage, JA’s growth-stage article refills to 2 cm when water disappears,
      repeating four or five times.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-heading
      relation: supports
      locator: 中干し直後から出穂まで
    quantity:
      property: postdrain_refill_depth
      unit: cm
      value: 2
      basis: 'Growth-stage article: four or five refill cycles before the heading-stage water level.'
  - id: heading-water
    kind: recommendation
    statement: Then maintain 5 cm of water until panicles emerge.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-heading
      relation: supports
      locator: 中干し直後から出穂まで
    quantity:
      property: preheading_water_depth
      unit: cm
      value: 5
      basis: After the postdrain refill cycles, through panicle emergence.
  - id: heading-first
    kind: recommendation
    statement: Keep standing water continuously for about ten days after panicle emergence.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-fill
      relation: supports
      locator: 穂が出た後の水管理
    quantity:
      property: continuous_water_after_heading
      unit: day
      value: 10
      basis: Approximate interval from panicle emergence; not a drying interval.
  - id: grain-fill
    kind: recommendation
    statement: After that interval, refill to 2–3 cm before the water has completely evaporated.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-fill
      relation: supports
      locator: 穂が出た後の水管理, final paragraph
    quantity:
      property: grain_fill_refill_depth
      unit: cm
      min: 2
      max: 3
      basis: After the first approximately ten days following panicle emergence.
  - id: kit-feed
    kind: descriptive
    statement: JA describes its bucket-kit fertilizer as designed to avoid additional feeding in the standard
      setup.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-heading
      relation: supports
      locator: 幼穂ができる時期の追肥
  - id: alternative-refill
    kind: descriptive
    statement: JA’s water-summary page instead uses about 3 cm for roughly five postdrain refill cycles.
    applicability:
      conditions: JA Japanese educational bucket-rice method, original Japanese HTML inspected 2026-09-28.
        Soil container and matched seed/fertilizer instructions; stage cues approximate, not universal
        rice physiology or commercial paddy settings.
    evidence:
    - source_id: ja-bucket-water
      relation: supports
      locator: 中干しとその直後
    quantity:
      property: postdrain_refill_depth
      unit: cm
      value: 3
      basis: Alternative summary-page depth, not averaged with the 2 cm detailed article.
  relations:
  - predicate: applies_to
    target: /systems/japanese-bucket-rice.md
---

# Tend Japanese bucket rice through heading

## Purpose and prerequisites

Continue from [established bucket seedlings](establish-japanese-bucket-rice.md). Retain the actual kit, cultivar and sowing/transplant dates. Observe rooting, plant height, stem number and panicle development; a calendar alone is insufficient. Resolve uncertain growth-stage identification before attempting drainage.

## Transplant recovery

<a id="rooting"></a>
After regrouping seedlings, keep only small puddles in the mud’s hollows until the plants root.[^ja-bucket-tillering]

<a id="rooted-water"></a>
Once rooted, water may reach about one-third of seedling height.[^ja-bucket-tillering]

## Midseason drainage decision

<a id="drain-stage"></a>
JA places midseason drainage before young panicles form, around 50–60 cm plant height and about 20 stems.[^ja-bucket-tillering]

<a id="skip"></a>
Skip midseason drainage if young panicles have already formed.[^ja-bucket-tillering]

<a id="end-drain"></a>
Empty the bucket for midseason drainage and end the drying when surface cracks or a gap between soil and bucket appears.[^ja-bucket-water]

JA’s cues for an already developing panicle include thickening/firmness low on the stem and leaves that become more upright. Treat these as prompts to inspect stage, not a universal diagnostic test. Drainage completion depends on observed soil change: a fixed multi-day wait is not prescribed here. Avoid continuing after the stated endpoint.

## Refill and support heading

<a id="refill"></a>
After midseason drainage, JA’s growth-stage article refills to 2 cm when water disappears, repeating four or five times.[^ja-bucket-heading]

<a id="heading-water"></a>
Then maintain 5 cm of water until panicles emerge.[^ja-bucket-heading]

<a id="heading-first"></a>
Keep standing water continuously for about ten days after panicle emergence.[^ja-bucket-fill]

<a id="grain-fill"></a>
After that interval, refill to 2–3 cm before the water has completely evaporated.[^ja-bucket-fill]

<a id="kit-feed"></a>
JA describes its bucket-kit fertilizer as designed to avoid additional feeding in the standard setup.[^ja-bucket-heading]

This fertilizer statement applies to the matched kit and standard bucket planting. Extra soil or multiple groups change the source’s assumptions. It does not authorize omitting feeding for an arbitrary medium or fertilizer; obtain the relevant product dose and local advice. No replacement fertilizer recipe is introduced here.

## Difference between JA pages

<a id="alternative-refill"></a>
JA’s water-summary page instead uses about 3 cm for roughly five postdrain refill cycles.[^ja-bucket-water]

The working sequence above follows the detailed growth-stage article, then the dedicated grain-filling article. Keep the summary alternative visible and record which route is attempted. These pages are one program’s guidance, not independent experiments proving one depth superior.

## Observe and follow up

Record water level, rooting, stage, dry-down endpoint, refill events, weather and any wilting. Distinguish floating/unrooted seedlings from an established plant running short of water. For unexplained decline, inspect the water history and plant signs rather than assuming every symptom has one cause. Pest/disease treatment remains unestablished in this task.

When harvest cues develop, use the separate [drain-and-cut procedure](harvest-japanese-bucket-rice.md). Midseason drainage, grain-fill irrigation and preharvest drainage are different stages. [System](../systems/japanese-bucket-rice.md) · [Source limitations](../sources/japanese-bucket-rice-research.md).


[^ja-bucket-tillering]: [JA Group — 植え替え～植え替え後の成長（分げつ）の変化、中干しの仕方と注意点](https://life.ja-group.jp/education/bucket/column/advice03).
[^ja-bucket-water]: [JA Group — 水管理のポイント](https://life.ja-group.jp/education/bucket/column/advice12).
[^ja-bucket-heading]: [JA Group — 幼穂から穂になる過程の見分け方、夏休みの水管理などの注意点](https://life.ja-group.jp/education/bucket/column/advice04).
[^ja-bucket-fill]: [JA Group — 穂が出てからお米になるまで](https://life.ja-group.jp/education/bucket/column/advice06).
