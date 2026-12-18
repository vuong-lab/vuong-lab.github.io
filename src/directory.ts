import {readFileSync,readdirSync} from 'node:fs';
import {parse} from 'yaml';
import {getImage} from 'astro:assets';
import type {ImageMetadata} from 'astro';
const images=import.meta.glob<ImageMetadata>('./assets/images/*.{jpg,jpeg,png,svg}',{eager:true,import:'default'});
export const photo=(path:string)=>images['./assets/'+path]?.src;
export const team=await Promise.all(readdirSync('./src/content/members').filter(f=>f.endsWith('.md')).map(async f=>{
 const [,meta,body]=readFileSync('./src/content/members/'+f,'utf8').split(/^---\s*$/m);
 const p=parse(meta);
 const path=f==='chelsea-thao.md'?'images/chelsea.jpeg':p.image;
 const src=images['./assets/'+path];
 const portrait=!src?photo('images/placeholder.svg'):import.meta.env.DEV||src.format==='svg'?src.src:(await getImage({src,width:Math.min(src.width,1200),format:'webp',quality:85})).src;
 return {...p,slug:f.slice(0,-3),bio:body.trim(),section:p.role==='pi'?'Principal investigator':p.group==='past'?'Lab alumni':'Current members',portrait};
}));
