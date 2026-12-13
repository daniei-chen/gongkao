"""以脱敏的合成页面检查练习历史筛选和成绩核对。"""

import json
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
from read_report import history, report


TITLE = '行测样卷（甲）'
DAY = '2026-12-13'
ROW = f'{TITLE}\n难度4.3\n2026.12.13\n99.2/100 \n分'
HEADER = f'''{TITLE}
设置 下载 得分数据 难度4.3
99.2 /100 我的得分 33 分 21 秒 总用时
100 最高分 56.2 平均分 99.9% 已击败考生 得分分布图 99.2分
考试情况 行测 共计 130题 答对 129题 答错 1题 未答 0题 用时 33分 21秒'''
MODULES = '''政治理论 总题数 20 题 答对 20 道 正确率 100% 用时 15 分 3 秒
新思想 总题数 16 题 答对 16 道 正确率 100% 用时 15 分 1 秒
常识判断 总题数 15 题 答对 15 道 正确率 100% 用时 8 秒
数量关系 总题数 10 题 答对 10 道 正确率 100% 用时 6 分 20 秒
言语理解与表达 总题数 30 题 答对 29 道 正确率 97% 用时 22 秒
判断推理 总题数 35 题 答对 35 道 正确率 100% 用时 11 分 7 秒
资料分析 总题数 20 题 答对 20 道 正确率 100% 用时 21 秒'''
QUESTIONS = '''43. 单选题 题干 内容 A 正确答案 30 % 全站正确率 2 秒 答题用时 C 易错项
解析 示意 来源 行测样卷（甲）第43题 笔记
44. 单选题 题干 内容 B 正确答案 C 你的答案 46 % 全站正确率 0 秒 答题用时 C 易错项
解析 示意 来源 行测样卷（甲）第44题 笔记 答题卡 政治理论 常识判断'''


class HistoryTests(unittest.TestCase):
    def test_history_tabs_and_joined_date(self):
        text = ('练习试卷\n批量管理\n模拟A卷\n难度4.32026.12.13\n\n99.2/100 分\n\n'
                '模拟A卷\n难度4.32026.12.13\n继续做题')
        for sample in (text, ' '.join(text.split())):
            with self.subTest(sample=sample):
                result = history(sample, '模拟A卷', DAY)
                self.assertEqual(result['state'], 'unique')
                self.assertEqual(result['unfinished'], 1)
                self.assertEqual(result['completed'], [dict(score=99.2, difficulty=4.3)])

    def test_practice_counts_without_grade(self):
        title = '专项智能练习（数量关系）'
        day = '2026-11-27'
        text = '专项智能练习（数量关系）\n难度4.62026.11.27\n\n共30题，答对14题'
        for sample in (text, text.replace('共30题，答对14题', '共\n30题,\n答对\n14题')):
            with self.subTest(sample=sample):
                result = history(sample, title, day)
                self.assertEqual(result['completed'], [dict(total=30, correct=14, difficulty=4.6)])
                self.assertEqual(history(sample, title, day, 46.7)['state'], 'no_match')
        self.assertEqual(history(' '.join((text * 2).split()), title, day)['state'], 'ambiguous')
        for invalid in ('共30题，答对31题', '共0题，答对0题', '共30题'):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                history(text.replace('共30题，答对14题', invalid), title, day)

    def test_completed_and_pending(self):
        text = '\n'.join([ROW.replace('99.2/100 \n分', '继续做题'), '其他' + ROW,
                          ROW.replace('12.13', '12.12'), ROW.replace('99.2', '92.8'), ROW])
        result = history(text, TITLE, DAY)
        self.assertEqual(result['state'], 'ambiguous')
        self.assertEqual([row['score'] for row in result['completed']], [92.8, 99.2])
        self.assertEqual(result['unfinished'], 1)
        self.assertEqual(history(text, TITLE, DAY, 99.2)['state'], 'unique')
        self.assertFalse(history(text, TITLE, DAY, 96)['ok'])

    def test_same_day_score_stays_ambiguous(self):
        text = ' '.join((ROW + '\n' + ROW).split())
        self.assertEqual(history(text, TITLE, DAY, '99.20')['state'], 'ambiguous')

    def test_incomplete_history_does_not_imply_uniqueness(self):
        text = ROW + '\n' + ROW.split('99.2')[0]
        with self.assertRaises(ValueError):
            history(text, TITLE, DAY)

    def test_no_match_and_bad_input(self):
        self.assertEqual(history(ROW, '样卷（甲）', DAY)['state'], 'no_match')
        for day, score in [(DAY, 101), ('2026-02-30', 99.2), (DAY, 'NaN')]:
            with self.subTest(day=day, score=score), self.assertRaises(ValueError):
                history(ROW, TITLE, day, score)


class ReportTests(unittest.TestCase):
    def test_report_number_can_differ_from_source(self):
        text = ('38. 单选题 D 正确答案 B 你的答案 A 易错项 解析 来源 模拟甲卷第47题 笔记 '
                '47. 单选题 C 正确答案 D 易错项 解析 来源 模拟乙卷第6题 笔记')
        result = report(HEADER + '\n' + text)
        self.assertEqual(result['wrong_details'], [dict(number=38, correct='D', selected='B')])

    def test_minimal_fields_adjacent_to_easy_choice(self):
        # 保留选项字母但删去题干、选项文字、正确率和用时后的判卷区。
        for answer in ('D 正确答案 B 你的答案 A 易错项', 'D 正确答案 B 你的答案 B 易错项',
                       '正确答案 D 你的答案 B C 易错项'):
            text = ('37. 单选题 A B C D B 正确答案 D 易错项 解析 笔记 '
                    f'38. 单选题 A B C D {answer} 解析 笔记 '
                    '39. 单选题 A B C D A 正确答案 B 易错项 解析 笔记')
            with self.subTest(answer=answer):
                result = report(HEADER + '\n' + '\n'.join(text.split()))
                self.assertTrue(result['wrong_details_complete'])
                self.assertEqual(result['wrong_details'], [dict(number=38, correct='D', selected='B')])

    def test_incomplete_answer_cannot_use_neighboring_letters(self):
        for answer in ('正确答案 B 你的答案 C 易错项', '正确答案 B 你的答案',
                       '正确答案 你的答案 C 易错项'):
            with self.subTest(answer=answer):
                result = report(HEADER + '\n38. 单选题 A B C D ' + answer)
                self.assertEqual(result['wrong_details'], [])

    def test_answer_before_label_and_misleading_easy_choice(self):
        wrong = ('44.\n单选题\n题干\nA\n...\nD\n...\nA\n正确答案\nC\n你的答案\n28\n%\n全站正确率\n'
                 '1\n秒\n答题用时\nC\n易错项\n解析\n...\n来源\n模拟A卷第44题\n笔记\n45.\n单选题')
        correct = '\n题干\nD\n正确答案\n40\n%\n全站正确率\n1\n秒\n答题用时\nB\n易错项'
        sample = HEADER.replace(TITLE, '模拟A卷') + '\n' + wrong + correct
        result = report(sample)
        self.assertEqual(result['wrong_details'], [dict(number=44, correct='A', selected='C')])
        self.assertEqual(report(sample.replace('C\n你的答案\n', ''))['wrong_details'], [])

    def test_nested_category_is_not_added_to_module(self):
        heading = HEADER.replace(TITLE, '模拟A卷')
        categories = ('政治理论 总题数 20题 答对 20道 正确率 100% 用时 15分3秒 '
                      '新思想 总题数 16题 答对 16道 正确率 100% 用时 15分1秒')
        result = report('\n'.join((heading + ' ' + categories).split()), '模拟A卷')
        self.assertEqual(result['modules'], {'政治理论': dict(total=20, correct=20, seconds=903)})
        self.assertFalse(result['modules_complete'])
        self.assertFalse(result['wrong_details_complete'])

    def test_visible_fields_split_or_joined(self):
        for separator in (' ', '\n'):
            text = separator.join((HEADER + ' ' + MODULES + ' ' + QUESTIONS).split())
            result = report(text, TITLE, '99.2')
            self.assertEqual(result['correct'], 129)
            self.assertEqual(result['unanswered'], 0)
            self.assertEqual(result['seconds'], 2001)
            self.assertEqual(result['average_score'], 56.2)
            self.assertEqual(result['beaten_percent'], 99.9)
            self.assertTrue(result['modules_complete'])
            self.assertEqual(len(result['modules']), 6)
            self.assertEqual(sum(m['seconds'] for m in result['modules'].values()), 2001)
            self.assertEqual(result['wrong_details'], [dict(number=44, selected='C', correct='B')])
            self.assertTrue(result['wrong_details_complete'])

    def test_label_first_and_incomplete_modules(self):
        text = HEADER.replace('99.2 /100 我的得分', '我的得分：99.2／100')
        result = report(text + MODULES.splitlines()[0] + '第44题 正确答案：B 你的答案：C')
        self.assertFalse(result['modules_complete'])
        self.assertEqual(result['wrong_details'][0]['correct'], 'B')

    def test_no_guessing_from_counts_statistics_or_source(self):
        for body in ('', '来源 样卷第44题 笔记 B 正确答案 C 你的答案',
                     '44. 单选题 A 正确答案 30 % 全站正确率 C 易错项',
                     '44. 单选题 解析 B 正确答案 C 你的答案',
                     '44. 单选题 D 正确答案 B 你的答案 A'):
            with self.subTest(body=body):
                result = report(HEADER + body)
                self.assertEqual(result['wrong_details'], [])
                self.assertFalse(result['wrong_details_complete'])

    def test_reject_unconfirmed_or_inconsistent_summaries(self):
        for text in (HEADER.replace('我的得分', ''), HEADER + HEADER,
                     HEADER.replace('33分 21秒', '33分 22秒'),
                     HEADER.replace('答对 129', '答对 130'), HEADER.replace('未答 0题', ''),
                     HEADER + MODULES.replace('答对 29', '答对 31'), HEADER + MODULES + MODULES,
                     HEADER + MODULES.replace('30 题', '29 题'),
                     HEADER + QUESTIONS + '45. 单选题 B 正确答案 C 你的答案'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                report(text)
        for kwargs in (dict(title='乙卷'), dict(score=96)):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                report(HEADER, **kwargs)

    def test_cli_stdin_privacy_and_errors(self):
        for args, text, expected in [(['report'], HEADER, 0),
                                     (['history', '-', '--title', TITLE, '--date', DAY], ROW + '\n' + ROW, 1),
                                     (['report'], '缺少得分字段', 2)]:
            cmd = [sys.executable, '-B', '-X', 'utf8', str(SCRIPTS / 'read_report.py'), *args]
            if args == ['report']:
                cmd.append('-')
            run = subprocess.run(cmd, input=text + '\n昵称示例 https://example.invalid/private',
                                 capture_output=True, encoding='utf-8')
            self.assertEqual(run.returncode, expected, run.stderr)
            for token in (TITLE, '昵称示例', 'example.invalid', 'private'):
                self.assertNotIn(token, run.stdout + run.stderr)
            if expected != 2:
                self.assertEqual(json.loads(run.stdout)['ok'], expected == 0)


if __name__ == '__main__':
    unittest.main()
