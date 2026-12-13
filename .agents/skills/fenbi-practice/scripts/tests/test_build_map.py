"""用合成的页面表和题型路径验证离线导航生成器。"""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_map


TABLE = r'''| 区域 | 功能 | 操作路径 | 核验与边界 | 证据 |
|:---|---:|:---:|---|---|
| 目录 | 选择 | 首页 → 模块 | 同名需区分 | 直连 |
| 目录 | 筛选 | 目录 → 筛选 | 类型甲\|乙 | 入口 |
| 报告 | 详情 | 练习 → 报告 | 文本包含 </script> | 留存 |
'''
TREE = '甲\n甲 > 全部\n甲>文字/数字\n\n乙\n乙 > 全部\n'
TEMPLATE = '<script type="application/json">__FENBI_MAP_DATA__</script>'


class SourceTests(unittest.TestCase):
    def test_table_order_escape_and_date(self):
        rows, date = build_map.read_pages('核验日期2025-05-06更新\n' + TABLE + '\n附注 | 忽略')
        self.assertEqual(date, '2025-05-06')
        self.assertEqual([r[-1] for r in rows], ['直连', '入口', '留存'])
        self.assertEqual(rows[1], ['目录', '筛选', '目录 → 筛选', '类型甲|乙', '入口'])

    def test_only_date_before_table_is_used(self):
        rows, date = build_map.read_pages(TABLE.replace('同名需区分', '2024-12-31'))
        self.assertEqual(rows[0][3], '2024-12-31')
        self.assertEqual(date, '')

    def test_reject_missing_or_ambiguous_table(self):
        for bad in ('', TABLE + TABLE, TABLE.replace('区域', '分区'),
                    TABLE.splitlines()[0], '\n'.join(TABLE.splitlines()[:2]),
                    TABLE.replace('---:', '标记', 1)):
            with self.subTest(source=bad), self.assertRaises(ValueError):
                build_map.read_pages(bad)

    def test_invalid_row_reports_source_line(self):
        for bad in ('', '未核实', '直连 | 多余字段'):
            source = '# 标题\n' + TABLE.replace('入口', bad)
            with self.subTest(evidence=bad), self.assertRaisesRegex(ValueError, '第 5 行'):
                build_map.read_pages(source)

    def test_path_order_and_same_name_in_different_modules(self):
        self.assertEqual(build_map.read_topics(TREE), [
            ('甲',), ('甲', '全部'), ('甲', '文字/数字'), ('乙',), ('乙', '全部')])

    def test_reject_empty_duplicate_or_unattached_paths(self):
        for bad in ('\n ', '甲\n 甲 ', '甲\n甲 > ', '甲\n甲 >> 乙',
                    '甲 > 乙\n甲', '甲\n甲 > 乙 > 丙', TREE + '乙>全部'):
            with self.subTest(paths=bad), self.assertRaises(ValueError):
                build_map.read_topics(bad)


class BuildTests(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.refs = self.root / 'references'
        self.refs.mkdir()
        self.template = self.root / 'assets' / 'map.html'
        self.template.parent.mkdir()
        self.template.write_text(TEMPLATE, encoding='utf-8')
        (self.refs / 'page-map.md').write_text('2025-05-06\n' + TABLE, encoding='utf-8-sig')
        (self.refs / 'xingce-paths.txt').write_text(TREE, encoding='utf-8-sig')
        self.output = self.root / '离线 阅读' / '导航.HTML'

    def test_utf8_bom_and_embedded_json_round_trip(self):
        self.assertEqual(build_map.build(self.output, self.root), (3, 5))
        html = self.output.read_text(encoding='utf-8')
        self.assertNotIn(build_map.MARKER, html)
        self.assertEqual(html.count('</script>'), 1)
        data = json.loads(html.split('>', 1)[1].removesuffix('</script>'))
        self.assertEqual(data['date'], '2025-05-06')
        self.assertEqual(data['pages'][-1][3], '文本包含 </script>')
        self.assertEqual(data['topics'][2], ['甲', '文字/数字'])
        self.assertEqual(data['topics'][-1], ['乙', '全部'])

    def test_template_needs_exactly_one_marker(self):
        for bad in ('无数据占位符', TEMPLATE * 2):
            self.template.write_text(bad, encoding='utf-8')
            with self.subTest(template=bad), self.assertRaises(ValueError):
                build_map.build(self.output, self.root)
            self.assertFalse(self.output.exists())

    def test_protect_template_and_non_html_files(self):
        for path in (self.template, self.refs / '..' / 'assets' / 'map.html',
                     self.refs / 'page-map.md', self.refs / 'xingce-paths.txt'):
            original = path.read_bytes()
            with self.subTest(target=path), self.assertRaises(ValueError):
                build_map.build(path, self.root)
            self.assertEqual(path.read_bytes(), original)

    def test_bad_source_preserves_last_valid_output(self):
        output = self.root / '上一版.htm'
        build_map.build(output, self.root)
        original = output.read_bytes()
        (self.refs / 'xingce-paths.txt').write_text('无上级 > 题型', encoding='utf-8')
        with self.assertRaises(ValueError):
            build_map.build(output, self.root)
        self.assertEqual(output.read_bytes(), original)


if __name__ == '__main__':
    unittest.main()
