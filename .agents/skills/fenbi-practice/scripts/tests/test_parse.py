"""解析器回归测试。可设置 FENBI_TEST_PAPERS 指向本机包含 ah、city 的目录。"""

import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from parse_fenbi_dump import extract_blocks, main, parse_blocks, render_markdown
from plans import build_plan


def question(n, choices='A\n甲\nB\n乙\nC\n丙\nD\n丁'):
    return f'{n}.\n单选题\n示例题干 {n}\n{choices}'


class ParseTests(unittest.TestCase):
    def test_whole_paper_and_material_boundaries(self):
        text = '\r\n'.join([
            '（1题）', '说明文字', question(1), '材料', '第一段', '第二段', '请选择题',
            question(2), question(3), '资料分析', '（2题）', '新章节说明',
            '材料', '另一组', '请选择题', question(4), question(5), '数量关系', question(6),
        ])
        qs = parse_blocks([{'txt': text}], expected=6)
        self.assertEqual([q['material'] for q in qs],
                         ['', '第一段\n第二段', '第一段\n第二段', '另一组', '另一组', ''])
        self.assertTrue(all(q['options']['D'] == '丁' for q in qs))
        self.assertTrue(all(q['has_images'] is False for q in qs))
        self.assertEqual(render_markdown('样卷', qs).count('第一段'), 1)

    def test_multiline_and_order(self):
        blocks = [{'txt': question(2)},
                  {'txt': '1. 单选题\n题干\n补充条件\nA. 甲\n甲二\nB. 乙\nC. 丙\nD. 丁\n丁二'}]
        first, last = parse_blocks(blocks, 2)
        self.assertEqual([first['number'], last['number']], [1, 2])
        self.assertEqual(first['stem'], '题干\n补充条件')
        self.assertEqual(first['options'], {'A': '甲\n甲二', 'B': '乙', 'C': '丙', 'D': '丁\n丁二'})

    def test_material_navigation_across_blocks_preserves_evidence(self):
        table = [[['列名', '数值'], ['示例', 100]]]
        blocks = [{'txt': '材料\n共同条件\n1题 2题\n' + question(1), 'tblData': table,
                   'imgSrcs': ['https://host.invalid/a/plot.png?key=private#frag']},
                  {'txt': question(2)}, {'txt': question(3)}]
        qs = parse_blocks(blocks, 3)
        for q in qs[:2]:
            self.assertEqual(q['material'], '共同条件')
            self.assertEqual(q['images'], ['plot.png'])
            self.assertEqual(q['tables'], table)
            self.assertIs(q['has_images'], True)
        self.assertEqual(qs[2]['material'], '')
        self.assertIs(qs[2]['has_images'], False)
        md = render_markdown('样卷', qs)
        self.assertIn('数值', md)
        self.assertIn('plot.png', md)
        self.assertNotIn('private', md + json.dumps(qs))

    def test_images_and_empty_options_never_reused(self):
        blocks = [
            {'txt': question(1, 'A\nB\nC\nD')},
            {'txt': question(2, 'A\nA\nB\nB\nC\nC\nD\nD')},
            {'txt': question(3, 'A\n甲\nB\nC\n丙\nD\n丁')},
            {'txt': question(4), 'has_images': True},
            {'txt': '材料\n请选择题\n' + question(5)},
            {'txt': question(6), 'tblData': ['第一行\n第二行']},
            {'txt': question(7).replace('示例题干', '如下图所示')},
            {'txt': question(8)},
        ]
        qs = parse_blocks(blocks)
        self.assertTrue(all(set(q['options']) == set('ABCD') for q in qs))
        self.assertEqual(qs[2]['options']['B'], '')
        self.assertEqual([q['has_images'] for q in qs], [True] * 7 + [False])
        paper = {'id': 'demo', 'questions': qs}
        previous = build_plan(paper, 'A' * len(qs))
        self.assertEqual(build_plan(paper, None, [(paper, previous)])['reused'], [8])

    def test_invalid_input(self):
        for text, expected, message in [
            (question(1) + '\n' + question(3), 0, '缺少题号 2'),
            (question(1), 2, '缺少题号 2'),
            (question(1) + '\n' + question(1), 2, '重复题号 1'),
            (question(0), 1, '超出'), (question(2), 1, '超出'),
            (question(1)[3:], 1, '缺少题号'), (question(1, 'A\nB\nD'), 1, '选项'),
            ('', 0, '未找到'),
        ]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                parse_blocks([{'txt': text}], expected)

    def test_json_shapes(self):
        blocks = [{'txt': question(1)}, {'txt': question(2)}]
        for shape in (blocks, {'value': {'data': blocks}}, {'items': blocks}, {'blocks': blocks},
                      {'q1_1': blocks[:1], 'q2_2': blocks[1:]}):
            self.assertEqual(extract_blocks(shape), blocks)

    def test_cli_validates_before_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            raw, chunk, md, out = (Path(tmp) / name for name in ('a.txt', 'b.json', 'p.md', 'p.json'))
            raw.write_text(question(1), encoding='utf-8-sig')
            chunk.write_text(json.dumps({'data': [{'txt': question(2)}]}), encoding='utf-8')
            args = ['--inputs', str(raw), str(chunk), '--title', '试卷', '--id', 'p',
                    '--output', str(md), '--json-out', str(out), '--expected']
            with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
                main(args + ['3'])
            self.assertFalse(md.exists() or out.exists())
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(args + ['2']), 0)
            paper = json.loads(out.read_text(encoding='utf-8'))
            self.assertEqual((paper['id'], paper['title']), ('p', '试卷'))
            self.assertIn('示例题干 2', md.read_text(encoding='utf-8'))
            self.assertEqual(build_plan(paper, 'AC')['answers'], {'1': 'A', '2': 'C'})

    @unittest.skipUnless(os.getenv('FENBI_TEST_PAPERS'), '未指定本地回归文本目录')
    def test_local_text(self):
        for folder, count, image_only in [('ah', 125, 121), ('city', 130, 111)]:
            with self.subTest(folder=folder):
                path = Path(os.environ['FENBI_TEST_PAPERS']) / folder / 'paper.txt'
                qs = parse_blocks([{'txt': path.read_text(encoding='utf-8-sig')}], count)
                self.assertEqual(len(qs), count)
                self.assertTrue(all(q['stem'] and set(q['options']) == set('ABCD') for q in qs))
                self.assertTrue(all('请选择题' not in q['options']['D'] for q in qs))
                self.assertFalse(any(q['material'] for q in qs[:105]))
                for i in range(105, count, 5):
                    self.assertTrue(qs[i]['material'] != qs[i - 1]['material'])
                    self.assertTrue(all(q['material'] == qs[i]['material'] for q in qs[i:i + 5]))
                self.assertTrue(all(q['has_images'] for q in qs[image_only - 1:image_only + 4]))


if __name__ == '__main__':
    unittest.main()
