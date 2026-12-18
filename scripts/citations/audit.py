import json, os, yaml, time, math
from pathlib import Path
from urllib.request import urlopen
from urllib.error import HTTPError
from collections import Counter

def fetch(url):
    for attempt in range(4):
        try:
            with urlopen(url, timeout=30) as response:
                return json.load(response)
        except HTTPError as error:
            if error.code != 429:
                raise
            with error:
                hint = error.headers.get('Retry-After')
                try:
                    body = json.load(error)
                except ValueError:
                    body = {}
            reason = body.get('reason') if isinstance(body, dict) else None
            if reason == 'daily_budget':
                raise RuntimeError(f'OpenAlex daily quota exhausted. Retry after reset (seconds: {hint or "unknown"}). Audit incomplete.') from error
            delay = 2 ** (attempt + 1)
            if hint is not None:
                try:
                    delay = max(delay, math.ceil(float(hint)))
                except (ValueError, OverflowError):
                    raise RuntimeError(f'OpenAlex rate limited. Retry-After: {hint}. Audit incomplete.') from error
            if attempt == 3 or delay > 60:
                raise RuntimeError(f'OpenAlex rate limited after {attempt+1} requests. Retry-After: {hint or "unspecified"}. Audit incomplete.') from error
            print(f'OpenAlex 429: retry {attempt+1}/3 in {delay}s', flush=True)
            time.sleep(delay)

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
    data = fetch(url)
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
