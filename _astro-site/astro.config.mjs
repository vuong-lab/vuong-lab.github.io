import {defineConfig} from 'astro/config';
import {readFile,writeFile,readdir,copyFile} from 'node:fs/promises';
const site='https://vuong.science/';
const text={
 '/':'The Vuong Lab at the University of Minnesota studies how maternal and early-life microbes shape nervous system development, neural circuits and behavior.',
 '/research/':'Explore how the Vuong Lab investigates links between the microbiome, developing neural circuits, behavior and neurological health.',
 '/team/':'Meet Helen Vuong, current lab members and alumni, and learn about joining the Vuong Lab at the University of Minnesota.',
 '/publications/':'Search Vuong Lab publications by title, author or journal, filter by year and follow links to the original research.',
 '/events/':'Browse Vuong Lab photos and news from presentations, gatherings and milestones at the University of Minnesota.',
 '/values/':'Read the values and pledge that guide the Vuong Lab community at the University of Minnesota.',
 '/contact/':'Contact the Vuong Lab by email or phone and find the Cancer and Cardiovascular Research Building in Minneapolis.',
 '/resources/':'Find onboarding instructions for new members of the Vuong Lab at the University of Minnesota.'
};
const esc=s=>s.replaceAll('&','&amp;').replaceAll('"','&quot;').replaceAll('<','&lt;').replaceAll('>','&gt;');
async function build({dir}){
 const urls=[];
 await copyFile(new URL('../images/events/eosp2026.jpeg',import.meta.url),new URL('lab-preview.jpeg',dir));
 for(const file of (await readdir(dir,{recursive:true})).sort()){
  if(!file.endsWith('.html'))continue;
  const dest=new URL(file.replaceAll('\\','/'),dir);
  let html=await readFile(dest,'utf8');
  const path='/'+file.replaceAll('\\','/').replace(/(^|\/)index\.html$/,'$1');
  if(['/404.html','/404/'].includes(path)){
   await writeFile(dest,html.replace('</head>','<meta name="robots" content="noindex"></head>'));continue;
  }
  const url=new URL(path,site).href;
  const old=html.match(/<title>(.*?)<\/title>/s)?.[1];
  if(!old)throw Error('Missing title: '+path);
  const title=path==='/'?'Vuong Lab | Microbiome and Neurodevelopment | University of Minnesota':old;
  const desc=text[path]?esc(text[path]):path.startsWith('/members/')?`${old.replace(/ \| Vuong Lab$/,'')} — Vuong Lab member profile at the University of Minnesota.`:old;
  const meta=`<meta name="description" content="${desc}"><link rel="canonical" href="${esc(url)}"><meta property="og:type" content="website"><meta property="og:site_name" content="Vuong Lab"><meta property="og:title" content="${title}"><meta property="og:description" content="${desc}"><meta property="og:url" content="${esc(url)}"><meta property="og:image" content="${site}lab-preview.jpeg"><meta property="og:image:alt" content="Vuong Lab end-of-summer picnic, August 2026"><meta name="twitter:card" content="summary_large_image">`;
  const schema=path==='/'?`<script type="application/ld+json">${JSON.stringify({'@context':'https://schema.org','@type':'ResearchOrganization',name:'Vuong Lab',url:site,description:text['/'],parentOrganization:{'@type':'CollegeOrUniversity',name:'University of Minnesota'}})}</script>`:'';
  html=html.replace(/<title>.*?<\/title>/s,()=>`<title>${title}</title>${meta}${schema}`);
  await writeFile(dest,html);urls.push(`<url><loc>${esc(url)}</loc></url>`);
 }
 await writeFile(new URL('sitemap.xml',dir),`<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls.join('\n')}</urlset>`);
 await writeFile(new URL('robots.txt',dir),`User-agent: *\nAllow: /\nSitemap: ${site}sitemap.xml\n`);
}
export default defineConfig({site,integrations:[{name:'lab-metadata',hooks:{'astro:build:done':build}}]});
