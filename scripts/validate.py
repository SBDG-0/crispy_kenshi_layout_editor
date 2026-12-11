"""Static deployment checks; no browser, network or extra packages required."""
from pathlib import Path
from html.parser import HTMLParser
import base64
import json
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
site = root / 'site'
deps = site / 'dependencies'

class HTMLCheck(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            assert attrs['id'] not in self.ids, 'Duplicate ID: ' + attrs['id']
            self.ids.add(attrs['id'])
        for key in ('src', 'href'):
            if key in attrs:
                self.refs.append(attrs[key])

assert (site / 'index.html').is_file(), 'Missing entry point'
index = (site / 'index.html').read_text(encoding='utf-8')
target = re.search(r'url=([^";]+)', index).group(1)
assert (site / target).is_file(), 'Broken editor redirect'
assert target in index.split('href="', 1)[1], 'Redirect and fallback link differ'
for html in site.glob('*.html'):
    check = HTMLCheck()
    check.feed(html.read_text(encoding='utf-8'))
    for ref in check.refs:
        if ref.startswith(('#', 'https:', 'http:', 'data:')):
            continue
        assert not ref.startswith('/'), 'Root-absolute path breaks project Pages: ' + ref
        assert (html.parent / ref.split('#')[0].split('?')[0]).is_file(), 'Missing asset: ' + ref

bundle = (deps / 'bundled-resources.js').read_text(encoding='utf-8').strip()
prefix = 'window.KENSHI_BUNDLED_FILES='
assert bundle.startswith(prefix)
embedded = json.loads(bundle[len(prefix):].rstrip(';'))
for name, data in embedded.items():
    asset = deps / name
    assert asset.resolve().is_relative_to(deps.resolve()), 'Unsafe embedded asset path'
    assert asset.is_file(), 'Missing loose asset: ' + name
    assert base64.b64decode(data) == asset.read_bytes(), 'Embedded/loose mismatch: ' + name
for asset in deps.rglob('*'):
    if asset.suffix.lower() in {'.xml', '.layout'}:
        ET.fromstring(asset.read_bytes())
assert (deps / 'gfx/Kenshi_UI.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
for doc in root.glob('*.md'):
    text = doc.read_text(encoding='utf-8')
    for ref in re.findall(r'\]\(([^)]+)\)', text):
        if '://' not in ref and not ref.startswith('#'):
            assert (doc.parent / ref.split('#')[0]).exists(), 'Broken documentation link: ' + ref
print(f'Static site validation passed: {target}, {len(embedded)} embedded resources, XML, atlas and documentation links.')
