from pathlib import Path
from html.parser import HTMLParser
from collections import defaultdict
import hashlib,json,os,re
root=Path('dist');repo=Path('..');base='https://vuong.science/'
class Head(HTMLParser):
 def __init__(self,f):
  super().__init__();self.meta={};self.feed(f.read_text().split('</head>')[0]);self.close()
 def handle_starttag(self,t,attrs):
  a=dict(attrs)
  if t=='meta':self.meta[a.get('property') or a.get('name')]=a.get('content','')
  if t=='link' and a.get('rel')=='canonical':self.meta['canonical']=a['href']
def check(ok,msg):
 if not ok:raise ValueError(str(msg))
check((root/'robots.txt').read_text().splitlines()==['User-agent: *','Allow: /','Sitemap: '+base+'sitemap.xml'],'robots.txt')
check(Head(root/'404.html').meta.get('robots')=='noindex','404 indexing')
check((root/'lab-preview.jpeg').stat().st_size>0,'preview')
seen={};profiles=0
for f in root.rglob('index.html'):
 if f!=root/'index.html' and f.parent.parent not in (root,root/'members'):continue
 html=f.read_text();m=Head(f).meta
 url=base+f.relative_to(root).as_posix().removesuffix('index.html')
 for k,v in [('title',re.search('<title>(.*?)</title>',html,re.S)[1]),('description',m['description']),('canonical',m['canonical'])]:
  key=k,' '.join(v.split()).casefold();check(key not in seen,(k,seen.get(key),f));seen[key]=f
 check(m['og:image']==base+'lab-preview.jpeg' and m['og:image:alt'].strip() and m['twitter:card']=='summary_large_image',f)
 if url==base or f.parent.parent==root/'members':
  data=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',html,re.S)[1]);check(data['url']==url and data['name'] and data['@context']=='https://schema.org',f)
  if url==base:check(data['@type']=='ResearchOrganization' and data['name']=='Vuong Lab' and data['parentOrganization']['name']=='University of Minnesota',f)
  else:
   profiles+=1;check(data['@type']=='Person' and data['description']==m['description'],f)
   if 'Former member' in data['description']:check('affiliation' not in data,f)
check(profiles>0,'No profiles checked')
files=[f for f in root.rglob('*') if f.is_file()];copies=defaultdict(list)
def digest(f):return hashlib.sha256(f.read_bytes()).digest()
for f in files:
 if f.suffix.lower() in ('.jpg','.jpeg','.png','.webp','.svg','.avif','.jfif'):copies[digest(f)].append(f.relative_to(root).as_posix())
sources={str(f):f.read_text(errors='replace') for d in ['_posts','_members','_data','_pages','_includes','_layouts','_astro-site/src'] for f in (repo/d).rglob('*') if f.is_file() and f.suffix in ('.md','.yaml','.yml','.html','.astro','.ts','.css')}
sources['config']=(repo/'_config.yaml').read_text()
size=sum(f.stat().st_size for f in files)/2**20
lines=[f'SEO checked: {profiles} profiles. Build: {size:.2f} MiB ({size-14.5:+.2f} vs 14.50; includes any test fixture)','Source | bytes | original path in build | literal references | identical outputs | possible WebP outputs | review']
for f in sorted((repo/'images').rglob('*')):
 if not f.is_file():continue
 path=f.relative_to(repo).as_posix();refs=[s for s,t in sources.items() if path in t];web=[x.name for x in files if x.suffix=='.webp' and x.name.startswith(f.stem+'.')]
 lines.append(' | '.join(map(str,[path,f.stat().st_size,(root/path).is_file(),refs,copies.get(digest(f),[]),web,'check compatibility' if refs else 'check dynamic use'])))
lines.extend('Identical outputs: '+str(v) for v in copies.values() if len(v)>1)
report='\n'.join(lines);print(report)
if os.getenv('GITHUB_STEP_SUMMARY'):
 with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:print('### Historical image inventory\n```text\n'+report+'\n```',file=out)
