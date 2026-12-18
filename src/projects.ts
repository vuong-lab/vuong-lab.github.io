import {parse} from 'yaml';
const files=import.meta.glob<string>('./content/research/*.md',{eager:true,query:'?raw',import:'default'});
export const projects=Object.keys(files).sort().map(key=>{
  const [,meta,body]=files[key].split(/^--- *$/m);
  return {...parse(meta),body:body.trim()};
});
