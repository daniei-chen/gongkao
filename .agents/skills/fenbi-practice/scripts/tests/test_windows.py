"""离线模拟前台窗口、UIA 控件和选中圆，无需安装 Windows 依赖。"""

import io
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import windows_fenbi as win
from plans import build_plan


GUIDE = 'https://www.fenbi.com/spa/tiku/guide/xingce'
EXERCISE = 'https://spa.fenbi.com/ti/exam/exercise/demo-1'
FIRST = '1.\n单选题\n选择甲\nA. 甲\nB. 乙\nC. 丙\nD. 丁'
SECOND = '2．单选题\n选择下图中的阴影区域\nA\nB\nC\nD'
TEXT = FIRST + '\n' + SECOND


class PageTests(unittest.TestCase):
    def test_desktop_actions_require_explicit_opt_in_before_connecting(self):
        for args in (['select', '判断推理'], ['fill', 'paper', 'plan', '--start', '1'],
                     ['audit', 'paper', 'plan', '--out', 'observed.json']):
            with self.subTest(action=args[0]), redirect_stderr(io.StringIO()):
                with patch.object(win, 'Browser') as browser, patch.object(sys, 'argv', ['test', *args]):
                    with self.assertRaises(SystemExit) as error:
                        win.main()
                    self.assertEqual(error.exception.code, 2)
                    browser.assert_not_called()
                with self.assertRaises(SystemExit):
                    win.parse_args([*args, '--allow'])
                self.assertTrue(win.parse_args([*args, '--allow-desktop']).allow_desktop)
        self.assertEqual(win.parse_args(['inspect']).action, 'inspect')
        self.assertEqual(win.parse_args(['extract', '--out', 'paper.json']).action, 'extract')

    def test_known_pages_only(self):
        self.assertEqual(win.page_type(GUIDE), 'guide')
        self.assertEqual(win.page_type(EXERCISE + '/?from=practice#1'), 'exercise')
        for url in ('', EXERCISE.replace('https:', 'http:'),
                    EXERCISE.replace('spa.fenbi.com', 'example.invalid'),
                    EXERCISE.replace('/exercise/', '/solution/'), EXERCISE + '/other'):
            with self.subTest(url=url):
                self.assertIsNone(win.page_type(url))

    def test_paper_identity_tracks_exercise_and_text(self):
        original = win.read_paper(EXERCISE, '样卷', TEXT, 2)
        self.assertEqual(original, win.read_paper(EXERCISE + '?from=menu', '样卷', TEXT, 2))
        for url, text in ((EXERCISE + '2', TEXT), (EXERCISE, TEXT.replace('选择甲', '选择乙'))):
            with self.subTest(url=url):
                self.assertNotEqual(original['id'], win.read_paper(url, '样卷', text, 2)['id'])

    def test_reject_wrong_page_count_and_source_order(self):
        for url, text, total in ((GUIDE, TEXT, 2), (EXERCISE, TEXT, 0), (EXERCISE, FIRST, 2),
                                 (EXERCISE, SECOND + '\n' + FIRST, 2),
                                 (EXERCISE, FIRST + '\n' + FIRST, 2)):
            with self.subTest(url=url, text=text, total=total), self.assertRaises(ValueError):
                win.read_paper(url, '样卷', text, total)


def node(name, y=200):
    rect = SimpleNamespace(left=100, right=400, top=y - 12, bottom=y + 12)
    return SimpleNamespace(Name=name, IsOffscreen=False, BoundingRectangle=rect,
                           GetParentControl=lambda: None, blue=0)


class BrowserTests(unittest.TestCase):
    def setUp(self):
        # 模拟文档、正文、答题卡三层控件。列表项和文字节点可独立修改。
        self.doc = node('样卷')
        self.doc.BoundingRectangle = SimpleNamespace(left=0, right=900, top=0, bottom=800)
        self.url = SimpleNamespace(Value=EXERCISE)
        self.doc.GetValuePattern = lambda: self.url
        self.main = SimpleNamespace(text=[node(line) for line in TEXT.splitlines()])
        self.items = [node(letter, 200 + i * 40) for i, letter in enumerate('ABCDABCD')]
        self.main.items = self.items
        self.counter = node('0')
        self.card = SimpleNamespace(text=[node('答题卡'), self.counter, node('/2')])
        root = SimpleNamespace(GetChildren=lambda: [None, self.main, self.card])
        self.doc.GetFirstChildControl = lambda: root
        self.window = SimpleNamespace(ProcessId=123, documents=[self.doc])

        self.ui = Mock()
        self.ui.GetForegroundWindow.return_value = 17
        self.ui.ControlFromHandle.return_value = self.window
        self.ui.ControlsAreSame.side_effect = lambda a, b: a is b
        self.ui.ControlFromPoint.side_effect = self.hit
        process = Mock()
        process.Process.return_value.name.return_value = 'Codex.exe'
        self.sleep = Mock()
        self.save = Mock()
        kinds = {50030: 'documents', 50020: 'text', 50007: 'items'}
        mocks = patch.multiple(
            win, create=True, uia=self.ui, psutil=process, ImageGrab=SimpleNamespace(grab=self.grab),
            time=SimpleNamespace(sleep=self.sleep), save=self.save,
            controls=lambda root, kind: getattr(root, kinds[kind]),
        )
        mocks.start()
        self.addCleanup(mocks.stop)
        self.paper = win.read_paper(EXERCISE, self.doc.Name, TEXT, 2)
        self.plan = build_plan(self.paper, 'AD')

    def hit(self, x, y):
        for item in self.items:
            rect = item.BoundingRectangle
            if rect.left < x < rect.right and rect.top < y < rect.bottom:
                return item
        return None

    def grab(self, box, all_screens):
        left, top, right, bottom = box
        item = self.hit((left + right) // 2, (top + bottom) // 2)
        blue = item.blue
        white = (right - left) * (bottom - top) - blue
        pixels = [(40, 100, 240)] * blue + [(255, 255, 255)] * white
        tile = SimpleNamespace(getdata=lambda: pixels)
        return SimpleNamespace(convert=lambda mode: tile)

    def operate(self, action, **kwargs):
        args = SimpleNamespace(action=action, paper='paper', plan='plan', offset=16,
                               out='output', **kwargs)
        inputs = {'paper': self.paper, 'plan': self.plan}
        with patch.object(win, 'read_json', inputs.__getitem__), redirect_stdout(io.StringIO()):
            return win.operate(win.Browser(), args)

    def test_foreground_process_and_single_visible_document(self):
        win.psutil.Process.return_value.name.return_value = 'other.exe'
        with self.assertRaises(ValueError):
            win.Browser()
        win.psutil.Process.return_value.name.return_value = 'ChatGPT.exe'
        self.doc.IsOffscreen = True
        with self.assertRaises(ValueError):
            win.Browser()
        self.doc.IsOffscreen = False
        self.window.documents.append(self.doc)
        with self.assertRaises(ValueError):
            win.Browser()
        self.ui.Click.assert_not_called()

    def test_focus_or_url_change_stops_before_read(self):
        browser = win.Browser()
        self.ui.GetForegroundWindow.return_value = 18
        with self.assertRaises(ValueError):
            browser.extract()
        self.ui.GetForegroundWindow.return_value = 17
        self.url.Value = EXERCISE + '2'
        with self.assertRaises(ValueError):
            browser.extract()
        self.ui.Click.assert_not_called()

    def test_page_loses_url_pattern_after_binding(self):
        browser = win.Browser()
        browser.bind(self.paper)
        self.doc.GetValuePattern = lambda: None
        with self.assertRaisesRegex(ValueError, '页面已改变'):
            browser.fill_one(1, 'A')
        self.ui.Click.assert_not_called()

    def test_empty_document_while_loading_does_not_save(self):
        self.doc.GetFirstChildControl = lambda: None
        with self.assertRaisesRegex(ValueError, '缺少练习区或答题卡'):
            self.operate('extract')
        self.save.assert_not_called()
        self.ui.Click.assert_not_called()

    def test_guide_filters_hidden_labels_and_refuses_ambiguous_choice(self):
        self.url.Value = GUIDE
        hidden = node('判断推理')
        hidden.IsOffscreen = True
        self.doc.text = [node('行测'), node('其他'), hidden]
        self.assertEqual(self.operate('inspect'), {'page': 'guide', 'visible': ['行测']})
        self.doc.text.append(node('行测'))
        with self.assertRaises(ValueError):
            self.operate('select', topic='行测')
        self.ui.Click.assert_not_called()

    def test_read_exercise_and_flag_image_question(self):
        self.counter.Name = '1'
        self.assertEqual(self.operate('inspect'), dict(page='exercise', title='样卷', total=2, answered=1))
        self.assertEqual(self.operate('extract'), dict(total=2, review=[2]))
        self.save.assert_called_once_with('output', self.paper)
        first, second = self.paper['questions']
        self.assertEqual(first['options'], dict(zip('ABCD', '甲乙丙丁')))
        self.assertTrue(second['has_images'])
        self.ui.Click.assert_not_called()

    def test_bad_card_or_option_order_stops_binding(self):
        self.card.text[2].Name = '共2题'
        with self.assertRaises(ValueError):
            self.operate('extract')
        self.card.text[2].Name = '/2'
        self.items[4], self.items[5] = self.items[5], self.items[4]
        with self.assertRaises(ValueError):
            self.operate('fill', start=1, size=1)
        self.save.assert_not_called()
        self.ui.Click.assert_not_called()

    def test_same_question_count_wrong_paper_cannot_bind(self):
        self.main.text[2].Name = '选择乙'
        with self.assertRaises(ValueError):
            self.operate('fill', start=1, size=2)
        self.ui.Click.assert_not_called()

    def test_skip_existing_and_click_only_second_question_once(self):
        self.items[0].blue = 350
        self.counter.Name = '1'

        def select(x, y, **kwargs):
            self.hit(x, y).blue = 350
            self.counter.Name = '2'

        self.ui.Click.side_effect = select
        self.assertEqual(self.operate('fill', start=1, size=2), {'answered': 2})
        self.ui.Click.assert_called_once()
        self.assertIs(self.hit(*self.ui.Click.call_args.args), self.items[7])
        self.assertTrue(self.operate('audit')['ok'])
        self.ui.Click.assert_called_once()

    def test_conflict_stops_entire_batch(self):
        self.items[1].blue = 350
        self.counter.Name = '1'
        with self.assertRaisesRegex(ValueError, '已有 B.*计划为 A'):
            self.operate('fill', start=1, size=2)
        self.ui.Click.assert_not_called()

    def test_ambiguous_color_or_multiple_selections_stop_click(self):
        for first, second in ((200, 0), (350, 350)):
            self.items[0].blue, self.items[1].blue = first, second
            with self.subTest(first=first, second=second), self.assertRaises(ValueError):
                self.operate('fill', start=1, size=1)
        self.ui.Click.assert_not_called()

    def test_overlay_blocks_click(self):
        overlay = node('弹窗')
        self.ui.ControlFromPoint.side_effect = lambda x, y: overlay
        with self.assertRaisesRegex(ValueError, '遮挡'):
            self.operate('fill', start=1, size=1)
        self.ui.Click.assert_not_called()

    def test_offscreen_choice_without_scroll_pattern_stops_batch(self):
        self.items[3].IsOffscreen = True
        self.items[3].GetScrollItemPattern = lambda: None
        with self.assertRaisesRegex(ValueError, '无法自动滚动'):
            self.operate('fill', start=1, size=2)
        self.ui.Click.assert_not_called()

    def test_counter_changes_before_click(self):
        self.sleep.side_effect = lambda delay: setattr(self.counter, 'Name', '1')
        with self.assertRaisesRegex(ValueError, '已答数变化'):
            self.operate('fill', start=1, size=1)
        self.ui.Click.assert_not_called()

    def test_count_without_highlight_or_highlight_without_count_never_retries(self):
        for count, blue in (('1', 0), ('0', 350), ('2', 350)):
            self.items[0].blue = 0
            self.counter.Name = '0'
            self.ui.Click.reset_mock()

            def incomplete_click(*args, **kwargs):
                self.counter.Name = count
                self.items[0].blue = blue

            self.ui.Click.side_effect = incomplete_click
            with self.subTest(count=count, blue=blue), self.assertRaisesRegex(ValueError, '未核实'):
                self.operate('fill', start=1, size=2)
            self.ui.Click.assert_called_once()

    def test_audit_equal_count_wrong_letter_keeps_observed_sheet(self):
        self.items[0].blue = self.items[5].blue = 350
        self.counter.Name = '2'
        report = self.operate('audit')
        self.assertFalse(report['ok'])
        self.assertEqual(report['missing'], [])
        self.assertEqual(report['mismatches'], [dict(number=2, expected='D', observed='B')])
        self.save.assert_called_once_with('output', dict(paper_id=self.paper['id'],
                                                       answers={'1': 'A', '2': 'B'}, answered_count=2))
        self.ui.Click.assert_not_called()

    def test_audit_rejects_counter_drift_without_saving(self):
        def read_one(number):
            self.counter.Name = '1'
            return 'A' if number == 1 else None

        with patch.object(win.Browser, 'read_one', side_effect=read_one), self.assertRaises(ValueError):
            self.operate('audit')
        self.save.assert_not_called()
        self.ui.Click.assert_not_called()


if __name__ == '__main__':
    unittest.main()
