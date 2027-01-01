#!/usr/bin/env python3
"""Validate/render review-backed navigation; never infer crop suitability or completion."""
import argparse
import csv
import hashlib
import re
from collections import Counter
from datetime import date
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
WORK = Path('docs/research/global-food')
FIELDS = {'id', 'target_ids', 'systems', 'climates', 'regions', 'scope', 'limits',
          'mapped_on', 'review', 'concepts'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def snapshot(root, item, prefix):
    require(isinstance(item, dict) and set(item) == {'path', 'sha256'},
            'Snapshot needs exactly path and sha256')
    name = item['path']
    require(isinstance(name, str), 'Snapshot path must be a string')
    relative = Path(name)
    require(not relative.is_absolute() and '..' not in relative.parts,
            f'Unsafe snapshot path: {name}')
    require(name.startswith(prefix) and relative.suffix == '.md',
            f'Wrong snapshot location: {name}')
    path = (root / relative).resolve()
    require(path.is_relative_to(root.resolve()) and path.is_file(),
            f'Missing or escaped snapshot: {name}')
    digest = item['sha256']
    require(isinstance(digest, str) and re.fullmatch(r'[0-9a-f]{64}', digest),
            f'Invalid SHA-256: {name}')
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    require(actual == digest, f'Stale snapshot: {name}; inspect the changed scope before updating the map')


def string_list(value, label, allowed=None, nonempty=False):
    require(isinstance(value, list), f'{label} must be a list')
    require(all(isinstance(x, str) and x for x in value), f'Invalid {label} value')
    require(len(value) == len(set(value)), f'Duplicate {label}')
    require(not nonempty or value, f'Empty {label}')
    if allowed is not None:
        require(set(value) <= set(allowed), f'Unknown {label}: {set(value) - set(allowed)}')


def load_map(root=ROOT):
    with (root / WORK / 'targets.csv').open(newline='') as file:
        targets = {r['id']: r for r in csv.DictReader(file)}
    axes = yaml.safe_load((root / WORK / 'coverage.yaml').read_text())
    allowed = {'systems': axes['systems'], 'climates': axes['climate_research_queues'],
               'regions': [r['id'] for r in axes['regional_cultural_queues']]}
    for key, values in allowed.items():
        string_list(values, key, nonempty=True)
    doc = yaml.safe_load((root / WORK / 'route-evidence.yaml').read_text())
    require(isinstance(doc, dict) and set(doc) == {'version', 'records'} and
            type(doc['version']) is int and doc['version'] == 1, 'Expected route-map version 1')
    records = doc['records']
    require(isinstance(records, list), 'Records must be a list')
    seen = set()
    for record in records:
        require(isinstance(record, dict) and set(record) == FIELDS, 'Unexpected route-map fields')
        rid = record['id']
        require(isinstance(rid, str) and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', rid),
                'Invalid record ID')
        require(rid not in seen, f'Duplicate record ID: {rid}')
        seen.add(rid)
        string_list(record['target_ids'], 'target_ids', targets, nonempty=True)
        for key in allowed:
            string_list(record[key], key, allowed[key])
        for key in ('scope', 'limits'):
            require(isinstance(record[key], str) and record[key].strip(), f'Missing {key}: {rid}')
        require(isinstance(record['mapped_on'], str), f'Date must be an ISO string: {rid}')
        date.fromisoformat(record['mapped_on'])
        snapshot(root, record['review'], 'docs/research/global-food/')
        require(isinstance(record['concepts'], list) and record['concepts'], f'No concepts: {rid}')
        paths = set()
        for concept in record['concepts']:
            snapshot(root, concept, 'skills/steelthumb-almanac/references/')
            require(concept['path'] not in paths, f'Duplicate concept: {rid}')
            paths.add(concept['path'])
    return targets, allowed, records


def cell(value):
    return str(value).replace('|', '&#124;').replace('\n', ' ')


def link(item, label):
    return f'[{cell(label)}](../../../{item["path"]})'


def render(targets, axes, records):
    represented = {tid for r in records for tid in r['target_ids']}
    lines = ['# Review-backed route navigation', '',
             'Generated from [route-evidence.yaml](route-evidence.yaml) by '
             '`scripts/route_evidence_map.py --write`. See [the mapping contract](route-evidence.md).', '',
             '**This is a partial navigation map, not a suitability matrix or completion audit.** '
             'A mapped context may contain only one partial task. Unmapped targets may already have extensive knowledge. '
             'No regional, climatic, system or cultural scope is inherited from a crop name or an institution’s address.', '',
             f'{len(records)} map records refer to {len(represented)} of {len(targets)} candidate names/purposes; '
             f'{len(targets) - len(represented)} have no map record yet. These are mapping counts, not research-quality counts.', '',
             '## Mapped scopes', '']
    for r in sorted(records, key=lambda x: x['id']):
        lines += [f'### {r["id"]}', '', f'Targets: {", ".join(r["target_ids"])}. '
                  f'Mapped: {r["mapped_on"]}.', '', cell(r['scope']), '',
                  '**Not established:** ' + cell(r['limits']), '',
                  'Contexts: ' + '; '.join(f'{key}: {", ".join(r[key]) or "not assigned"}'
                                          for key in axes) + '.', '',
                  link(r['review'], 'Scoped review') + '. Snapshotted concept files:', '']
        lines += ['- ' + link(c, Path(c['path']).stem) for c in r['concepts']]
        lines += ['']
    lines += ['## Mapping gaps by axis', '',
              'Counts show records tagged with each context. Zero means no map record, not no evidence '
              'or unsuitable cultivation. Multiple tags do not prove every combination.', '']
    for key, values in axes.items():
        counts = Counter(v for r in records for v in r[key])
        lines += [f'### {key.capitalize()}', '', '| Context | Map records |', '| --- | ---: |']
        lines += [f'| {v} | {counts[v]} |' for v in values]
        lines += ['']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate route-evidence-map.md after validation')
    parser.add_argument('--target', help='List map records for one candidate ID')
    args = parser.parse_args()
    try:
        targets, axes, records = load_map(ROOT)
        if args.target:
            require(args.target in targets, f'Unknown target: {args.target}')
            matches = [r['id'] for r in records if args.target in r['target_ids']]
            print(f'{args.target}: ' + (', '.join(matches) or 'no map record; evidence coverage unknown'))
        output = ROOT / WORK / 'route-evidence-map.md'
        expected = render(targets, axes, records)
        if args.write:
            output.write_text(expected)
        else:
            require(output.is_file() and output.read_text() == expected,
                    'Generated map is missing/stale; run with --write after reviewing the inputs')
        print(f'PASS: {len(records)} navigation records and their snapshots. No suitability or completion inference.')
    except (ValueError, KeyError, TypeError, OSError, yaml.YAMLError) as error:
        parser.exit(1, f'ERROR: {error}\n')


if __name__ == '__main__':
    main()
