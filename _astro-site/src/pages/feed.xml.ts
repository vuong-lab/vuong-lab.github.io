import {readFileSync,readdirSync} from 'node:fs';
import {parse} from 'yaml';
export function GET(){
 const root='https://vuong.science/';
 const esc=(s:string)=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;');
 const items=readdirSync('./src/content/news').filter(f=>f.endsWith('.md')).sort().reverse().flatMap(f=>{
 const [,meta,...body]=readFileSync('./src/content/news/'+f,'utf8').split(/^---[ \t]*\r?$/m);
 const p=parse(meta); if(p?.category!=='news'||p.published===false||p.draft)return [];
 const name=f.slice(0,-3), day=name.slice(0,10), date=day+'T00:00:00Z';
 if(Date.parse(date)>Date.now())return [];
 const id=root+'news/'+day.replaceAll('-','/')+'/'+name.slice(11);
 const summary=body.join('---').replace(/<[^>]+>/g,'').replace(/\[([^\]]+)\]\([^)]+\)/g,'$1').trim();
 return [{date,xml:`<entry><id>${esc(id)}</id><title>${esc(String(p.title||day))}</title><updated>${date}</updated><published>${date}</published><link href="${root}events/#news-${encodeURIComponent(name)}"/><summary>${esc(summary)}</summary></entry>`}];
 }).slice(0,10);
 if(!items.length)throw Error('Empty news feed');
 return new Response(`<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom" xml:lang="en"><id>${root}feed.xml</id><title>Vuong Lab</title><author><name>Vuong Lab</name></author><updated>${items[0].date}</updated><link rel="self" href="${root}feed.xml"/><link href="${root}events/"/>${items.map(i=>i.xml).join('')}</feed>`,{headers:{'Content-Type':'application/atom+xml'}});
}
