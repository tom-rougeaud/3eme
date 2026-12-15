"""Test des blocs « Pour garder la forme » : chaque bloc de pages3.json s’affiche à la bonne page, se corrige juste avec les bonnes réponses,
et le mode aléatoire change les questions. Usage : python3 test-flash.py /chemin/index.html   (Auteur : Tom Rougeaud · Claude Sonnet 5.5)"""
import sys, json, asyncio, pathlib
from playwright.async_api import async_playwright
FR = "v=>String(v).replace('.',',')"
async def main():
    d = json.load(open(pathlib.Path(__file__).parent / 'content/pages3.json')); bad = []; n = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox']); page = await b.new_page(viewport={'width': 390, 'height': 800})
        errs = []; page.on('pageerror', lambda e: errs.append(str(e)))
        await page.goto('file://' + sys.argv[1]); await page.wait_for_timeout(800)
        for cid, ch in d['ch'].items():
            for pn, items in ch['pages'].items():
                fl = [x for x in items if x[0] == 'flash']
                if not fl: continue
                await page.goto(f'file://{sys.argv[1]}#/{cid}/p{pn}'); await page.wait_for_timeout(900)
                cnt = await page.evaluate("document.querySelectorAll('.flash3 .aq').length")
                if cnt != int(fl[0][1]): bad.append(f'{cid} p{pn} : {cnt} questions au lieu de {fl[0][1]}'); continue
                qs = await page.evaluate(f"MCVFL('{cid}',{pn})"); before = await page.inner_text('.flash3 ol')
                for j, q in enumerate(qs):
                    if q.get('choices'): await page.click(f'.flash3 .aq[data-j="{j}"] .ch[data-ak="{q["ok"]}"]')
                    else: await page.fill(f'.flash3 .aq[data-j="{j}"] .inp', await page.evaluate(f"({FR})({q['v']})"))
                await page.click('[data-fl-check]')
                ok = await page.evaluate("document.querySelectorAll('.flash3 .aq.ok').length")
                if ok != cnt: bad.append(f'{cid} p{pn} : {ok}/{cnt} justes')
                await page.click('[data-fl-new]'); after = await page.inner_text('.flash3 ol')
                if before == after: bad.append(f'{cid} p{pn} : le mode aléatoire ne change rien')
                await page.click('[data-fl-man]'); await page.wait_for_timeout(300)
                if await page.inner_text('.flash3 ol') != before: bad.append(f'{cid} p{pn} : retour aux questions du manuel impossible')
                n += 1
        await b.close()
    print('blocs testés :', n, '· erreurs JS :', errs[:3]); print('\n'.join(bad) or 'OK')
asyncio.run(main())
