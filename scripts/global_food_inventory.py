#!/usr/bin/env python3
"""Render/check the contributor candidate inventory; never infer growing suitability."""
import csv
from collections import Counter
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
WORK = ROOT / 'docs/research/global-food'
FIELDS = ['id', 'name', 'category', 'discovery_basis', 'status', 'profile',
          'route_review', 'next_action', 'global_coverage']


def main():
    with (WORK / 'targets.csv').open() as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != FIELDS:
            raise ValueError('Unexpected inventory columns')
        rows = list(reader)
    seen = set()
    for row in rows:
        if not row['id'] or row['id'] in seen:
            raise ValueError(f'Duplicate or empty ID: {row["id"]}')
        seen.add(row['id'])
        if row['status'] not in {'queued', 'researching', 'scoped-draft', 'reviewed-route'}:
            raise ValueError(f'Unknown state: {row["id"]}')
        if row['global_coverage'] != 'unassessed':
            raise ValueError('Global closure requires a separate coverage audit; not inferred here')
        for field in ('profile', 'route_review'):
            if row[field]:
                path = (ROOT / row[field]).resolve()
                if not path.is_relative_to(ROOT) or not path.is_file():
                    raise ValueError(f'Invalid {field}: {row["id"]}')
        if row['status'] == 'reviewed-route' and not (row['profile'] and row['route_review']):
            raise ValueError(f'Reviewed route without linked evidence: {row["id"]}')
        if not row['next_action']:
            raise ValueError(f'Missing next action: {row["id"]}')
    axes = yaml.safe_load((WORK / 'coverage.yaml').read_text())
    for key in ('systems', 'climate_research_queues'):
        values = axes[key]
        if not values or len(values) != len(set(values)):
            raise ValueError(f'Empty/duplicate axis: {key}')
    profiles = {r['profile'] for r in rows if r['profile']}
    for path in (ROOT / 'skills/steelthumb-almanac/references/crops').glob('*.md'):
        if path.relative_to(ROOT).as_posix() not in profiles:
            raise ValueError(f'Crop missing from inventory: {path.name}')
    text = '# Global candidate target list\n\nGenerated from [targets.csv](targets.csv) by `scripts/global_food_inventory.py`. See [scope and evidence rules](README.md). Names are research targets, not verified distinct species or growing recommendations.\n\n'
    text += f'{len(rows)} candidate names/purposes; ' + ', '.join(f'{n} {k}' for k, n in sorted(Counter(r['status'] for r in rows).items())) + '. Global coverage remains unassessed.\n\n'
    for category in dict.fromkeys(r['category'] for r in rows):
        text += f'## {category}\n\n| Target | Status / discovery | Existing profile | Next action |\n| --- | --- | --- | --- |\n'
        for row in rows:
            if row['category'] != category:
                continue
            profile = f'[Page](../../../{row["profile"]})' if row['profile'] else '—'
            text += f'| {row["name"]} | {row["status"]}; {row["discovery_basis"]} | {profile} | {row["next_action"]} |\n'
        text += '\n'
    (WORK / 'targets.md').write_text(text)
    print(f'PASS: {len(rows)} candidate records, {len(profiles)} linked profiles, {len(axes["systems"])} system queues. Administrative integrity only.')


if __name__ == '__main__':
    main()
