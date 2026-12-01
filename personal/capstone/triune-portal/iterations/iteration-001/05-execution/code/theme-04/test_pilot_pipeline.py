"""Fictional value/manifest checks only; no participant observations."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('pipeline', Path(__file__).with_name('pilot_pipeline.py'))
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.data = p.fixture()
        self.protocol = p.read(p.PROTOCOL)

    def result(self):
        return p.analyze_dataset(self.data, self.protocol)

    def delayed(self, pid='SYN-02'):
        return next(r for r in self.data['responses'] if r['participant_id'] == pid and r['type'] == 'delayed')

    def mark_missing(self, row, status='missing'):
        row.update(status=status, missing_reason='fictional software mutation', observed_blank=False, adjudicated_scores=None, ratings={'rater-1': None, 'rater-2': None})
        if status == 'missing': row['received_at'] = None

    def invalid(self, text):
        result = p.validate_dataset(self.data, self.protocol)
        self.assertFalse(result['valid'])
        self.assertIn(text, ' '.join(result['errors']))

    def test_known_primary_and_distinct_secondary(self):
        before = copy.deepcopy(self.data)
        r = self.result()
        self.assertEqual(r['primary_observed_assigned_arm_contrast'], 3)
        self.assertEqual(r['descriptive']['delayed']['A4']['mean'], 8)
        self.assertEqual(r['descriptive']['delayed']['B3']['mean'], 5)
        self.assertEqual(r['descriptive']['paper']['B3']['n_observed_scored'], 1)
        self.assertEqual(r['descriptive']['paper']['B3']['mean'], 8)
        self.assertFalse(r['research_hypothesis_tested'])
        self.assertFalse(r['field_feasibility_assessed'])
        self.assertEqual(self.data, before)

    def test_repeat_seed_bootstrap_10000_exact_known_interval(self):
        a, b = self.result()['bootstrap'], self.result()['bootstrap']
        self.assertEqual(a, b)
        self.assertEqual((a['resamples'], a['seed'], a['interval']), (10000, 4101, [1, 5]))

    def test_missing_not_zero_and_bounds(self):
        self.mark_missing(self.delayed())
        r = self.result()
        self.assertEqual(r['descriptive']['delayed']['A4']['mean'], 9)
        self.assertEqual(r['descriptive']['delayed']['A4']['n_observed_scored'], 1)
        self.assertEqual(r['missing_outcome_bounds']['contrast_bounds'], [-.5, 5.5])
        self.assertFalse(r['bootstrap']['computed'])
        self.assertEqual(r['completion_diagnostic']['A4']['fraction'], .5)

    def test_observed_blank_zero_is_observation(self):
        row = self.delayed()
        row.update(observed_blank=True, adjudicated_scores=[0]*4, ratings={'rater-1': [0]*4, 'rater-2': [0]*4})
        r = self.result()
        self.assertEqual(r['descriptive']['delayed']['A4']['n_observed_scored'], 2)
        self.assertEqual(r['descriptive']['delayed']['A4']['mean'], 4.5)

    def test_blank_nonzero_refused(self):
        self.delayed()['observed_blank'] = True
        self.invalid('observed blank must score zero')

    def test_absent_cannot_claim_blank_or_score(self):
        row = self.delayed(); row['status'] = 'missing'; row['missing_reason'] = 'test'
        self.invalid('absent response cannot claim received time')
        row['received_at'] = None
        self.invalid('ineligible/missing response cannot retain analysis scores')

    def test_original_aggregate_without_permission_refused(self):
        self.data['randomized_aggregate_permitted'] = False
        self.invalid('without aggregate permission')

    def test_no_original_n_means_no_completion_or_bounds(self):
        self.data.pop('randomized_n')
        self.data['randomized_aggregate_permitted'] = False
        r = self.result()
        self.assertFalse(r['missing_outcome_bounds']['computed'])
        self.assertEqual(r['completion_diagnostic']['A4']['gate'], 'unassessable')
        self.assertEqual(r['primary_observed_assigned_arm_contrast'], 3)

    def test_deletion_permitted_only_no_roster20_requirement(self):
        pid = 'SYN-02'
        self.data['participants'] = [x for x in self.data['participants'] if x['participant_id'] != pid]
        self.data['responses'] = [x for x in self.data['responses'] if x['participant_id'] != pid]
        r = self.result()
        self.assertEqual(r['completion_diagnostic']['A4']['n_permitted'], 1)
        self.assertEqual(r['completion_diagnostic']['A4']['n_randomized'], 2)
        self.assertEqual(r['missing_outcome_bounds']['contrast_bounds'], [-.5, 5.5])
        self.assertNotIn(pid, json.dumps(r))

    def test_withdrawn_individual_record_refused(self):
        self.data['participants'][0]['consent_status'] = 'withdrawn_delete'
        self.invalid('permitted-only roster')

    def test_n_less_than_retained_refused(self):
        self.data['randomized_n']['A4'] = 1
        self.invalid('below permitted roster')

    def test_missing_rating_not_inflated_agreement(self):
        row = self.delayed(); row['ratings']['rater-2'] = None; row['adjudicated_scores'] = None
        r = self.result()['rating_diagnostic']['A4']['delayed']
        self.assertEqual((r['expected_dimension_pairs'], r['jointly_rated_dimension_pairs'], r['matched_dimension_pairs']), (8, 4, 4))
        self.assertEqual(r['exact_agreement_expected_denominator'], .5)
        self.assertEqual(r['gate'], 'fail')

    def test_adjudicated_does_not_erase_independent_disagreement(self):
        row = self.delayed(); row['ratings']['rater-2'] = [1, 2, 2, 1]
        self.invalid('adjudication reason required')
        row['adjudication_reason'] = 'FICTIONAL test adjudication rationale'
        r = self.result()['rating_diagnostic']['A4']['delayed']
        self.assertEqual(r['matched_dimension_pairs'], 7)
        self.assertEqual(r['score_differences'][1]['rater1_minus_rater2'], [1, 0, 0, 0])

    def test_consensus_without_original_ratings_refused(self):
        self.delayed()['ratings']['rater-2'] = None
        self.invalid('consensus requires both')

    def test_all_responses_ineligible_zero_agreement_denominator(self):
        for row in self.data['responses']:
            if row['type'] == 'delayed': self.mark_missing(row)
        r = self.result()
        self.assertIsNone(r['primary_observed_assigned_arm_contrast'])
        self.assertEqual(r['rating_diagnostic']['A4']['delayed']['gate'], 'unassessable')
        self.assertEqual(r['missing_outcome_bounds']['contrast_bounds'], [-12, 12])

    def test_window_D6_D8_boundaries_valid(self):
        row = self.delayed()
        for day in (6, 8):
            row['received_at'] = f'2026-01-{1+day:02d}T09:00:00+00:00'
            self.assertTrue(p.validate_dataset(self.data, self.protocol)['valid'])

    def test_out_of_window_excluded_not_zero(self):
        row = self.delayed(); row['received_at'] = '2026-01-10T09:00:00+00:00'
        self.invalid('D6-8 window')
        self.mark_missing(row, 'out_of_window')
        self.assertEqual(self.result()['descriptive']['delayed']['A4']['mean'], 9)

    def test_aided_delayed_ineligible_not_zero(self):
        row = self.delayed(); row['unaided'] = False
        self.invalid('must be unaided')
        self.mark_missing(row, 'aided')
        self.assertEqual(self.result()['descriptive']['delayed']['A4']['n_observed_scored'], 1)

    def test_inconsistent_timestamp_refused(self):
        self.delayed()['received_at'] = '2025-12-31T09:00:00+00:00'
        self.invalid('before baseline')

    def test_pooled_burden_missing_fails_individual(self):
        r = self.result()['burden_diagnostic']
        self.assertEqual((r['within_150'], r['n_permitted'], r['fraction'], r['gate']), (3, 4, .75, 'fail'))
        self.assertEqual(r['by_arm_diagnostic']['B3']['missing'], 1)

    def test_impossible_total_burden_refused(self):
        self.data['participants'][0]['total_burden_minutes'] = 80
        self.invalid('total burden cannot be below practice duration')

    def test_adjudication_pending_visible_even_when_two_ratings_complete(self):
        self.delayed()['adjudicated_scores'] = None
        r = self.result()
        self.assertEqual(r['rating_diagnostic']['A4']['delayed']['eligible_unscored_responses'], 1)
        self.assertTrue(r['rating_diagnostic']['A4']['delayed']['coverage_complete'])
        self.assertEqual(r['completion_diagnostic']['A4']['eligible_responses'], 2)
        self.assertEqual(r['completion_diagnostic']['A4']['n_observed_scored'], 1)
        self.assertTrue(any('adjudication pending' in w for w in r['validation']['warnings']))

    def test_delivery_missing_not_pass_and_support_difference_fails(self):
        self.data['participants'][0]['practice_duration_minutes'] = None
        self.assertEqual(self.result()['delivery_diagnostic']['gate'], 'unassessable')
        self.data['participants'][0]['practice_duration_minutes'] = 90
        self.data['participants'][0]['support_offer_id'] = 'SYN-different'
        self.assertEqual(self.result()['delivery_diagnostic']['gate'], 'fail')

    def test_score_domain_bool_nan_and_malformed_refused(self):
        row = self.delayed(); row['ratings']['rater-1'] = [True, 1, 1, 1]
        self.invalid('invalid four-dimension scores')
        row['ratings']['rater-1'] = [4, 1, 1, 1]
        self.invalid('invalid four-dimension scores')
        row['status'] = []
        self.invalid('malformed schema')

    def test_duplicate_and_unknown_records_refused(self):
        self.data['responses'].append(copy.deepcopy(self.delayed()))
        self.invalid('duplicate response_id')
        self.data['responses'][-1]['participant_id'] = 'SYN-unknown'
        self.invalid('unknown/deleted ID')

    def test_missing_manifest_row_refused(self):
        self.data['responses'].pop()
        self.invalid('three explicit response rows')

    def test_mixed_unlabelled_and_real_refused(self):
        self.data['responses'][0]['data_kind'] = 'real'
        self.invalid('mixed/unlabelled')
        self.assertFalse(p.validate_dataset(p.fixture(), self.protocol, mode='real')['valid'])
        self.data.pop('data_kind')
        self.invalid('explicitly synthetic')

    def test_empty_arm_no_estimate_or_interval(self):
        self.data['participants'] = [x for x in self.data['participants'] if x['assigned_arm'] == 'A4']
        self.data['responses'] = [x for x in self.data['responses'] if x['participant_id'] in ('SYN-01', 'SYN-02')]
        r = self.result()
        self.assertIsNone(r['primary_observed_assigned_arm_contrast'])
        self.assertFalse(r['bootstrap']['computed'])
        self.assertEqual(r['delivery_diagnostic']['gate'], 'unassessable')

    def test_cli_output_guard_real_refusal_and_input_immutable(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp); raw = base/'raw'/'fixture.json';p.write_new(raw, self.data)
            before = p.digest(raw)
            cmd = [sys.executable, p.__file__, 'analyze', '--input', str(raw)]
            for options in (['--output', str(raw.parent/'bad.json')], ['--mode', 'real', '--output', str(base/'real.json')]):
                run = subprocess.run(cmd+options, capture_output=True, text=True)
                self.assertEqual(run.returncode, 2)
            self.assertFalse((base/'real.json').exists())
            self.assertEqual(before, p.digest(raw))
            with self.assertRaises(ValueError): p.write_new(raw, self.data)


if __name__ == '__main__':
    unittest.main(verbosity=2)
