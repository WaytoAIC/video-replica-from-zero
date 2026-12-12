"""把 course/ 里的各章 Markdown 生成离线阅读页 course/index.html。

改了任何一章以后跑一次：

    python3 scripts/build_course.py

同时会把 08-接口说明.md 复制一份到 course/素材/接口说明.md（带 BOM：Windows 自带的
PowerShell 5.1 靠它认出 UTF-8，不带就读成乱码）。只用 Python 标准库。
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COURSE = ROOT / 'course'

# 导航栏上的短名字；没列出来的用标题冒号前面那段（例如「阶段 5」）
SHORT = {'00': '开始前', '08': '接口说明', '09': '卡住了怎么办', '10': '做完对一遍'}
API_DOC = '08-接口说明.md'


def to_html(text):
    """够用的 Markdown：标题、段落、列表、表格、代码块、粗体、行内代码、链接。"""
    def inline(t):
        t = html.escape(t, quote=False)
        parts = re.split(r'(`[^`]+`)', t)

        def link(m):
            attr = '' if m[2].startswith('http') else ' download'
            return f'<a href="{m[2]}"{attr}>{m[1]}</a>'

        return ''.join(f'<code>{x[1:-1]}</code>' if x.startswith('`') and len(x) > 2 else
                       re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', x))
                       for x in parts)

    out = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith('```'):
            j = i + 1
            while j < len(lines) and not lines[j].startswith('```'):
                j += 1
            out.append('<pre>' + html.escape('\n'.join(lines[i + 1:j]), quote=False) + '</pre>')
            i = j + 1
            continue
        if line.startswith('|') and i + 1 < len(lines) and set(lines[i + 1]) <= set('|-: '):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                rows.append([inline(c.strip()) for c in lines[i].strip().strip('|').split('|')])
                i += 1
            out.append('<div class="scroll"><table><tr>' + ''.join(f'<th>{c}</th>' for c in rows[0]) + '</tr>'
                       + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows[2:])
                       + '</table></div>')
            continue
        mark = re.match(r'\s*([-*]|\d+[.)])\s+', line)
        if mark:
            tag = 'ul' if mark[1] in '-*' else 'ol'
            items = []
            while i < len(lines) and re.match(r'\s*([-*]|\d+[.)])\s+(.*)', lines[i]):
                items.append(inline(re.match(r'\s*([-*]|\d+[.)])\s+(.*)', lines[i])[2]))
                i += 1
            out.append(f'<{tag}>' + ''.join(f'<li>{x}</li>' for x in items) + f'</{tag}>')
            continue
        head = re.match(r'(#{2,4})\s+(.*)', line)
        if head:
            out.append(f'<h{len(head[1])}>{inline(head[2])}</h{len(head[1])}>')
        elif line.startswith('>'):
            out.append(f'<p class="note">{inline(line.lstrip("> "))}</p>')
        elif line.strip():
            out.append(f'<p>{inline(line)}</p>')
        i += 1
    return '\n'.join(out)


TEMPLATE = '''<!doctype html><html lang="zh-CN" data-page="course"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>复刻工作台 · 从零搭建教程</title><style>
__STYLE__
.actions{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 8px}.actions label{display:flex;gap:8px;align-items:center;font-size:15px}
#status{min-height:24px;margin:0;color:var(--good);font-size:14px}#body p{margin:0 0 12px;max-width:50em}#body ul,#body ol{margin:6px 0 16px;padding-left:1.4em;max-width:50em}#body li{margin:6px 0}
#body pre{white-space:pre-wrap;overflow-wrap:anywhere;font:15px/1.8 var(--font-body);margin:14px 0 20px;background:var(--panel);padding:18px 20px;border-radius:12px;border:1px solid var(--line)}
#body .say{position:relative;margin:14px 0 20px}#body .say pre{margin:0;padding-top:58px}#body .say button{position:absolute;top:12px;left:16px}#body h2:first-child{margin-top:28px}.note{color:var(--muted);font-size:15px}
</style></head><body><nav class="sub" aria-label="教程阶段"><div id="nav"></div></nav>
<main><h1 id="title"></h1><p class="lead">用自己的 Codex，从空文件夹搭出一个能拆片、能生成、能挑废片、能导出的复刻工作台。一次做一个阶段，看到结果再往下走。</p>
<div class="actions"><button id="download">下载本节 Markdown</button><button id="next">下一节 →</button></div><p id="status" role="status"></p>
<div id="body"></div><div class="actions"><label><input type="checkbox" id="done">这一节做完了，「做对了」那几条我都亲手试过</label></div>
<footer>勾选进度只存在你的浏览器里。</footer></main>
<script id="pages" type="application/json">__PAGES__</script><script>
const pages=JSON.parse(document.getElementById('pages').textContent);let current=0,done={};try{done=JSON.parse(localStorage.getItem('video-replica-course-progress')||'{}')}catch(e){}
const $=id=>document.getElementById(id);
function render(){const p=pages[current];$('title').textContent=p.title;$('body').innerHTML=p.html;$('done').checked=!!done[current];$('status').textContent='';$('nav').replaceChildren();
pages.forEach((p,i)=>{const b=document.createElement('button');b.textContent=(done[i]?'✓ ':'')+p.short;b.title=p.title;b.className=i===current?'on':'';b.setAttribute('aria-current',String(i===current));b.onclick=()=>{current=i;render();window.scrollTo(0,0)};$('nav').append(b)});
$('body').querySelectorAll('pre').forEach(addCopy);$('next').disabled=current===pages.length-1}
function addCopy(pre){const box=document.createElement('div'),b=document.createElement('button');box.className='say';b.className='primary';b.textContent='复制这段';pre.replaceWith(box);box.append(b,pre);
b.onclick=async()=>{try{await navigator.clipboard.writeText(pre.textContent);b.textContent='已复制 ✓'}catch(e){const r=document.createRange();r.selectNodeContents(pre);const x=getSelection();x.removeAllRanges();x.addRange(r);b.textContent='已选中，按 Ctrl+C 或 Command+C'}setTimeout(()=>b.textContent='复制这段',2500)}}
$('download').onclick=()=>{const u=URL.createObjectURL(new Blob(['\\ufeff'+pages[current].body],{type:'text/markdown;charset=utf-8'})),a=document.createElement('a');a.href=u;a.download=pages[current].title+'.md';a.click();setTimeout(()=>URL.revokeObjectURL(u),1000)};
$('next').onclick=()=>{current++;render();window.scrollTo(0,0)};$('done').onchange=e=>{done[current]=e.target.checked;try{localStorage.setItem('video-replica-course-progress',JSON.stringify(done))}catch(e){}render()};render();
</script></body></html>'''


def build():
    api = (COURSE / API_DOC).read_text(encoding='utf-8')
    (COURSE / '素材' / '接口说明.md').write_text(api, encoding='utf-8-sig')
    pages = []
    for path in sorted(COURSE.glob('[0-9][0-9]-*.md')):
        content = path.read_text(encoding='utf-8')
        title = content.splitlines()[0].lstrip('# ')
        pages.append({'title': title, 'short': SHORT.get(path.name[:2]) or title.split('：')[0],
                      'html': to_html(content.split('\n', 1)[1]), 'body': content})
    style = (ROOT / 'scripts' / 'course.css').read_text(encoding='utf-8')
    page = TEMPLATE.replace('__STYLE__', style).replace(
        '__PAGES__', json.dumps(pages, ensure_ascii=False).replace('<', '\\u003c'))
    (COURSE / 'index.html').write_text(page, encoding='utf-8')
    return len(pages)


if __name__ == '__main__':
    print('生成了', build(), '节')
