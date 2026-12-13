"""通过 Windows 辅助功能读取前台 Codex/ChatGPT 内置浏览器的粉笔练习。"""

import argparse
import hashlib
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urlsplit

from audit_clicks import audit
from parse_fenbi_dump import parse_blocks
from plans import read_json, validate_plan


TOPICS = ('行测 政治理论 常识判断 数量关系 言语理解与表达 判断推理 资料分析 '
          '逻辑填空 片段阅读 语句表达 图形推理 定义判断 类比推理 逻辑判断 '
          '数学运算 数字推理 专项练习 真题套卷 国考 安徽').split()


def page_type(url):
    parsed = urlsplit(url)
    if parsed.scheme == 'https':
        if parsed.netloc == 'www.fenbi.com' and parsed.path.startswith('/spa/tiku/guide/'):
            return 'guide'
        if parsed.netloc == 'spa.fenbi.com' and re.fullmatch(r'/ti/exam/exercise/[\w-]+/?', parsed.path):
            return 'exercise'
    return None


def read_paper(url, title, text, total):
    if page_type(url) != 'exercise' or total < 1:
        raise ValueError('需要题数明确的粉笔练习页')
    if [int(v) for v in re.findall(r'(?m)^\s*(\d+)[.．、]\s*单选题\s*$', text)] != list(range(1, total + 1)):
        raise ValueError('页面题号顺序与答题卡不一致，请检查页面加载状态')
    questions = parse_blocks([{'txt': text}], total)
    digest = hashlib.sha256((urlsplit(url).path + '\n' + text).encode()).hexdigest()[:24]
    return dict(id='fenbi-' + digest, title=title, questions=questions)


def save(path, data):
    with path.open('x', encoding='utf-8') as out:
        json.dump(data, out, ensure_ascii=False, indent=2)
        out.write('\n')


def controls(root, kind):
    # UIA 的 Text、ListItem 和 Document 子孙节点，保持网页原始顺序。
    ui = uia.uiautomation._AutomationClient.instance().IUIAutomation
    elements = root.Element.FindAll(4, ui.CreatePropertyCondition(30003, kind))
    return [uia.Control.CreateControlFromElement(elements.GetElement(i)) for i in range(elements.Length)]


class Browser:
    def __init__(self):
        self.window = uia.GetForegroundWindow()
        win = uia.ControlFromHandle(self.window)
        if not win or psutil.Process(win.ProcessId).name().lower() not in ('chatgpt.exe', 'codex.exe'):
            raise ValueError('请将显示粉笔的 Codex 或 ChatGPT 窗口置于前台')
        matches = []
        for item in controls(win, 50030):
            if item.IsOffscreen:
                continue
            pattern = item.GetValuePattern()
            url = pattern.Value if pattern else ''
            if page_type(url):
                matches.append((item, url))
        if len(matches) != 1:
            raise ValueError('未找到唯一可见的题库或练习文档，请检查前台页及辅助功能')
        self.doc, self.url = matches[0]
        self.kind = page_type(self.url)
        self.guard()

    def guard(self):
        pattern = self.doc.GetValuePattern()
        if (uia.GetForegroundWindow() != self.window or self.doc.IsOffscreen
                or not pattern or pattern.Value != self.url):
            raise ValueError('窗口焦点或页面已改变，请重新检查')

    def point(self, node, offset=None):
        self.guard()
        r, view = node.BoundingRectangle, self.doc.BoundingRectangle
        x = (r.left + r.right) // 2 if offset is None else r.left + offset
        y = (r.top + r.bottom) // 2
        if not (view.left < x < view.right and view.top < y < view.bottom
                and r.left < x < r.right and r.top < y < r.bottom and not node.IsOffscreen):
            raise ValueError('目标在可见区域外，请调整滚动位置')
        hit = uia.ControlFromPoint(x, y)
        for _ in range(10):
            if hit is None:
                break
            if uia.ControlsAreSame(hit, node):
                return x, y
            hit = hit.GetParentControl()
        raise ValueError('目标被遮挡或已移动，请检查浏览器')

    def topics(self, choose=None):
        if self.kind != 'guide':
            raise ValueError('仅在题库目录页切换类型')
        visible = [n for n in controls(self.doc, 50020) if not n.IsOffscreen and n.Name.strip() in TOPICS]
        if choose is None:
            return [n.Name.strip() for n in visible]
        targets = [n for n in visible if n.Name.strip() == choose]
        if len(targets) != 1:
            raise ValueError('该标签不可见或有多个同名项，请按页面分组选择')
        uia.Click(*self.point(targets[0]))
        return dict(clicked=choose, check='请复查页面标题或高亮选项')

    def extract(self):
        self.guard()
        root = self.doc.GetFirstChildControl()
        children = root.GetChildren() if root else []
        if self.kind != 'exercise' or len(children) < 3:
            raise ValueError('当前页面缺少练习区或答题卡')
        self.main = children[1]
        card = controls(children[2], 50020)
        if len(card) < 3 or card[0].Name != '答题卡' or not re.fullmatch(r'/\d+', card[2].Name):
            raise ValueError('答题卡布局不匹配')
        self.counter = card[1]
        self.total = int(card[2].Name[1:])
        text = '\n'.join(c.Name for c in controls(self.main, 50020))
        self.guard()
        return read_paper(self.url, self.doc.Name, text, self.total)

    def bind(self, paper):
        if self.extract() != paper:
            raise ValueError('题目内容、标题或当前练习已变更，请重新取题')
        items = [n for n in controls(self.main, 50007) if n.Name[:1] in list('ABCD')]
        if ''.join(n.Name[:1] for n in items) != 'ABCD' * self.total:
            raise ValueError('选项控件与题量或字母顺序不匹配')
        self.items = items

    def locate(self, number, letter):
        self.guard()
        node = self.items[(number - 1) * 4 + 'ABCD'.index(letter)]
        if not node.Name.startswith(letter):
            raise ValueError(f'第 {number} 题选项已变动')
        if node.IsOffscreen or not self.in_view(node):
            pattern = node.GetScrollItemPattern()
            if not pattern:
                raise ValueError('无法自动滚动，请手动定位')
            pattern.ScrollIntoView()
            time.sleep(0.28)
        return node

    def in_view(self, node):
        r, view = node.BoundingRectangle, self.doc.BoundingRectangle
        return view.top + 120 < (r.top + r.bottom) // 2 < view.bottom - 40

    def picked(self, node):
        # 仅适用于浅色主题中蓝色实心选择圆，样本只在内存中使用。
        x, y = self.point(node, self.offset)
        tile = ImageGrab.grab((x - 13, y - 12, x + 13, y + 12), all_screens=True).convert('RGB')
        blue = sum(b > 207 and r < 140 and b - r > 80 and g < 178 for r, g, b in tile.getdata())
        if self.point(node, self.offset) != (x, y) or 130 < blue < 280:
            raise ValueError('选项位置或颜色不明确，请目视复核')
        return blue >= 280

    def read_one(self, n):
        selected = [key for key in 'ABCD' if self.picked(self.locate(n, key))]
        if len(selected) > 1:
            raise ValueError(f'第 {n} 题出现多个选中信号')
        return selected[0] if selected else None

    def fill_one(self, n, key):
        current = self.read_one(n)
        if current == key:
            return '已选'
        if current:
            raise ValueError(f'第 {n} 题已有 {current}，计划为 {key}，请核对后修正')
        node = self.locate(n, key)
        before = int(self.counter.Name)
        if not 0 <= before < self.total or self.picked(node):
            raise ValueError('答题卡或选中状态异常')
        xy = self.point(node, self.offset)
        time.sleep(0.08)
        if self.point(node, self.offset) != xy or int(self.counter.Name) != before:
            raise ValueError('页面位置或已答数变化')
        uia.Click(*xy, waitTime=0.25)
        for _ in range(12):
            self.guard()
            if int(self.counter.Name) == before + 1 and self.picked(node):
                return '已回读'
            time.sleep(0.1)
        raise ValueError(f'第 {n} 题点击后未核实，请人工复查，不自动重试')


def operate(browser, args):
    if args.action == 'inspect':
        if browser.kind == 'guide':
            return dict(page='guide', visible=browser.topics())
        paper = browser.extract()
        return dict(page='exercise', title=paper['title'], total=browser.total, answered=int(browser.counter.Name))
    if args.action == 'select':
        return browser.topics(args.topic)
    if args.action == 'extract':
        paper = browser.extract()
        save(args.out, paper)
        return dict(total=browser.total, review=[q['number'] for q in paper['questions'] if q['has_images']])
    paper, plan = read_json(args.paper), read_json(args.plan)
    answers = validate_plan(paper, plan)
    browser.bind(paper)
    browser.offset = args.offset
    if args.action == 'fill':
        if not 1 <= args.start <= len(answers):
            raise ValueError('批次起点超出题目范围')
        for n in range(args.start, min(len(answers) + 1, args.start + args.size)):
            status = browser.fill_one(n, answers[n])
            print(n, answers[n], status, flush=True)
        return dict(answered=int(browser.counter.Name))
    observed = {}
    initial = int(browser.counter.Name)
    for n in answers:
        value = browser.read_one(n)
        if value:
            observed[str(n)] = value
    browser.guard()
    if int(browser.counter.Name) != initial:
        raise ValueError('核对过程中已答数发生变化，请重新回读')
    sheet = dict(paper_id=paper['id'], answers=observed, answered_count=initial)
    save(args.out, sheet)
    return audit(paper, plan, sheet)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='action', required=True)
    sub.add_parser('inspect', help='查看题库可见标签或练习标题和题数')
    desktop = argparse.ArgumentParser(add_help=False)
    desktop.add_argument('--allow-desktop', action='store_true', required=True,
                         help='仅在用户明确允许桌面点击或滚动时使用')
    sub.add_parser('select', parents=[desktop], allow_abbrev=False,
                   help='点击唯一可见的题型标签').add_argument('topic', choices=TOPICS)
    sub.add_parser('extract', help='保存当前练习').add_argument('--out', type=Path, required=True)
    for name in ('fill', 'audit'):
        mode = sub.add_parser(name, parents=[desktop], allow_abbrev=False,
                              help='填写一批' if name == 'fill' else '独立回读全卷')
        mode.add_argument('paper')
        mode.add_argument('plan')
        mode.add_argument('--offset', type=int, choices=range(8, 33), default=16, metavar='PX')
        if name == 'fill':
            mode.add_argument('--start', type=int, required=True)
            mode.add_argument('--size', type=int, choices=range(1, 6), default=1)
        else:
            mode.add_argument('--out', type=Path, required=True)
    return parser.parse_args(argv)


def main():
    args = parse_args()
    if sys.platform != 'win32':
        parser.error('该适配器仅支持 Windows，其余脚本可离线使用')
    global uia, psutil, ImageGrab
    try:
        import psutil
        import uiautomation as uia
        from PIL import ImageGrab
        result = operate(Browser(), args)
    except ImportError:
        parser.error('请安装 requirements-windows.txt 中的可选依赖')
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False))
    return int(isinstance(result, dict) and result.get('ok') is False)


if __name__ == '__main__':
    raise SystemExit(main())
