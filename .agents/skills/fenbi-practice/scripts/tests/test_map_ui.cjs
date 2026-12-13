// 在技能目录运行 node --test scripts/tests/test_map_ui.cjs。可指定本地生成的 FENBI_TEST_MAP。
'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const {readFileSync} = require('node:fs');
const {resolve} = require('node:path');
const {Script} = require('node:vm');

const html = readFileSync(resolve(__dirname, '../../assets/map.html'), 'utf8');
const script = new Script(html.match(/<script>([\s\S]*?)<\/script>/)[1], {filename:'assets/map.html'});
const fixture = {
  date:'2025-04-12',
  aliases:{'逻填':'逻辑填空'},
  pages:[
    ['首页','分类','首页 → A类','检查目录','直连'],
    ['首页','报名','首页 → 模考','只看入口','入口'],
    ['报告','历史','报告 → 详情','核对日期','留存'],
    ['报告','分类','报告 → 模块','检查标题','直连'],
  ],
  topics:[
    ['言语'], ['言语','全部'], ['言语','逻辑填空'], ['言语','逻辑填空','搭配对象'],
    ['言语','特殊问法'], ['判断'], ['判断','全部'], ['判断','特殊问法'], ['判断','文字/数字'],
  ]
};

// 仅模拟模板实际调用的节点操作。文档片段插入时展平，以便直接检查呈现结果。
class Element {
  constructor(tag) {
    this.tag = tag;
    this.children = [];
    this.dataset = {};
    this.value = '';
  }
  setAttribute(key, value) { this[key] = String(value); }
  append(...nodes) {
    for (const node of nodes) this.children.push(...(node.tag === '#fragment' ? node.children : [node]));
  }
  replaceChildren(...nodes) {
    this.children = [];
    this.append(...nodes);
    if (this.tag === 'select') this.value = this.children[0]?.value ?? '';
  }
  add(option) { this.append(option); }
  get lastChild() { return this.children.at(-1); }
  querySelector(tag) { return this.children.find(el => el.tag === tag); }
  focus() { this.focused = true; }
  showModal() { this.open = true; }
  close() { this.open = false; }
}

function mount({denyCopy = false, data = fixture} = {}) {
  const ui = Object.fromEntries(Array.from(html.matchAll(/<(\w+)\b[^>]*\bid="([^"]+)"/g),
    ([, tag, id]) => [id, new Element(tag)]));
  ui.source.textContent = JSON.stringify(data);
  ui.empty.append(new Element('button'));
  const clipboard = {writes:[], async writeText(text) {
    if (denyCopy) throw new Error('模拟拒绝复制');
    this.writes.push(text);
  }};
  script.runInNewContext({
    document:{getElementById:id => ui[id], createElement:tag => new Element(tag),
      createDocumentFragment:() => new Element('#fragment')},
    window:{scrollTo(){}, getSelection:() => ({selectAllChildren:el => { ui.selection = el; }})},
    Option:class {constructor(text, value) { Object.assign(this, {text, value}); }},
    navigator:{clipboard},
  });
  const cards = () => ui.list.children.filter(el => el.tag === 'article');
  const routes = () => cards().map(el => el.querySelector('p').textContent.replace(/\s+/g, ''));
  const group = name => ui.groups.children.find(el => el.dataset.group === name);
  const query = text => { ui.query.value = text; ui.query.oninput(); };
  const change = (id, value) => {
    const target = ui[id];
    assert.ok(target.children.some(option => option.value === value), `未列出选项 ${value}`);
    target.value = value;
    target.onchange({target});
  };
  const ask = () => cards()[0].querySelector('div').querySelector('button').onclick();
  return {ui, clipboard, routes, group, query, change, ask};
}

test('默认列出功能区，统计两类索引与日期', () => {
  const {ui, routes} = mount();
  assert.equal(ui.pages['aria-pressed'], 'true');
  assert.equal(ui.date.textContent, fixture.date);
  assert.equal(ui.nPages.textContent, fixture.pages.length);
  assert.equal(ui.nTopics.textContent, fixture.topics.length);
  assert.deepEqual(routes(), ['首页→A类','首页→模考','报告→详情','报告→模块']);
});

test('多词交集与路径分隔符搜索，无筛选时切换到有结果的索引', () => {
  const {ui, query, routes} = mount();
  for (const phrase of ['逻辑填空 搭配','逻填 搭配','搭配　言语','言语 > 逻辑填空 › 搭配对象']) {
    query(phrase);
    assert.equal(ui.topics['aria-pressed'], 'true');
    assert.deepEqual(routes(), ['言语›逻辑填空›搭配对象']);
  }
  query('文字/数字');
  assert.deepEqual(routes(), ['判断›文字/数字']);
  query('首页→ａ类');
  assert.equal(ui.pages['aria-pressed'], 'true');
  assert.deepEqual(routes(), ['首页→A类']);
});

test('证据、区域和关键词联合筛选，侧栏与下拉选项同步', () => {
  const {ui, change, group, query, routes} = mount();
  change('filter', '直连');
  query('检查');
  assert.equal(group('报告').lastChild.textContent, 1);
  group('首页').onclick();
  assert.equal(ui.groupSelect.value, '首页');
  assert.deepEqual(routes(), ['首页→A类']);
  change('groupSelect', '报告');
  assert.equal(group('报告')['aria-pressed'], 'true');
  assert.deepEqual(routes(), ['报告→模块']);
  query('');
  change('filter', '留存');
  assert.deepEqual(routes(), ['报告→详情']);
});

test('模块、分支、全部和末级各自计数，同名题型保留上级', () => {
  const {ui, query, change, routes} = mount();
  ui.topics.onclick();
  for (const [type, count] of [['模块',2],['分支',1],['全部',2],['末级',4]]) {
    change('filter', type);
    assert.equal(routes().length, count);
  }
  query('特殊问法');
  assert.deepEqual(routes(), ['言语›特殊问法','判断›特殊问法']);
  change('groupSelect', '判断');
  assert.deepEqual(routes(), ['判断›特殊问法']);
});

test('有筛选时不自动跳页，空结果与顶部清空按钮都能恢复', () => {
  const {ui, query, group, routes, change} = mount();
  for (const button of [ui.empty.querySelector('button'), ui.reset]) {
    group('首页').onclick();
    change('filter', '入口');
    query('逻辑填空');
    assert.equal(ui.pages['aria-pressed'], 'true');
    assert.equal(ui.empty.hidden, false);
    assert.equal(ui.list.hidden, true);
    button.onclick();
    assert.deepEqual([ui.query.value, ui.groupSelect.value, ui.filter.value], ['', '', '']);
    assert.equal(ui.query.focused, true);
    assert.equal(ui.empty.hidden, true);
    assert.equal(routes().length, fixture.pages.length);
  }
});

test('功能问法区分同名区域，显示边界并只在主动复制时写入模拟剪贴板', async () => {
  const {ui, query, ask, clipboard} = mount();
  query('报告 分类');
  ask();
  assert.equal(ui.dialog.open, true);
  assert.match(ui.phrase.textContent, /内置浏览器.*报告.*分类.*只查看.*不提交.*不要操作桌面鼠标/);
  assert.deepEqual(clipboard.writes, []);
  await ui.copy.onclick();
  assert.deepEqual(clipboard.writes, [ui.phrase.textContent]);
  assert.match(ui.status.textContent, /已复制/);
  ui.close.onclick();
  assert.equal(ui.dialog.open, false);
});

test('题型问法保留完整路径，复制权限受限时提示手动复制', async () => {
  const {ui, query, ask, clipboard} = mount({denyCopy:true});
  query('搭配');
  ask();
  assert.match(ui.phrase.textContent, /言语.*逻辑填空.*搭配对象.*不要开始练习.*不要操作桌面鼠标/);
  await ui.copy.onclick();
  assert.equal(ui.selection, ui.phrase);
  assert.match(ui.status.textContent, /手动复制/);
  assert.deepEqual(clipboard.writes, []);
});

if (process.env.FENBI_TEST_MAP) test('生成后的完整索引可定位安徽模拟卷、简称和同名题型', () => {
  const output = readFileSync(process.env.FENBI_TEST_MAP,'utf8');
  const normalize = text => text.replace(/\r\n/g,'\n');
  const payload = output.match(/<script id="source" type="application\/json">(.*?)<\/script>/)[1];
  assert.equal(normalize(output.replace(payload,'__FENBI_MAP_DATA__')),normalize(html));
  const {ui, query, change, routes, ask} = mount({data:JSON.parse(payload)});
  assert.equal(ui.nTopics.textContent,302);
  query('安徽模拟卷');
  assert.ok(routes().some(r=>r.includes('第一栏省考模拟题→第二栏安徽')));
  ui.topics.onclick();
  query('逻填 搭配');
  assert.deepEqual(routes(),['言语理解与表达›逻辑填空›词的辨析›词的辨析-搭配对象']);
  ask();
  assert.match(ui.phrase.textContent,/搭配对象/);
  ui.close.onclick();
  query('特殊问法');
  assert.equal(routes().length,2);
  change('groupSelect','判断推理');
  assert.deepEqual(routes(),['判断推理›定义判断›多定义›特殊问法']);
});
