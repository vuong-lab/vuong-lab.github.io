import {test,expect} from '@playwright/test';
const base='http://127.0.0.1:4173';
for(const width of [320,390,768,1440])test(`Navigation ${width}`,async({page})=>{
 await page.setViewportSize({width,height:844});await page.goto(base+'/');
 const menu=page.locator('nav button'),links=page.locator('#links');
 await page.keyboard.press('Tab');await expect(page.locator('.skip')).toBeFocused();await page.keyboard.press('Enter');await expect(page.locator('#content')).toBeFocused();
 if(width<=768){await expect(links).toBeHidden();await menu.click();await expect(links).toBeVisible();await page.keyboard.press('Tab');await page.keyboard.press('Escape');await expect(menu).toBeFocused();await expect(links).toBeHidden()}else{await expect(menu).toBeHidden();await expect(links).toBeVisible()}
});
test('Publication search and curated links',async({page})=>{
 await page.goto(base+'/publications/');const rows=page.locator('.library article:visible'),q=page.locator('#filters input');const count=await rows.count();expect(count).toBeGreaterThan(0);
 await q.fill('Vuong vagal activity');await page.locator('#filters select').selectOption('2024');await expect(rows).toHaveCount(1);await expect(rows.locator('a').filter({hasText:'Published correction'})).toHaveAttribute('href','https://doi.org/10.1016/j.isci.2025.112059');
 await q.fill('zzzznomatches');await expect(rows).toHaveCount(0);await expect(page.locator('.library [role=status]')).toContainText('No matching');await page.locator('#filters button').click();await expect(rows).toHaveCount(count);await expect(page.locator('a[href="https://pmc.ncbi.nlm.nih.gov/articles/PMC10337120/"]').first()).toBeVisible();
});
test('Legacy redirects',async({page})=>{
 await page.goto(base+'/members/helen-vuong.html');await expect(page).toHaveURL(base+'/members/helen-vuong/');
 for(const name of ['Aryan','Chloe']){await page.goto(base+'/news/2023/05/12/newMember-'+name+'.html');const hash='#news-2023-05-12-newMember-'+name;await expect(page).toHaveURL(base+'/events/'+hash);await expect(page.locator(hash)).toContainText(name)}
});
for(const width of [390,1440])for(const path of ['/','/team/','/members/helen-vuong/','/research/','/events/','/publications/','/values/','/contact/','/404.html'])test(`Accessibility ${width} ${path}`,async({page})=>{
 await page.setViewportSize({width,height:844});const response=await page.goto(base+path);expect(response.ok()).toBeTruthy();await page.evaluate(()=>document.fonts.ready.then(()=>true));expect.soft(await page.evaluate(()=>document.documentElement.scrollWidth)).toBeLessThanOrEqual(width+1);
 await page.addScriptTag({path:'node_modules/axe-core/axe.min.js'});const issues=await page.evaluate(async()=>{const result=await window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return result.violations.map(v=>[v.id,v.help,v.nodes.map(n=>n.target)])});expect(issues).toEqual([]);
});
