from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
import sys,csv
rows={}
class Links(HTMLParser):
 def handle_starttag(self,t,a):
  u=dict(a).get('href') or ''
  if t!='a':return
  p=urlsplit(u)
  if p.scheme not in ('https','http','mailto','tel') or p.hostname=='vuong.science':return
  if p.hostname=='docs.google.com' or p.username or 'token=' in u.lower():u='[manual review: '+str(p.hostname)+']'
  rows.setdefault((p.hostname or p.scheme,u),set()).add(str(f.relative_to('dist')))
for f in Path('dist').rglob('*.html'):Links().feed(f.read_text())
w=csv.writer(sys.stdout);w.writerow(['Domain or type','Destination','Pages'])
for (host,u),pages in sorted(rows.items()):w.writerow([host,u,'; '.join(sorted(pages))])
