"""Synchronize embedded resources from the loose dependency files."""
from pathlib import Path
import base64
import json

root = Path(__file__).resolve().parents[1] / 'site' / 'dependencies'
allowed = {'.xml', '.layout', '.ttf', '.otf', '.woff', '.woff2'}
files = {p.relative_to(root).as_posix(): base64.b64encode(p.read_bytes()).decode('ascii')
         for p in sorted(root.rglob('*')) if p.is_file() and p.suffix.lower() in allowed}
(root / 'bundled-resources.js').write_text('window.KENSHI_BUNDLED_FILES=' + json.dumps(files, ensure_ascii=True) + ';\n', encoding='utf-8')
print(f'Embedded {len(files)} layout/font/XML files. Texture atlas remains a separate PNG.')
