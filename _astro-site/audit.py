from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import json,xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent/'dist'
base='https://vuong.science/'
errors=[]; external=set(); pages={}; expected=set(); albums=[]
class Page(HTMLParser):
 def __init__(self,f):
  super().__init__(); self.ids=set(); self.refs=[]; self.images=set(); self.meta={}; self.title=''; self.in_title=False
  self.path=f.relative_to(root).as_posix(); self.url=base+self.path.removesuffix('index.html'); self.feed(f.read_text()); self.close()
 def fail(self,s): errors.append(self.path+': '+s)
 def handle_data(self,s):
  if self.in_title:self.title+=s
 def handle_endtag(self,t):
  if t=='title':self.in_title=False
 def handle_starttag(self,t,attrs):
  a={k:v or '' for k,v in attrs}
  if t=='title':self.in_title=True
  if 'id' in a:self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a:self.refs.append(a[k])
  if t=='img':
   if 'alt' not in a:self.fail('Missing alt: '+a.get('src',''))
   if a.get('src'):self.images.add(a['src'])
  if t=='meta':self.meta[a.get('property') or a.get('name')]=a.get('content','')
  if a.get('rel')=='canonical':self.meta['canonical']=a.get('href')
  if 'data-album' in a:
   try:
    items=json.loads(a['data-album'])
    if not isinstance(items,list) or not items:raise ValueError
    albums.append(len(items))
    for i,item in enumerate(items):
     self.refs.append(item['src'])
     if not i:self.refs.append(item['preview'])
     if len(items)>1:self.refs.append(item['thumb'])
   except (ValueError,TypeError,KeyError):self.fail('Incomplete album: '+a.get('data-title',''))
pages={f:Page(f) for f in root.rglob('*.html')}
for name in ('404.html','index.html','events/index.html','team/index.html','robots.txt'):
 if not (root/name).is_file():errors.append('Missing '+name)
if (root/'resources/index.html').exists():errors.append('Resources still built')
for p in pages.values():
 if not p.title.strip():p.fail('Missing title')
 if p.path!='404.html':
  expected.add(p.url)
  for k in ('description','og:title','og:description','og:image','twitter:card'):
   if not p.meta.get(k,'').strip():p.fail('Missing '+k)
  for k in ('canonical','og:url'):
   if p.meta.get(k)!=p.url:p.fail('Incorrect '+k)
  if p.meta.get('og:image'):p.refs.append(p.meta['og:image'])
 if not any(str(x).startswith('https://docs.google.com/document/d/1vGHidvKzlZeO-mruKlXK0M8EJ84HmnNdSfRjMWIJcwM/') for x in p.refs):p.fail('Missing onboarding')
 files=set()
 for ref in p.refs:
  if not isinstance(ref,str) or not ref.strip():p.fail('Empty reference');continue
  u=urlsplit(urljoin(p.url,ref))
  if u.netloc!='vuong.science':external.add(ref);continue
  f=root/unquote(u.path).lstrip('/')
  if f.is_dir():f=f/'index.html'
  if not f.is_file() or (u.fragment and f in pages and unquote(u.fragment) not in pages[f].ids):p.fail(ref)
  elif ref in p.images:files.add(f)
 if files:print(p.path,len(files),'images, %.2f MiB'%(sum(f.stat().st_size for f in files)/2**20))
urls={n.text for n in ET.parse(root/'sitemap.xml').iterfind('.//{*}loc')}
for x in urls^expected:errors.append('Sitemap mismatch: '+str(x))
if not albums:errors.append('No gallery entries')
assets=[f for f in root.rglob('*') if f.is_file()]
for f in assets:
 if f.suffix.lower() in ('.jpg','.jpeg','.png','.webp','.avif') and f.stat().st_size>2**20:print('Size review:',f.name)
print('Build %.2f MiB'%(sum(f.stat().st_size for f in assets)/2**20),len(list(root.glob('members/*/index.html'))),'profiles;',len(albums),'albums;',sum(albums),'photos')
for e in errors:print(e)
print(len(pages),'pages;',len(urls),'sitemap URLs;',len(external),'nonlocal links skipped;',len(errors),'issues')
raise SystemExit(bool(errors))
