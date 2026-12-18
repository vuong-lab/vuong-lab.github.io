import json, re, yaml, subprocess, sys
from pathlib import Path
from collections import Counter

def key(s):
    return ''.join(c for c in s.casefold() if c.isalnum())

def doi(s):
    return (s or '').strip().lower().removeprefix('doi:').removeprefix('https://doi.org/')

def load(p):
    return yaml.safe_load(Path(p).read_text())

file = Path('src/data/citations.yaml')
old = load(file)
seen = {doi(p['id']) for p in old + load('src/data/sources.yaml')}
seen.update(map(doi, Path('scripts/citations/exclusions.txt').read_text().splitlines()))
titles = {key(p['title']) for p in old}
audit = json.loads(Path('audit.json').read_text())
counts = Counter(key(w['title'] or '') for w in audit['review'])
new = set()
for w in audit['review']:
    d, t = doi(w['doi']), key(w['title'] or '')
    if d in seen or d in audit['remote_duplicates'] or not re.fullmatch(r'10[.][0-9]{4,9}/[a-z0-9._;()/-]+', d):
        continue
    if not t or t in titles or counts[t] != 1 or w['type'] not in ('article','review','book-chapter'):
        continue
    if any(a['author']['id']=='https://openalex.org/A5008811306' and a['author']['orcid']=='https://orcid.org/0000-0001-7837-8239' for a in w['authorships']):
        new.add(d)
print('Eligible:', sorted(new))
if new:
    with open('src/data/sources.yaml','a') as f:
        f.write('\n'+yaml.safe_dump([{'id':'doi:'+d} for d in sorted(new)]))
    subprocess.run([sys.executable,'scripts/citations/cite.py'],check=True)
    rows = load(file)
    added = [p for p in rows if doi(p['id']) in new]
    if Counter(doi(p['id']) for p in added) != Counter(new):
        raise ValueError('Incomplete resolution')
    for p in added:
        t = key(p['title'])
        if not t or t in titles or not all(p.get(k) for k in ['date','authors','link','publisher']):
            raise ValueError('Review duplicate or incomplete metadata')
        titles.add(t)
    file.write_text('# DO NOT EDIT, GENERATED AUTOMATICALLY\n'+yaml.safe_dump(added+old,sort_keys=False,allow_unicode=True))
    Path('eligible.txt').write_text('Review authorship and versions before merging. To exclude, add the DOI to scripts/citations/exclusions.txt on main.\n\n'+'\n'.join('- https://doi.org/'+d for d in sorted(new)))
