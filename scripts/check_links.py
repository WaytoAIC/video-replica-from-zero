"""检查 README、各章 Markdown 和 course/index.html 里的相对链接都指向真实存在的文件。

    python3 scripts/check_links.py

外部链接（http/https）只列出来，不联网检查。有坏链接时退出码为 1。
"""
import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
MD_LINK = re.compile(r'!?\[[^\]]*\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
HTML_LINK = re.compile(r'(?:href|src)="([^"]+)"')


def targets(path):
    text = path.read_text(encoding='utf-8-sig')
    if path.suffix == '.html':
        # 阅读页把各章内容放在 <script id="pages"> 的 JSON 里，链接相对 course/ 解析
        found = HTML_LINK.findall(text)
        block = re.search(r'<script id="pages" type="application/json">(.*?)</script>', text, re.S)
        if block:
            for page in json.loads(block[1]):
                found += HTML_LINK.findall(page['html'])
        return found
    # 去掉代码块，代码块里的不是链接
    text = re.sub(r'```.*?```', '', text, flags=re.S)
    return MD_LINK.findall(text) + HTML_LINK.findall(text)


def main():
    files = [ROOT / 'README.md', ROOT / 'CHANGELOG.md', *sorted((ROOT / 'course').glob('*.md')),
             *sorted((ROOT / 'course' / '素材').glob('*.md')), ROOT / 'course' / 'index.html']
    bad, external, checked = [], set(), 0
    for f in files:
        for link in targets(f):
            if link.startswith(('http://', 'https://')):
                external.add(link)
                continue
            if link.startswith(('#', 'mailto:', 'data:', 'blob:')):
                continue
            checked += 1
            target = (f.parent / unquote(link.split('#')[0])).resolve()
            if not target.exists():
                bad.append(f'{f.relative_to(ROOT)} -> {link}')
    print(f'检查了 {len(files)} 个文件、{checked} 个相对链接')
    for e in sorted(external):
        print('  外部链接（未联网检查）:', e)
    for b in bad:
        print('  打不开:', b)
    print('全部能打开' if not bad else f'{len(bad)} 个链接打不开')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
