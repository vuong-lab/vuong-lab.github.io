import {getImage} from 'astro:assets';
import type {ImageMetadata} from 'astro';
export async function albumPhoto(src:ImageMetadata, text:string, coverWidth:number, multi:boolean){
 const variant=async(width:number,quality:number)=>import.meta.env.DEV||src.format==='gif'?src.src:(await getImage({src,width:Math.min(width,src.width),format:'webp',quality})).src;
 const full=await variant(1920,88);
 return {src:full,text,preview:coverWidth?await variant(coverWidth,82):undefined,thumb:multi?await variant(200,80):undefined};
}
