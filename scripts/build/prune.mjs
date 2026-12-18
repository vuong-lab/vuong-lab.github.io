import {readdirSync,readFileSync,lstatSync,unlinkSync} from 'node:fs';
import {join,parse} from 'node:path';
import {fileURLToPath} from 'node:url';
const root=fileURLToPath(new URL('../../dist',import.meta.url)), dir=join(root,'_astro');
const reviewed=`BrainDay2025.Baz97tVE.png Bryan.IejlJMqL.png Emily.Bdc1OKCy.png Kayla.JZDdxsRk.jpeg PRESS.DVUKQRgS.jpeg amanda.Bjzx03is.jpg aryan.GXvVjlo_.jpg chelsea.CZLDTqr5.jpeg chloe.C5-80IiD.jpg eato.Da_UcZPB.jpg elliot.DEAL1WyY.jpg eosp2025.DgRQGFpJ.jpg eosp2026.w342jEcU.jpeg helen.BUOJDcWP.jpg izhan.ZP7Fokdk.jpeg julieross.CqDXxWQb.jpg kinzo.CSWoVop0.jpg megan.KvAvYynq.jpg meredith.cpOhoLwf.jpg mkim.B2JW0YG8.jpg modi.CHFOFoop.jpg olivia.CHL1S7u7.jpg sofia.BEPTVjs8.jpg teahouse2026.8fESJ4hT.jpg`.split(' ');
const text=[];
function scan(path){
 const s=lstatSync(path);
 if(s.isSymbolicLink())throw Error('Refusing symlink: '+path);
 if(s.isDirectory())for(const name of readdirSync(path))scan(join(path,name));
 else if(s.isFile()&&!/\.(png|jpe?g|webp|gif|avif|woff2?)$/i.test(path))text.push(readFileSync(path,'utf8'));
}
scan(root);
const refs=text.join('\n'), files=readdirSync(dir);
let saved=0,count=0;
for(const name of reviewed){
 if(!files.includes(name)||refs.includes(name))continue;
 const prefix=parse(name).name+'_';
 const replacement=files.find(n=>n.startsWith(prefix)&&n.endsWith('.webp')&&refs.includes('/_astro/'+n)&&lstatSync(join(dir,n)).isFile()&&lstatSync(join(dir,n)).size>0);
 const path=join(dir,name), info=lstatSync(path);
 if(!replacement||!info.isFile())continue;
 unlinkSync(path);saved+=info.size;count++;console.log('Excluded build copy:',name,'→',replacement);
}
console.log(count,'copies excluded;', (saved/1048576).toFixed(2),'MiB saved');
