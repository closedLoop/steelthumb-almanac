"""Test coverage-map boundaries that could otherwise hide stale or invented context."""
import copy
import hashlib
import tempfile
import unittest
from unittest import mock

import route_evidence_map
from pathlib import Path

import yaml

from route_evidence_map import WORK, load_map, render


class RouteMapTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        work = self.root / WORK
        work.mkdir(parents=True)
        (work / 'targets.csv').write_text('id,name\npea,Pea\ndill,Dill\n')
        (work / 'coverage.yaml').write_text(yaml.safe_dump({
            'systems': ['indoor-controlled-light', 'outdoor-ground-bed'],
            'climate_research_queues': ['controlled-indoor-environment'],
            'regional_cultural_queues': [{'id': 'nordic'}]}))
        review = 'docs/research/global-food/pea-review.md'
        concept = 'skills/steelthumb-almanac/references/procedures/pea.md'
        for path in (review, concept):
            p = self.root / path
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text('Scoped draft\n')
        def shot(path):
            return {'path': path, 'sha256': hashlib.sha256((self.root / path).read_bytes()).hexdigest()}
        self.record = {
            'id': 'pea-light', 'target_ids': ['pea'], 'systems': ['indoor-controlled-light'],
            'climates': ['controlled-indoor-environment'], 'regions': [],
            'scope': 'Light only | not a complete route', 'limits': 'Nutrition unresolved',
            'mapped_on': '2027-01-01', 'review': shot(review), 'concepts': [shot(concept)]}
        self.doc = {'version': 1, 'records': [self.record]}

    def save(self):
        (self.root / WORK / 'route-evidence.yaml').write_text(yaml.safe_dump(self.doc))

    def load(self):
        self.save()
        return load_map(self.root)

    def test_partial_scope_and_unmapped_targets_remain_visible(self):
        targets, axes, records = self.load()
        text = render(targets, axes, records)
        self.assertIn('1 have no map record yet', text)
        self.assertIn('not a suitability matrix', text)
        self.assertIn('regions: not assigned', text)
        self.assertIn('| outdoor-ground-bed | 0 |', text)
        self.assertIn('Light only &#124; not a complete route', text)
        self.assertEqual(records[0]['regions'], [])

    def test_changed_concept_or_review_requires_reinspection(self):
        for key in ('review', 'concept'):
            with self.subTest(key=key):
                item = self.record['review'] if key == 'review' else self.record['concepts'][0]
                p = self.root / item['path']
                original = p.read_text()
                p.write_text(original + 'Changed meaning\n')
                with self.assertRaisesRegex(ValueError, 'Stale snapshot'):
                    self.load()
                p.write_text(original)

    def test_unknown_target_and_context_are_rejected(self):
        for key, value in [('target_ids', 'unknown'), ('systems', 'inferred-system'),
                           ('climates', 'guessed-climate'), ('regions', 'guessed-region')]:
            with self.subTest(key=key):
                old = self.record[key]
                self.record[key] = [value]
                with self.assertRaisesRegex(ValueError, 'Unknown'):
                    self.load()
                self.record[key] = old

    def test_duplicate_record_is_rejected(self):
        self.doc['records'].append(copy.deepcopy(self.record))
        with self.assertRaisesRegex(ValueError, 'Duplicate record ID'):
            self.load()

    def test_duplicate_concept_is_rejected(self):
        self.record['concepts'] *= 2
        with self.assertRaisesRegex(ValueError, 'Duplicate concept'):
            self.load()

    def test_empty_targets_or_concepts_are_rejected(self):
        for key in ('target_ids', 'concepts'):
            with self.subTest(key=key):
                old = self.record[key]
                self.record[key] = []
                with self.assertRaises(ValueError):
                    self.load()
                self.record[key] = old

    def test_traversal_and_wrong_repository_area_are_rejected(self):
        for name in ('/tmp/outside.md', '../outside.md', 'README.md'):
            with self.subTest(name=name):
                self.record['review']['path'] = name
                with self.assertRaises(ValueError):
                    self.load()

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as outside:
            external = Path(outside) / 'external.md'
            external.write_text('Scoped draft\n')
            local = self.root / self.record['review']['path']
            local.unlink()
            local.symlink_to(external)
            with self.assertRaisesRegex(ValueError, 'escaped snapshot'):
                self.load()

    def test_cannot_add_completion_status_to_map(self):
        self.record['status'] = 'complete'
        with self.assertRaisesRegex(ValueError, 'Unexpected route-map fields'):
            self.load()

    def test_invalid_date_and_digest_are_rejected(self):
        self.record['mapped_on'] = '2027-02-30'
        with self.assertRaises(ValueError):
            self.load()
        self.record['mapped_on'] = '2027-01-01'
        self.record['review']['sha256'] = 'not-a-digest'
        with self.assertRaisesRegex(ValueError, 'Invalid SHA-256'):
            self.load()

    def test_cli_detects_stale_generated_report(self):
        self.save()
        output = self.root / WORK / 'route-evidence-map.md'
        output.write_text('Outdated report')
        with mock.patch.object(route_evidence_map, 'ROOT', self.root), \
                mock.patch('sys.argv', ['route_evidence_map.py']), \
                mock.patch('sys.stderr'):
            with self.assertRaises(SystemExit) as error:
                route_evidence_map.main()
            self.assertEqual(error.exception.code, 1)
        with mock.patch.object(route_evidence_map, 'ROOT', self.root), \
                mock.patch('sys.argv', ['route_evidence_map.py', '--write']), \
                mock.patch('sys.stdout'):
            route_evidence_map.main()
        self.assertEqual(output.read_text(), render(*load_map(self.root)))

    def test_empty_map_does_not_claim_absence_of_evidence(self):
        self.doc['records'] = []
        text = render(*self.load())
        self.assertIn('2 have no map record yet', text)
        self.assertIn('not no evidence', text)


if __name__ == '__main__':
    unittest.main()
