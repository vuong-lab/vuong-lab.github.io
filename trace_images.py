from pathlib import Path
from collections import Counter
from urllib.parse import unquote
from html import unescape
import os,re,sys
root=Path('dist');clean=Path(os.environ['RUNNER_TEMP'])/'clean-dist'
def files(d):return [f for f in d.rglob('*') if f.is_file()]
def size(fs):return sum(f.stat().st_size for f in fs)
def images(fs,d):return {f.relative_to(d).as_posix():f for f in fs if f.suffix.lower() in '.png .jpg .jpeg .jfif .gif .avif .svg .webp .ico'.split()}
def show(lines):
 text='\n'.join(lines);print(text)
 with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:print(text,file=out)
fs=files(root);imgs=images(fs,root);total=size(fs);unit=2**20
if sys.argv[1]=='fixture':
 old=files(clean);extra=sorted(imgs.keys()-images(old,clean).keys())
 show(['### Gallery test build (not production)',f'{total/unit:.2f} MiB; delta {(total-size(old))/unit:+.2f} MiB. Image paths only in this run (renames possible):','```',*extra,'```']);sys.exit(0)
texts=[]
for f in fs:
 ext=f.suffix.lower()
 if ext not in '.html .css .js .mjs .json .xml .svg .webmanifest .txt'.split():continue
 text=unquote(unescape(f.read_text(errors='replace')))
 if ext=='.html':
  for script in re.findall(r'<script\b[^>]*>.*?</script>',text,re.I|re.S):
   texts.append(('inline script',script,f));text=text.replace(script,'')
  for tag in re.findall(r'<meta\b[^>]*>',text,re.I):
   if 'og:image' in tag or 'twitter:image' in tag:texts.append(('social',tag,f));text=text.replace(tag,'')
 texts.append((ext,text,f))
sources=[]
for folder,label in [('_posts','announcement'),('_members','member'),('_data','data'),('_astro-site/src','Astro'),('_includes','template'),('_layouts','template'),('_pages','page')]:
 for f in (Path('..')/folder).rglob('*'):
  if f.is_file() and f.suffix in ['.md','.yaml','.yml','.astro','.ts','.css','.html']:sources.append((label,f.read_text(errors='replace')))
sources.append(('Jekyll config',Path('../_config.yaml').read_text()))
rows=[];unused=[];counts=Counter()
for path,f in imgs.items():
 refs=sorted({kind for kind,text,src in texts if src!=f and f.name in text})
 tags=set()
 if path.startswith('_astro/'):
  stem=f.name.split('.')[0]
  for original in Path('../images').rglob(stem+'.*'):
   key=original.relative_to('..').as_posix();tags.update(label for label,text in sources if key in text)
 if not refs:unused.append(f)
 status=', '.join(refs) or 'NO LITERAL HIT';counts[status]+=1
 rows.append((not refs,f.stat().st_size,f'{path} | {f.stat().st_size} | {status} | {sorted(tags)}'))
show(['### Clean production output',f'{total/unit:.2f} MiB ({total/unit-14.50:+.2f} vs 14.50); {len(imgs)} images; {len(unused)} without literal output references ({size(unused)/unit:.2f} MiB).','Review only: script hits do not prove display. Computed paths and external links may be missed. Source hints match stems, not verified mappings.','```',str(dict(counts)),'Path | bytes | generated references | source hints',*[r for _,_,r in sorted(rows,reverse=True)],'```'])
