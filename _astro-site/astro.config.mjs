import {defineConfig} from 'astro/config';
import {readFileSync as read,writeFileSync as write,readdirSync,copyFileSync} from 'node:fs';
import {parse} from 'yaml';
const site='https://vuong.science/';
const text={
'/':'The Vuong Lab at the University of Minnesota studies how maternal and early-life microbes shape nervous system development, neural circuits and behavior.',
'/research/':'Discover how the Vuong Lab at the University of Minnesota investigates the influence of maternal and early-life microbes on nervous system development and behavior.',
'/team/':'Meet Helen Vuong, current lab members and alumni, and learn about joining the Vuong Lab at the University of Minnesota.',
'/publications/':'Explore Vuong Lab publications on the microbiome, neurodevelopment, neural circuits and behavior, with links to original research and full-text articles.',
'/events/':'Browse Vuong Lab photos and news from presentations, gatherings and milestones at the University of Minnesota.',
'/values/':'Read the values and pledge that guide the Vuong Lab community at the University of Minnesota.',
'/contact/':'Contact the Vuong Lab by email or phone and find the Cancer and Cardiovascular Research Building in Minneapolis.'};
const esc=s=>s.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
function build({dir}){
 const urls=[];
 copyFileSync(new URL('../images/events/eosp2026.jpeg',import.meta.url),new URL('lab-preview.jpeg',dir));
 for(const file of readdirSync(dir,{recursive:true}).sort()){
  if(!file.endsWith('.html'))continue;
  const dest=new URL(file.replaceAll('\\','/'),dir),html=read(dest,'utf8');
  const path='/'+file.replaceAll('\\','/').replace(/(^|\/)index\.html$/,'$1');
  if(['/404.html','/404/'].includes(path)){write(dest,html.replace('</head>','<meta name="robots" content="noindex"></head>'));continue}
  const url=new URL(path,site).href;
  const title=path==='/'?'Vuong Lab | Microbiome and Neurodevelopment | University of Minnesota':html.match(/<title>(.*?)<\/title>/s)?.[1];
  if(!title)throw Error(path);
  const org={'@type':'ResearchOrganization',name:'Vuong Lab',url:site};
  let desc=text[path],data;
  if(path==='/')data={...org,description:desc,parentOrganization:{'@type':'CollegeOrUniversity',name:'University of Minnesota'}};
  const member=path.match(/^\/members\/([^/]+)\/$/);
  if(member){
   const p=parse(read('./src/content/members/'+member[1]+'.md','utf8').split(/^---[ \t]*\r?$/m)[1]);
   if(!p.name)throw Error(path);
   const role=p.role==='pi'?'Principal investigator':p.group==='past'?'Former member':'Current member';
   desc=`${p.name} — ${role}, Vuong Lab at the University of Minnesota.`;
   data={'@type':'Person',name:p.name,url,description:desc};
   if(p.group!=='past')data.affiliation=org;
  }
  const d=desc?esc(desc):title;
  const schema=data?`<script type="application/ld+json">${JSON.stringify({'@context':'https://schema.org',...data}).replaceAll('<','\\u003c')}</script>`:'';
  const meta=`<title>${title}</title><meta name="description" content="${d}"><link rel="canonical" href="${esc(url)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Vuong Lab"><meta property="og:title" content="${title}"><meta property="og:description" content="${d}"><meta property="og:url" content="${esc(url)}"><meta property="og:image" content="${site}lab-preview.jpeg"><meta property="og:image:alt" content="Vuong Lab end-of-summer picnic, August 2026"><meta name="twitter:card" content="summary_large_image">${schema}`;
  write(dest,html.replace(/<title>.*?<\/title>/s,()=>meta));urls.push(`<url><loc>${esc(url)}</loc></url>`);
 }
 write(new URL('sitemap.xml',dir),`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.join('\n')}</urlset>`);
 write(new URL('robots.txt',dir),`User-agent: *\nAllow: /\nSitemap: ${site}sitemap.xml\n`);
}
export default defineConfig({site,integrations:[{name:'lab-metadata',hooks:{'astro:build:done':build}}]});
