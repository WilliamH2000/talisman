import asyncio, json, sys
from playwright.async_api import async_playwright
BASE='http://localhost:8766/'
results=[]
def rec(name, ok, info=''): results.append((name, ok, info)); print(('PASS ' if ok else 'FAIL ')+name+(' — '+info if info else ''), flush=True)
async def newpage(b, **kw):
    dev = dict(b._p.devices['iPhone 13']); dev.update(kw.pop('dev', {}))
    ctx = await b.new_context(**dev, **kw); pg = await ctx.new_page(); errs=[]
    pg.on('pageerror', lambda e: errs.append(str(e)))
    return ctx, pg, errs
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); b._p = p
        # A baseline
        ctx,pg,errs = await newpage(b); await pg.goto(BASE); await pg.wait_for_timeout(1500)
        rec('baseline loads, 10 city cards', await pg.locator('.city-card').count()==10 and not errs, '; '.join(errs)[:200]); await ctx.close()
        # B localStorage throws
        ctx,pg,errs = await newpage(b)
        await pg.add_init_script("Storage.prototype.getItem=function(){throw new Error('denied')};Storage.prototype.setItem=function(){throw new Error('denied')}")
        await pg.goto(BASE); await pg.wait_for_timeout(1500)
        rec('storage blocked still works', await pg.locator('.city-card').count()==10 and not errs, '; '.join(errs)[:200]); await ctx.close()
        # C index fails
        ctx,pg,errs = await newpage(b)
        await pg.route('**/data/cities.json*', lambda r: r.fulfill(status=500, body='x'))
        await pg.goto(BASE); await pg.wait_for_timeout(1500)
        txt = await pg.locator('body').inner_text()
        rec('index 500 shows a message', ('connection' in txt.lower() or 'couldn' in txt.lower()) and not errs, txt[:120].replace('\n',' ')); await ctx.close()
        # D one city fails
        ctx,pg,errs = await newpage(b)
        await pg.route('**/data/rome.json*', lambda r: r.fulfill(status=404, body='x'))
        await pg.goto(BASE); await pg.wait_for_timeout(1200)
        await pg.locator('.city-card', has_text='Rome').click(); await pg.wait_for_timeout(1200)
        vis = await pg.locator('#opening').is_visible()
        rec('broken city fails gracefully', not errs, f'opening still visible={vis}; '+'; '.join(errs)[:200]); await ctx.close()
        # E bad hashes
        ctx,pg,errs = await newpage(b)
        for h in ['#nowhere-xyz','#paris-nonexistent','#%E0%A4%A','#rome-']:
            await pg.goto(BASE+h); await pg.wait_for_timeout(700)
        rec('malformed deep links', not errs, '; '.join(errs)[:200]); await ctx.close()
        # F geolocation denied
        ctx,pg,errs = await newpage(b, permissions=[])
        await pg.goto(BASE); await pg.wait_for_timeout(1000); await pg.click('#nearBtn'); await pg.wait_for_timeout(1500)
        rec('location denied', not errs, '; '.join(errs)[:200]); await ctx.close()
        # G rapid city switching
        ctx,pg,errs = await newpage(b)
        await pg.goto(BASE); await pg.wait_for_timeout(1000); await pg.locator('.city-card').first.click(); await pg.wait_for_timeout(600)
        names=['London','Rome','Lisbon','Copenhagen','Milan','Vienna','Barcelona','Berlin','Amsterdam','Paris','Berlin']
        for n in names:
            await pg.evaluate("document.querySelector('#cityBtn').click()")
            await pg.evaluate(f"[...document.querySelectorAll('#cityList button')].find(b=>b.textContent.includes('{n}')).click()")
        await pg.wait_for_timeout(2000)
        label = await pg.text_content('#cityLabel'); items = await pg.locator('#list li').count(); seals = await pg.evaluate('window.__talismanPins()')
        rec('rapid city switching ends consistent', label=='Berlin' and items==30 and seals==30 and not errs, f'label={label} items={items} seals={seals}')
        # H hostile search
        await pg.fill('#searchInput', '<img src=x onerror=alert(1)> (.*+?[ \\'); await pg.wait_for_timeout(400)
        injected = await pg.evaluate("!!document.querySelector('#list img[src=\"x\"]')")
        rec('hostile search input', not injected and not errs, f'injected={injected}')
        # M rapid open/close place
        await pg.fill('#searchInput',''); await pg.wait_for_timeout(300)
        for i in range(8):
            await pg.locator('#list li').nth(i%5).click(); await pg.locator('#backBtn').click()
        await pg.wait_for_timeout(800)
        rec('rapid open/close places', not errs and await pg.locator('#listView').is_visible(), '; '.join(errs)[:200])
        await ctx.close()
        # I tiny + huge viewport overflow
        for w,h in [(320,568),(1440,900)]:
            ctx,pg,errs = await newpage(b, dev={'viewport':{'width':w,'height':h}})
            await pg.goto(BASE); await pg.wait_for_timeout(1000)
            o1 = await pg.evaluate("document.documentElement.scrollWidth - innerWidth")
            await pg.locator('.city-card').first.click(); await pg.wait_for_timeout(800)
            await pg.locator('#list li').first.click(); await pg.wait_for_timeout(800)
            o2 = await pg.evaluate("Math.max(document.documentElement.scrollWidth, document.querySelector('#sheet').scrollWidth) - innerWidth")
            await pg.screenshot(path=f'/tmp/st_{w}.png')
            rec(f'no horizontal overflow at {w}px', o1<=0 and o2<=0 and not errs, f'overflow {o1}/{o2}'); await ctx.close()
        # L no WebGL
        ctx,pg,errs = await newpage(b)
        await pg.add_init_script("const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...a){if(/webgl/i.test(t))return null;return g.call(this,t,...a)}")
        await pg.goto(BASE); await pg.wait_for_timeout(1500)
        ok = await pg.locator('.city-card').count()==10
        if ok:
            await pg.locator('.city-card').nth(1).click(); await pg.wait_for_timeout(800)
            ok = await pg.locator('#list li').count()>20
        rec('no WebGL: list still usable', ok and not errs, '; '.join(errs)[:200]); await ctx.close()
        # J offline reload
        ctx,pg,errs = await newpage(b)
        await pg.goto(BASE); await pg.wait_for_timeout(2500)
        await pg.reload(); await pg.wait_for_timeout(1500)
        await ctx.set_offline(True)
        try:
            await pg.reload(); await pg.wait_for_timeout(1500)
            ok = await pg.locator('.city-card').count()==10
        except Exception as e: ok=False; errs.append(str(e)[:80])
        rec('offline reload works', ok and not errs, '; '.join(errs)[:200]); await ctx.close()
        # K broken photo
        ctx,pg,errs = await newpage(b)
        await pg.route('**commons.wikimedia.org/**', lambda r: r.fulfill(status=404, body=''))
        await pg.goto(BASE+'#london-soane-museum'); await pg.wait_for_timeout(2000)
        fb = await pg.locator('#detail .hero.no-photo').count()
        rec('broken photo falls back to sketch hero', fb==1 and not errs, f'fallback heroes={fb}'); await ctx.close()
        # N highlights + immersive place view open/close
        ctx,pg,errs = await newpage(b)
        await pg.goto(BASE); await pg.wait_for_timeout(1200)
        await pg.locator('.city-card', has_text='Vienna').click(); await pg.wait_for_timeout(900)
        hl = await pg.locator('.hl-card').count()
        await pg.evaluate("document.querySelector('.hl-card').click()"); await pg.wait_for_timeout(700)
        opened = await pg.locator('#detailView').is_visible()
        await pg.evaluate("document.querySelector('#detailView').scrollTop=2000"); await pg.wait_for_timeout(400)
        mini = await pg.evaluate("document.querySelector('#detailView').classList.contains('scrolled')")
        await pg.locator('#backBtn').click(); await pg.wait_for_timeout(500)
        closed = not await pg.locator('#detailView').is_visible()
        rec('highlights + place view', hl>=3 and opened and mini and closed and not errs, f'hl={hl} opened={opened} mini={mini} closed={closed}'); await ctx.close()
        await b.close()
    print('SUMMARY', sum(1 for r in results if r[1]), '/', len(results))
asyncio.run(main())
