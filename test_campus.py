from pathlib import Path
import os
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROME_BIN'))
    for width in [375,1280]:
        page = browser.new_page(viewport={'width':width,'height':840})
        page.set_default_timeout(3000)
        page.goto((Path(__file__).parent/'site/index.html').resolve().as_uri())
        page.click('#sample')
        page.select_option('#person','DEMO2')
        page.fill('#reason','Example')
        page.click('#request button')
        page.click('#pending button:first-of-type')
        page.click('#bulk')
        page.reload()
        assert 'Approved' in page.inner_text('#pending')
        assert page.locator('#roster select').last.input_value()=='Leave'
        page.fill('#message','Class at noon')
        page.click('#post button')
        page.reload()
        assert 'Class at noon' in page.inner_text('#board')
        page.fill('#group','Another')
        page.press('#group','Tab')
        assert not page.inner_text('#board')
        assert not page.inner_text('#pending')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.close()
    browser.close()
