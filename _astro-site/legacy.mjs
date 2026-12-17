import {readFileSync as read,readdirSync,mkdirSync,writeFileSync as write} from 'node:fs';
import {parse} from 'yaml';
const page='dist/events/index.html';
const posts=readdirSync('../_posts').filter(f=>f.endsWith('.md')).sort().reverse().filter(f=>parse(read('../_posts/'+f,'utf8').split(/^---[ \t]*\r?$/m)[1])?.category==='news');
const files=[];
let i=0;
const html=read(page,'utf8').replace(/<article\b[^>]*>\s*<time\b[^>]*datetime="(\d{4}-\d\d-\d\d)"/g,(tag,date)=>{
 const name=posts[i++]?.slice(0,-3);
 if(!name?.startsWith(date+'-')||!/^[a-zA-Z0-9_-]+$/.test(name))throw Error('News mismatch: '+date);
 const id='news-'+name;
 const dir='dist/news/'+date.replaceAll('-','/');
 const url='/events/#'+id;
 files.push({dir,path:dir+'/'+name.slice(11)+'.html',url,id});
 return tag.replace('<article',`<article id="${id}"`);
});
if(i!==posts.length||i<20)throw Error(`Check news coverage: ${i}/${posts.length}`);
write(page,html);
for(const {dir,path,url,id} of files){
 mkdirSync(dir,{recursive:true});
 write(path,`<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Lab news | Vuong Lab</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=${url}"></head><body><a href="${url}">Read this announcement on Lab Life</a></body></html>`,{flag:'wx'});
 if(!read(path,'utf8').includes(`href="${url}"`)||!html.includes(`id="${id}"`))throw Error(path);
}
console.log(i,'legacy news destinations verified');
