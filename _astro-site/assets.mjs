import {readFileSync as read,writeFileSync,readdirSync,statSync} from 'node:fs';
const home='dist/index.html';
const gallery=read('dist/events/index.html','utf8');
const cover=gallery.match(/<img\b[^>]*?\ssrc="(\/_astro\/eosp2026\.[\w.-]+\.webp)"/)?.[1];
const html=read(home,'utf8');
const original=html.match(/<img\b[^>]*?\ssrc="(\/_astro\/eosp2026\.[\w.-]+\.jpe?g)"/)?.[1];
if(cover && original && statSync('dist'+cover).size<statSync('dist'+original).size){
 writeFileSync(home,html.replace(`src="${original}"`,`src="${cover}"`));
 console.log('Homepage reuses',cover);
}else console.warn('Picnic cover not matched or not smaller; keeping homepage image');
const files=readdirSync('dist',{recursive:true});
const refs=files.filter(f=>/\.(html|css|js|json|xml|svg|webmanifest)$/i.test(f)).map(f=>read('dist/'+f,'utf8')).join('\n');
for(const f of files.filter(f=>/^_astro[\\/].*\.(png|jpe?g)$/i.test(f))){
 const name=f.slice(7);
 if(!refs.includes(name)&&!refs.includes(encodeURIComponent(name)))console.log('Review only:',f,statSync('dist/'+f).size,'bytes');
}
