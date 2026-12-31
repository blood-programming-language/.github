"""Validate the local catalog and cross-reference organization indexes."""
import json,re
from pathlib import Path
P=Path(__file__).parent
rows=json.loads((P/'repositories.json').read_text())
assert len(rows)==17 and len({r['name'] for r in rows})==17
for row in rows:
 n=row['name']
 assert re.fullmatch(r'[a-z0-9.-]+',n) and row['status'] in {'experimental','released','planned'}
 assert row['description'] and row['limits'] and len(row['topics'])<=20
 for file in ['profile/README.md','llms.txt','llms-full.txt']:
  assert n in (P/file).read_text(), (n,file)
print('17 unique catalog entries cross-referenced in three organization indexes')
