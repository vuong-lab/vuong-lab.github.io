from pathlib import Path
import sys, xml.etree.ElementTree as ET
root=Path('dist')
tag='<link rel="alternate" type="application/atom+xml" title="Vuong Lab" href="/feed.xml">'
if '--verify' not in sys.argv:
    for page in root.rglob('index.html'):
        html=page.read_text()
        if tag not in html:
            page.write_text(html.replace('</head>',tag+'</head>',1))
else:
    ns='{http://www.w3.org/2005/Atom}'
    feed=ET.parse(root/'feed.xml').getroot()
    entries=feed.findall(ns+'entry')
    assert feed.tag==ns+'feed' and len(entries)==10
    assert len({e.findtext(ns+'id') for e in entries})==10
    html=(root/'events/index.html').read_text()
    for e in entries:
        url=e.find(ns+'link').attrib['href']
        assert url.startswith('https://vuong.science/events/#news-') and ('id="'+url.split('#')[1]+'"') in html,url
    pages=list(root.rglob('index.html'))
    assert pages and all(p.read_text().split('</head>')[0].count(tag)==1 for p in pages)
    print(len(entries),'Atom entries verified;',len(pages),'pages advertise the feed')
