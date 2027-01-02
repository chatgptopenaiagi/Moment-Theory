"""Check internal links, SVG syntax, measured bar lengths and localized tables."""
import json
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/chatgptopenaiagi/Moment-Theory/blob/main/'
SITE = 'https://chatgptopenaiagi.github.io/Moment-Theory/'
scores = json.loads((ROOT/'v13/scores.json').read_text())['arms']


def check(src, link):
    branch = REPO.removesuffix('main/') + 'research/v15-recovery/'
    if link.startswith(branch):
        dst = ROOT/link[len(branch):]
    elif link.startswith(REPO):
        dst = ROOT/link[len(REPO):]
    elif link.startswith(SITE):
        dst = ROOT/'docs'/urlsplit(link[len(SITE):]).path
    elif urlsplit(link).scheme or link.startswith('#'):
        return
    else:
        dst = src.parent/unquote(urlsplit(link).path)
    assert dst.exists(), (src, link)


class Page(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href','src'):
                check(source, value)
                if value.startswith('#'):
                    assert 'id="'+value[1:]+'"' in body


for source in ROOT.rglob('*.md'):
    for link in re.findall(r'\]\(([^) ]+)\)',source.read_text()):
        check(source, link)
for source in (ROOT/'docs').glob('*.html'):
    body = source.read_text()
    Page().feed(body)
    for arm, row in scores.items():
        assert re.search('<td>'+arm+r' · [^<]*</td><td>'+str(row['correct'])+'</td>',body)
for source in (ROOT/'docs/assets').glob('*.svg'):
    tree = ET.parse(source)
    if source.name.startswith('pilot-'):
        bars = tree.findall(".//{*}rect[@height='20']")
        assert [int(x.get('width')) for x in bars] == [5*scores[a]['correct'] for a in 'ABCDEFGH']
print('Portal checks OK')
measures=json.loads((ROOT/'v14/summary.json').read_text())['totals']
for lang in ('en','ro','de'):
    chart=ET.parse(ROOT/f'docs/assets/budget-{lang}.svg')
    bars=chart.findall(".//{*}rect[@height='14']")
    assert [float(b.get('width'))*2 for b in bars]==[
        measures[m][a]['correct'] for a in 'ABCDEFGHI' for m in ('forced','time')]
