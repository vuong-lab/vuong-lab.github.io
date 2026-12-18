import {readFileSync as read,readdirSync,mkdirSync,writeFileSync as write} from 'node:fs';
import {parse} from 'yaml';
const page='dist/events/index.html';
const posts=readdirSync('./src/content/news').filter(f=>f.endsWith('.md')).sort().reverse().filter(f=>parse(read('./src/content/news/'+f,'utf8').split(/^---[ \t]*\r?$/m)[1])?.category==='news');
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
const members=readdirSync('./src/content/members').filter(f=>f.endsWith('.md'));
if(members.length<17)throw Error('Check historical member coverage');
const sitemap=read('dist/sitemap.xml','utf8');
for(const file of members){
 const slug=file.slice(0,-3);
 if(!/^[a-zA-Z0-9_-]+$/.test(slug))throw Error(file);
 const url=`/members/${slug}/`,alias=`/members/${slug}.html`;
 if(!read(`dist${url}index.html`,'utf8').includes(`href="https://vuong.science${url}"`)||sitemap.includes(alias))throw Error('Check profile: '+slug);
 const redirect=`<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Member profile | Vuong Lab</title><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=${url}"></head><body><a href="${url}">View member profile</a></body></html>`;
 write('dist'+alias,redirect,{flag:'wx'});
 if(read('dist'+alias,'utf8')!==redirect)throw Error(alias);
}
console.log(members.length,'legacy member destinations verified');
