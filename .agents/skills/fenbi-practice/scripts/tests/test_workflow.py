"""用合成试卷检查答题计划、分批填写和独立回读核对。"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from audit_clicks import audit
from build_fill_chunks import batches
from plans import build_plan, read_json, validate_plan


def paper(name='new', count=3):
    return {'id': name, 'questions': [
        dict(number=n, stem=f'选择第 {n} 项', material='共同条件', options=dict(zip('ABCD', '甲乙丙丁')))
        for n in range(1, count + 1)
    ]}


class PlanTests(unittest.TestCase):
    def test_answers_and_partial_plan(self):
        current = paper()
        plan = build_plan(current, ' a B\nc ')
        self.assertEqual(validate_plan(current, plan), {1: 'A', 2: 'B', 3: 'C'})
        partial = build_plan(current, {'2': ' d '})
        self.assertEqual(partial['missing'], [1, 3])
        self.assertEqual(validate_plan(current, partial, partial=True), {2: 'D'})
        partial['missing'] = []  # 统计字段可能过期，仍须检查实际答案。
        with self.assertRaises(ValueError):
            validate_plan(current, partial)

    def test_reject_invalid_paper(self):
        for name in (None, '', '   ', 1):
            with self.subTest(name=name), self.assertRaises(ValueError):
                build_plan(paper(name), None)
        for update in ({'number': 0}, {'number': '2'}, {'number': 1}, {'number': 4},
                       {'options': {'A': '甲', 'B': '乙', 'C': '丙'}}):
            current = paper()
            current['questions'][1].update(update)
            with self.subTest(update=update), self.assertRaises(ValueError):
                build_plan(current, None)

    def test_reject_invalid_answer_numbers_letters_and_lengths(self):
        for spec in ('AB', 'ABCD', 'ABE', {0: 'A'}, {4: 'A'}, {'01': 'A'}, {True: 'A'},
                     {1: 'A', '1': 'B'}, {'1': 'AB'}, {'1': ''}, {'1': None}, [1, 2, 3]):
            with self.subTest(spec=spec), self.assertRaises(ValueError):
                build_plan(paper(), spec)

    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'plan.json'
            for text in ('{"paper_id":"new","paper_id":"old"}', '{"answers":{"1":"A","1":"D"}}'):
                path.write_text(text, encoding='utf-8-sig')
                with self.subTest(text=text), self.assertRaisesRegex(ValueError, '重复'):
                    read_json(path)

    def test_reuse_matches_content_after_question_and_option_reordering(self):
        old, new = paper('old'), paper()
        previous = build_plan(old, {1: 'B'})
        new['questions'][0]['stem'] = '新增题'
        new['questions'][2].update(stem='选择第\n 1  项', options=dict(zip('ABCD', '丁甲丙乙')))
        plan = build_plan(new, None, [(old, previous)])
        self.assertEqual(plan['answers'], {'3': 'D'})
        self.assertEqual(plan['reused'], [3])
        self.assertEqual(plan['missing'], [1, 2])
        with self.assertRaises(ValueError):
            build_plan(new, None, [(old, dict(previous, paper_id='new'))])

    def test_changed_text_ambiguous_choices_and_visuals_excluded_on_either_side(self):
        for change in ({'material': '另一条件'}, {'stem': '选择第 -1 项'}, {'stem': ''},
                       {'stem': '选择\n第 1 项'},
                       {'images': ['a.png']}, {'has_images': True}, {'tables': [['数值', 3]]},
                       {'skip_reuse': True}, {'options': dict(zip('ABCD', '甲乙丙戊'))},
                       {'options': dict(zip('ABCD', '甲乙甲丁'))},
                       {'options': dict(zip('ABCD', '甲乙丙 '))}):
            for side in ('old', 'new'):
                old, new = paper('old', 1), paper('new', 1)
                target = old if side == 'old' else new
                target['questions'][0].update(change)
                with self.subTest(side=side, change=change):
                    plan = build_plan(new, None, [(old, build_plan(old, 'A'))])
                    self.assertEqual(plan['answers'], {})
                    self.assertEqual(plan['missing'], [1])

    def test_conflict_and_explicit_override(self):
        first, second = paper('first'), paper('second')
        sources = [(first, build_plan(first, 'ABC')), (second, build_plan(second, 'ADC'))]
        plan = build_plan(paper(), None, sources)
        self.assertEqual(plan['answers'], {'1': 'A', '3': 'C'})
        self.assertEqual(plan['conflicts'], [2])
        self.assertEqual(plan['missing'], [2])
        explicit = build_plan(paper(), {1: 'D', 2: 'C'}, sources)
        self.assertEqual(explicit['answers'], {'1': 'D', '2': 'C', '3': 'C'})
        self.assertEqual(explicit['reused'], [3])
        self.assertFalse(explicit['conflicts'])


class FillAndAuditTests(unittest.TestCase):
    def setUp(self):
        self.paper = paper()
        self.plan = build_plan(self.paper, 'ABC')
        self.sheet = dict(paper_id='new', answers={'1': 'A', '2': 'B', '3': 'C'}, answered_count=3)

    def test_batches_in_numeric_order_and_short_tail(self):
        current = paper(count=11)
        plan = build_plan(current, {str(n): 'A' for n in range(11, 0, -1)})
        self.assertEqual([list(chunk) for chunk in batches(current, plan)],
                         [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10], [11]])
        self.assertEqual(batches(self.paper, self.plan, 2), [{1: 'A', 2: 'B'}, {3: 'C'}])
        for size in (0, -1, True, 2.5):
            with self.subTest(size=size), self.assertRaises(ValueError):
                batches(self.paper, self.plan, size)

    def test_incomplete_or_unrelated_plan_blocked_before_fill_and_audit(self):
        for plan in (build_plan(self.paper, {1: 'A'}), dict(self.plan, paper_id='other')):
            with self.assertRaises(ValueError):
                batches(self.paper, plan)
            with self.assertRaises(ValueError):
                audit(self.paper, plan, self.sheet)

    def test_page_missing_and_count_disagreement(self):
        self.assertTrue(audit(self.paper, self.plan, self.sheet)['ok'])
        missing = dict(self.sheet, answers={'1': 'A', '3': 'C'}, answered_count=2)
        report = audit(self.paper, self.plan, missing)
        self.assertFalse(report['ok'])
        self.assertEqual(report['missing'], [2])
        self.assertEqual(report['observed'], 2)
        self.assertFalse(audit(self.paper, self.plan, dict(self.sheet, answered_count=2))['ok'])

    def test_two_swapped_answers_with_correct_count(self):
        self.sheet['answers'] = {'1': 'B', '2': 'A', '3': 'C'}
        report = audit(self.paper, self.plan, self.sheet)
        self.assertFalse(report['ok'])
        self.assertEqual(report['answered_count'], report['total'])
        self.assertEqual(report['missing'], [])
        self.assertEqual(report['mismatches'], [
            {'number': 1, 'expected': 'A', 'observed': 'B'},
            {'number': 2, 'expected': 'B', 'observed': 'A'},
        ])

    def test_invalid_page(self):
        for change in ({'paper_id': 'other'}, {'answers': {'4': 'A'}}, {'answers': {'1': 'E'}},
                       {'answered_count': 4}, {'answered_count': -1}, {'answered_count': True}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                audit(self.paper, self.plan, dict(self.sheet, **change))

    def test_cli_workflow_and_exit_codes(self):
        def run(script, *args, expected=0):
            result = subprocess.run([sys.executable, '-B', '-X', 'utf8', SCRIPTS / script, *args],
                                    capture_output=True, encoding='utf-8', timeout=15)
            self.assertEqual(result.returncode, expected, result.stderr)
            return result.stdout

        with tempfile.TemporaryDirectory() as folder:
            exam, plan, sheet = [Path(folder) / name for name in ('paper.json', 'plan.json', 'sheet.json')]
            exam.write_text(json.dumps(self.paper), encoding='utf-8')
            run('plans.py', exam, '--answers', 'ABC', '--out', plan)
            run('plans.py', exam, '--answers', 'DDD', '--out', plan, expected=2)
            chunks = json.loads(run('build_fill_chunks.py', exam, plan, '--batch-size', '2'))
            self.assertEqual(chunks['batches'], [{'1': 'A', '2': 'B'}, {'3': 'C'}])
            sheet.write_text(json.dumps(self.sheet), encoding='utf-8')
            self.assertTrue(json.loads(run('audit_clicks.py', exam, plan, sheet))['ok'])
            self.sheet['answers'].pop('2')
            sheet.write_text(json.dumps(self.sheet), encoding='utf-8')
            report = json.loads(run('audit_clicks.py', exam, plan, sheet, expected=1))
            self.assertEqual(report['missing'], [2])


class UnifiedAdapterCliTests(unittest.TestCase):
    def test_build_fill_chunks_answers_json_and_text_modes(self):
        with tempfile.TemporaryDirectory() as folder:
            ans_json = Path(folder) / 'ans.json'
            ans_json.write_text(json.dumps({str(i): 'ABCD'[(i - 1) % 4] for i in range(1, 13)}), encoding='utf-8')
            res = subprocess.run(
                [sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'build_fill_chunks.py',
                 '--answers', str(ans_json), '--batch-size', '5', '--chunk-size', '10',
                 '--expected', '12', '--json'],
                capture_output=True, encoding='utf-8', timeout=15,
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            payload = json.loads(res.stdout)
            self.assertEqual(payload['total'], 12)
            self.assertEqual(len(payload['chunks']), 2)
            self.assertEqual(payload['chunks'][0]['target_checked_count'], 10)
            self.assertEqual(payload['chunks'][1]['batches'][0]['pairs'], [[11, 'C'], [12, 'D']])

            res_txt = subprocess.run(
                [sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'build_fill_chunks.py',
                 '--answers', '1A 2B 3C', '--expected', '3'],
                capture_output=True, encoding='utf-8', timeout=15,
            )
            self.assertEqual(res_txt.returncode, 0, res_txt.stderr)
            self.assertIn('[[1, "A"], [2, "B"], [3, "C"]]', res_txt.stdout)

    def test_audit_clicks_transcript_pass_and_fail(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            ans = root / 'ans.json'
            ans.write_text(json.dumps({'1': 'A', '2': 'B', '3': 'C'}), encoding='utf-8')
            last_step = root / 'step_last.json'
            last_step.write_text(json.dumps({'value': {'checkedCount': 3}}), encoding='utf-8')

            transcript = root / 'transcript.jsonl'
            rows = [
                {'tool_calls': [{'name': 'webview_browser', 'args': {
                    'intention': 'batch 1',
                    'script': 'const batch = [[1,"A"],[2,"B"],[3,"C"]];',
                }}]},
                {'content': '{"ok": true, "checkedCount": 3}'},
            ]
            transcript.write_text('\n'.join(json.dumps(r) for r in rows), encoding='utf-8')
            ok_run = subprocess.run(
                [sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'audit_clicks.py',
                 '--transcript', str(transcript), '--answers', str(ans),
                 '--expected-count', '3', '--last-step-json', str(last_step)],
                capture_output=True, encoding='utf-8', timeout=15,
            )
            self.assertEqual(ok_run.returncode, 0, ok_run.stderr)
            self.assertIn('PASS:', ok_run.stdout)

            # Corrupt live checkedCount -> must fail
            last_step.write_text(json.dumps({'value': {'checkedCount': 2}}), encoding='utf-8')
            fail_run = subprocess.run(
                [sys.executable, '-B', '-X', 'utf8', SCRIPTS / 'audit_clicks.py',
                 '--transcript', str(transcript), '--answers', str(ans),
                 '--expected-count', '3', '--last-step-json', str(last_step)],
                capture_output=True, encoding='utf-8', timeout=15,
            )
            self.assertEqual(fail_run.returncode, 1)
            self.assertIn('FAIL:', fail_run.stderr)


if __name__ == '__main__':
    unittest.main()
