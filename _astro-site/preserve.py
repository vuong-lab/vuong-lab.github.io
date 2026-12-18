from pathlib import Path
from urllib.parse import unquote
from html import unescape
import os,sys
root=Path(__file__).resolve().parent/'dist'
source=root.parent/"src/assets"/'images'
verify=sys.argv[1:]==['verify']
legacy='welcome.png sloan.png pewcc.png masonic.png midb.jfif peds.jpeg nichdSquare.jpg MoD.svg'.split()
reviewed='west.B5C_JMqq.jpg banner.CLjcuv7P.jpeg simpleLogo.BfUGI1Iz.png east.D-SG55vh.jpg logo.B8vxvgDj.jpeg'.split()
for d in (root,root/'_astro',root/'images'):
 if d.is_symlink() or d.resolve()!=d:raise ValueError(d)
if not verify:(root/'images').mkdir(exist_ok=True)
for name in legacy:
 src=source/name;dst=root/'images'/name
 if src.is_symlink() or dst.is_symlink():raise ValueError(name)
 data=src.read_bytes()
 if not data:raise ValueError(name)
 if not verify and not dst.exists():dst.write_bytes(data)
 if dst.read_bytes()!=data:raise ValueError('Historical image mismatch: '+name)
files=[];refs=[]
for f in root.rglob('*'):
 if f.is_symlink():raise ValueError(f)
 if not f.is_file():continue
 files.append(f)
 if f.suffix.lower() not in '.png .jpg .jpeg .jfif .webp .gif .avif .woff .woff2'.split():refs.append(unquote(unescape(f.read_text(errors='ignore'))).casefold())
text='\n'.join(refs);saved=0
for name in reviewed:
 f=root/'_astro'/name;stem,token,ext=name.split('.');src=source/(stem+'.'+ext)
 hit=any(s.casefold() in text for s in (name,token,src.name))
 if verify:
  if not f.exists() and (name.casefold() in text or token.casefold() in text):raise ValueError('Missing referenced image: '+name)
  continue
 if hit or not f.is_file() or not src.is_file() or src.is_symlink() or f.read_bytes()!=src.read_bytes():continue
 saved+=f.stat().st_size;f.unlink();print('Excluded generated copy:',name)
if not verify:print('Tier 1 savings:',saved,'bytes')
elif not (source/'events/browser-test').exists():
 size=sum(f.stat().st_size for f in files)/2**20;baseline=14.52;change=100*(size/baseline-1)
 level='warning' if change>10 else 'notice' if change>5 else None
 msg=('HIGH GROWTH: ' if change>25 else '')+f'Clean build {size:.2f} MiB ({change:+.1f}% vs {baseline} MiB); eight historical images verified.'
 print((f'::{level}::' if level else '')+msg)
 if os.getenv('GITHUB_STEP_SUMMARY'):
  with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as out:print('### Production size monitor\n'+msg,file=out)
