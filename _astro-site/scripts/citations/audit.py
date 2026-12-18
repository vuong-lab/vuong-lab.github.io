import json, os, yaml
from pathlib import Path
from urllib.request import urlopen
from collections import Counter

def doi(value):
    return (value or '').strip().lower().removeprefix('doi:').removeprefix('https://doi.org/')

local = yaml.safe_load(Path('src/data/citations.yaml').read_text())
known = Counter(doi(p['id']) for p in local)
if not all(d.startswith('10.') for d in known):
    raise ValueError('Review non-DOI local identifiers')
profile = Path('src/content/members/helen-vuong.md').read_text().split('---', 2)[1]
orcid = yaml.safe_load(profile)['links']['orcid']
if orcid != '0000-0001-7837-8239':
    raise ValueError('Check researcher identity')
works = []
for page in range(1, 101):
    url = f'https://api.openalex.org/works?filter=authorships.author.orcid:{orcid}&per_page=100&page={page}&select=id,doi,title,type,publication_date,authorships'
    with urlopen(url, timeout=30) as response:
        data = json.load(response)
    works.extend(data['results'])
    if len(works) >= data['meta']['count']:
        break
if not works or len({w['id'] for w in works}) != data['meta']['count']:
    raise ValueError('Incomplete or empty OpenAlex results')
remote = Counter(doi(w['doi']) for w in works if w['doi'])
report = {'matched': sorted(known.keys() & remote.keys()), 'local_only_keep': sorted(known.keys() - remote.keys()), 'local_duplicates': [d for d in known if known[d]>1], 'remote_duplicates': [d for d in remote if remote[d]>1], 'review': [w for w in works if doi(w['doi']) not in known]}
Path('audit.json').write_text(json.dumps(report, indent=2))
with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as out:
    for label, rows in report.items():
        print(f'- {label}: {len(rows)}', file=out)
