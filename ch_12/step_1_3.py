from playwright.sync_api import Browser, Page, Playwright
from step_1_2 import run_playwright

def search_map(kwd: str) -> tuple[Playwright, Browser, Page]:
    play, browser, page = run_playwright(slow_mo=1000)
    page.goto("https://map.naver.com")
    page.get_by_role("combobox", name="네이버지도 검색").click()
    page.get_by_role("combobox", name="장소, 버스, 지하철, 주소 검색").fill(kwd)
    page.keyboard.press("Enter")
    return play, browser, page

if __name__ == "__main__":
    play, browser, page = search_map("미쉐린 서울")
    page.pause()
    browser.close()
    play.stop()