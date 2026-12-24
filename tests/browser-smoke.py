"""Optional headless browser smoke test, with a clean temporary profile.
Run with Playwright for Python plus Chromium installed. Set LF_CHROMIUM to
an alternate executable if a bundled Playwright browser is unavailable.
"""
import base64
import json
import os
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

url = (Path(__file__).resolve().parents[1] / 'index.html').as_uri()
with sync_playwright() as pw:
    options = dict(headless=True, args=['--no-sandbox', '--disable-dev-shm-usage'])
    if os.getenv('LF_CHROMIUM'):
        options.update(executable_path=os.environ['LF_CHROMIUM'], args=options['args'] + ['--no-zygote', '--single-process'])
    browser = pw.chromium.launch(**options)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(url)
    page.locator('#swe button').first.click()
    page.locator('#go').click()
    for _ in range(7):
        page.locator('.brand').click()
    page.locator('#dev button[data-a=next]').click()
    page.locator('#dev button[data-a=next]').click()
    page.locator('#dev button[data-a=close]').click()
    cv = page.locator('#cv')
    before = cv.screenshot()
    bounds = cv.bounding_box()
    cv.click(position={'x': bounds['width'] * .45, 'y': bounds['height'] * .56})
    page.wait_for_timeout(3200)
    assert before != cv.screenshot(), 'scene did not change while walking'
    assert page.locator('#gift').is_visible()
    page.locator('#gift').click()
    assert page.locator('#ov .gift-reveal img').is_visible()
    assert 'NEU IN DEINER SAMMLUNG' in page.locator('#ov').inner_text()
    page.get_by_role('button', name='Sammlung ansehen').click()
    assert page.locator('#ov .gift-card img').is_visible()
    page.locator('#ov .gift-card').first.click()
    assert not page.locator('#ov').is_visible()
    page.locator('#rooms').click()
    assert page.locator('[data-room=snow] img').is_visible()
    assert page.locator('[data-room=forest]').is_disabled()
    page.locator('[data-room=snow]').click()
    assert not page.locator('#ov').is_visible()
    assert not page.locator('#gift').is_visible()
    page.reload()
    assert not page.locator('#gift').is_visible(), 'gift was not persisted'
    page.locator('#collection').click()
    assert page.locator('#ov .gift-card img').is_visible()
    assert page.locator('#ov .gift-card img').evaluate('(img)=>img.naturalWidth===12')
    page.locator('#ov button.ob').click()
    page.locator('#bar button').nth(0).click()
    page.locator('#ov button.ob').first.click()
    page.locator('#bar button').nth(5).click()
    assert 'Hunger' in page.locator('#ov').inner_text()
    page.locator('#ov button.ob').click()
    # Import a synthetic legacy save through the actual import dialog.
    legacy = dict(v=1, s=dict(t=86410,h=60,m=60,y=70,e=50,hp=100,poop=0,sick=False,sleep=False,dead=False,last=int(time.time()*1000),sp=2,col=3,pat=2,setup=False,lv=2,xp=30,cd={}), mu=True)
    page.locator('#imp').click()
    page.locator('#xt').fill(base64.b64encode(json.dumps(legacy).encode()).decode())
    page.locator('#xg').click()
    page.reload()
    assert page.locator('#lvt').inner_text() == 'LV 2'
    page.locator('#rooms').click()
    assert not page.locator('[data-room=space]').is_disabled()
    page.locator('[data-room=space]').click()
    assert not page.locator('#ov').is_visible()
    page.locator('#bar button').nth(2).click()
    page.wait_for_function("document.querySelector('#cv').className==='dark'",timeout=7000)
    page.locator('#bar button').nth(2).click()
    assert cv.get_attribute('class') == ''
    for width,height in [(390,844),(320,568),(1280,800)]:
        page.set_viewport_size(dict(width=width,height=height))
        page.wait_for_timeout(300)
        size=page.evaluate('({w:innerWidth,h:innerHeight,sw:document.documentElement.scrollWidth,sh:document.documentElement.scrollHeight})')
        assert size['sw'] <= width and size['sh'] <= height, size
        proportion = page.locator('#cv').bounding_box()['width'] / page.locator('.egg').bounding_box()['width']
        assert proportion <= .72, proportion
        assert .98 <= page.locator('#cv').bounding_box()['width'] / page.locator('#cv').bounding_box()['height'] <= 1.02
        print('fits',width,height)
    # Simulate a saved balance, through the actual import dialog; buy once and reload.
    legacy['s'].update(coins=15,rooms=['home'],room='home')
    page.locator('#imp').click();page.locator('#xt').fill(base64.b64encode(json.dumps(legacy).encode()).decode());page.locator('#xg').click()
    page.locator('#rooms').click();page.locator('[data-room=forest]').click()
    assert '0' in page.locator('#rooms').inner_text()
    page.reload();page.locator('#rooms').click();assert 'Aktiv' in page.locator('[data-room=forest]').inner_text()
    assert not errors, errors
    print('Browser smoke test passed.')
    browser.close()
