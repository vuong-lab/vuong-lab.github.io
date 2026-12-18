import {test,expect} from '@playwright/test';
for(const width of [390,1440])test(`Gallery ${width}`,async({browser})=>{
 const page=await browser.newPage({viewport:{width,height:844},hasTouch:width===390});
 await page.goto('http://127.0.0.1:4173/events/');
 const album=page.locator('[data-title="Browser fixture"]'),dialog=page.locator('#album'),photo=dialog.locator(':scope > img');
 const check=async text=>{await expect(dialog.locator('p')).toHaveText(text);await expect.poll(()=>photo.evaluate(i=>i.complete&&i.naturalWidth>0)).toBe(true)};
 await expect(album).toContainText('3 photos');
 await album.focus();await page.keyboard.press('Enter');await check('1 of 3 · Cover');
 await page.locator('#next').click();await check('2 of 3 · Fallback');
 await page.keyboard.press('ArrowRight');await check('3 of 3 · Last');
 await page.locator('#next').click();await check('1 of 3 · Cover');
 await page.locator('#prev').click();await check('3 of 3 · Last');
 await page.locator('#strip button').first().click();await check('1 of 3 · Cover');
 if(width===390){const c=await page.context().newCDPSession(page),r=await photo.boundingBox();for(const [type,x] of [['touchStart',.8],['touchMove',.2],['touchEnd',0]])await c.send('Input.dispatchTouchEvent',{type,touchPoints:x?[{x:r.x+r.width*x,y:r.y+r.height/2}]:[]});await check('2 of 3 · Fallback')}
 await page.keyboard.press('Escape');await expect(album).toBeFocused();
 await page.locator('[data-title="Tea House"]').click();await expect(dialog).toBeVisible();await expect(page.locator('#controls')).toBeHidden();await expect(dialog.locator('p')).toContainText('Tea House');
 await dialog.getByText('Close ×').click();await album.click();await check('1 of 3 · Cover');await page.close();
});
