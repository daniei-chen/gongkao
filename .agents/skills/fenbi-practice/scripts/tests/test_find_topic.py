"""对行测实测目录做完整性检查，并验证命令行的消歧和返回状态。"""

from collections import Counter
from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import find_topic as topic


class TopicTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths = topic.load_paths()

    def test_snapshot_integrity(self):
        keys = set(self.paths)
        self.assertEqual(len(self.paths), len(keys))
        self.assertEqual(Counter(map(len, self.paths)), {1: 6, 2: 35, 3: 112, 4: 149})
        for path in self.paths:
            for level in range(1, len(path)):
                self.assertIn(path[:level], keys)
        duplicates = {k: n for k, n in Counter(p[-1] for p in self.paths).items() if n > 1}
        self.assertEqual(duplicates, {"全部": 6, "特殊问法": 2})

    def test_bad_data_rejected(self):
        for lines in ([], ["判断", " 判断 "], ["判断 > 图推"], ["判断", "判断 >> 点"]):
            with self.subTest(lines=lines), self.assertRaises(ValueError):
                topic.parse_paths(lines)

    def test_every_path_and_direct_children_in_order(self):
        kinds = Counter()
        for path in self.paths:
            with self.subTest(path=path):
                query = " > ".join(path)
                found = topic.lookup(self.paths, query)
                self.assertEqual(found["status"], "unique")
                item, = found["results"]
                self.assertEqual(item["path"], list(path))
                self.assertEqual(item["depth"], len(path))
                kinds[item["kind"]] += 1
                children = topic.lookup(self.paths, query, children=True)
                self.assertEqual(children["status"], "children")
                self.assertEqual(children["parent"], item)
                expected = [list(p) for p in self.paths if p[:-1] == path]
                self.assertEqual([p["path"] for p in children["results"]], expected)
                self.assertEqual(item["child_count"], len(expected))
                if item["kind"] in ("leaf", "all"):
                    self.assertFalse(expected)
        self.assertEqual(kinds, {"module": 6, "branch": 56, "all": 6, "leaf": 234})

    def test_aliases(self):
        for alias, label in topic.ALIASES.items():
            with self.subTest(alias=alias):
                result = topic.lookup(self.paths, alias)
                self.assertEqual(result["status"], "unique")
                self.assertEqual(result["results"][0]["path"][-1], label)

    def test_keywords_across_levels_and_slash_names(self):
        for query, expected in [
            ("转折 逻填", "关联关系-转折关系"), ("图推 数量", "数量规律"),
            ("资料 年均 增长量", "年均增长量"), ("多定义 特殊问法", "特殊问法"),
            ("判断 > 图推 > 文字/字母/数字类", "文字/字母/数字类"),
            ("真假推理→只有一真/一假", "只有一真/一假"),
        ]:
            with self.subTest(query=query):
                result = topic.lookup(self.paths, query)
                self.assertEqual(result["status"], "unique")
                self.assertEqual(result["results"][0]["path"][-1], expected)

    def test_modules_and_all(self):
        result = topic.lookup(self.paths)
        self.assertEqual(result["status"], "modules")
        self.assertEqual(result["count"], 6)
        for module in result["results"]:
            name = module["path"][0]
            group = topic.lookup(self.paths, module=name, children=True)
            self.assertEqual(group["parent"], module)
            self.assertEqual(group["results"][0]["kind"], "all")
            self.assertEqual(group["results"][0]["path"], [name, "全部"])

    def test_cli_status_json(self):
        for args, code, status, count in [
            (["特殊问法", "--children"], 3, "ambiguous", 2),
            (["全部"], 3, "ambiguous", 6),
            (["--module", "判断", "特殊问法"], 0, "unique", 1),
            (["图推", "--children"], 0, "children", 8),
            (["图推", "--module", "言语"], 1, "not_found", 0),
            (["图推 > 判断"], 1, "not_found", 0),
            (["判断 > > 位置规律"], 2, "error", 0),
            (["--module", "无此模块"], 2, "error", 0),
        ]:
            with self.subTest(args=args):
                output = io.StringIO()
                with redirect_stdout(output):
                    self.assertEqual(topic.main([*args, "--json"]), code)
                data = json.loads(output.getvalue())
                self.assertEqual((data["status"], data["count"]), (status, count))
                self.assertEqual(len(data["results"]), count)

    def test_cli_readable_paths(self):
        output = io.StringIO()
        with redirect_stdout(output):
            self.assertEqual(topic.main(["特殊问法"]), 3)
        self.assertIn("[末级] 判断推理 > 定义判断 > 多定义 > 特殊问法", output.getvalue())
        self.assertIn("[末级] 言语理解与表达 > 片段阅读 > 中心理解题 > 特殊问法", output.getvalue())
        self.assertIn("不可自动开题", output.getvalue())


if __name__ == "__main__":
    unittest.main()
