import {test,expect,firefox,webkit} from '@playwright/test';
for(const engine of [firefox,webkit])for(const width of [320,768,1440])test(`${engine.name()} ${width}`,async()=>{
 const browser=await engine.launch();try{
 const p=await browser.newPage({viewport:{width,height:844}});
 for(const path of ['/','/team/','/research/','/members/helen-vuong/','/publications/','/events/','/values/','/contact/']){
 const r=await p.goto('http://127.0.0.1:4173'+path);expect(r.ok(),path).toBeTruthy();await p.evaluate(()=>document.fonts.ready.then(()=>true));expect.soft(await p.evaluate(()=>document.documentElement.scrollWidth),path).toBeLessThanOrEqual(width+1);
 }
 if(width<1000){const menu=p.locator('nav button');await menu.click();await p.keyboard.press('Escape');await expect(menu).toBeFocused();await expect(p.locator('#links')).toBeHidden()}
 }finally{await browser.close()}
});
