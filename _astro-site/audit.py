from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent/'dist'
base='https://vuong.science/'
class Page(HTMLParser):
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a: self.ids.add(a['id'])
  for k in ('href','src'):
   if k in a: self.refs.append(a[k] or '')
  if a.get('property')=='og:image': self.refs.append(a.get('content',''))
pages={}; errors=[]; external=set()
for f in root.rglob('*.html'):
 p=Page(); p.ids=set(); p.refs=[]; p.feed(f.read_text()); pages[f]=p
if not (root/'404.html').is_file(): errors.append('Missing 404')
if (root/'resources/index.html').exists(): errors.append('Resources still built')
urls={n.text for n in ET.parse(root/'sitemap.xml').iterfind('.//{*}loc')}
expected=set()
for f,p in pages.items():
 path=f.relative_to(root).as_posix(); url=base+path.removesuffix('index.html')
 if path!='404.html': expected.add(url)
 if not any(x.startswith('https://docs.google.com/document/d/1vGHidvKzlZeO-mruKlXK0M8EJ84HmnNdSfRjMWIJcwM/') for x in p.refs): errors.append(path+': missing onboarding')
 for ref in p.refs:
  u=urlsplit(urljoin(url,ref))
  if u.netloc!='vuong.science': external.add(ref); continue
  target=root/unquote(u.path).lstrip('/')
  if target.is_dir(): target=target/'index.html'
  if not ref or not target.is_file() or (u.fragment and target in pages and unquote(u.fragment) not in pages[target].ids): errors.append(path+': '+ref)
for x in urls^expected: errors.append('Sitemap mismatch: '+str(x))
for e in errors: print(e)
print(len(pages),'pages;',len(urls),'sitemap URLs;',len(external),'nonlocal links skipped;',len(errors),'issues')
raise SystemExit(bool(errors))
