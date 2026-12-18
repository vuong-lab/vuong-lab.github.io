from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urljoin,urlsplit,unquote
import hashlib,json,sys
base,new=map(Path,sys.argv[1:])
errors=[]
class Page(HTMLParser):
 def __init__(self,path):
  super().__init__();self.ids=set();self.links=[];self.text=[];self.skip=0;self.feed(path.read_text());self.close()
 def handle_starttag(self,t,a):
  d=dict(a)
  if t in ('style','script'):self.skip+=1
  if d.get('id'):self.ids.add(d['id'])
  for k in ('href','src','poster'):
   if d.get(k):self.links.append(d[k])
 def handle_endtag(self,t):
  if t in ('style','script'):self.skip-=1
 def handle_data(self,s):
  if not self.skip:self.text.extend(s.split())
paths=json.loads(Path(__file__).with_name('baseline.json').read_text())
pages={f.relative_to(new).as_posix():Page(f) for f in new.rglob('*.html')}
for name,digest in paths.items():
 f=new/name
 if not f.is_file() or not f.stat().st_size:errors.append('Missing '+name);continue
 if name.endswith('.html'):
  old=Page(base/name);current=pages[name]
  if old.text!=current.text:errors.append('Text changed '+name)
  if name.startswith(('members/','news/')) and not name.endswith('/index.html') and old.links!=current.links:errors.append('Redirect link changed '+name)
 elif digest and hashlib.sha256(f.read_bytes()).hexdigest()!=digest:errors.append('Asset changed '+name)
for name,page in pages.items():
 for link in page.links:
  u=urlsplit(urljoin('https://vuong.science/'+name,link))
  if u.hostname!='vuong.science':continue
  dest=unquote(u.path).lstrip('/')
  if (new/dest).is_dir():dest=(Path(dest)/'index.html').as_posix()
  if not (new/dest).is_file() or (u.fragment and dest in pages and unquote(u.fragment) not in pages[dest].ids):errors.append(name+' -> '+link)
for i in range(1,4):
 if '/project-%d.webp'%i not in pages['research/index.html'].links:errors.append('Research image '+str(i))
if errors:sys.exit('\n'.join(errors))
print('Baseline pages, visible text, protected assets and local references passed')
