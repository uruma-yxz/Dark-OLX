from playwright.sync_api import sync_playwright
import time

with sync_playwright() as play:
    brower = play.chromium.launch(headless=False)
    pagina = brower.new_page()
    pagina.goto('https://www.olx.com.br/')
    time.sleep(10)
    brower.close()