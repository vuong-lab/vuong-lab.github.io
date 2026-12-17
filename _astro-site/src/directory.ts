import {readFileSync,readdirSync} from 'node:fs';
import {parse} from 'yaml';
const images=import.meta.glob('../../images/*.{jpg,jpeg,png,svg}',{eager:true,query:'?url',import:'default'});
export const photo=(path:string)=>images['../../'+path] as string;
export const team=readdirSync('../_members').filter(f=>f.endsWith('.md')).map(f=>{
 const [,meta,body]=readFileSync('../_members/'+f,'utf8').split(/^---\s*$/m);
 const p=parse(meta);
 return {...p,slug:f.slice(0,-3),bio:body.trim(),section:p.role==='pi'?'Principal investigator':p.group==='past'?'Lab alumni':'Current members',portrait:photo(f==='chelsea-thao.md'?'images/chelsea.jpeg':p.image)||photo('images/placeholder.svg')};
});