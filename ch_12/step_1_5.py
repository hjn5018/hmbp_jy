from pathlib import Path
import pandas as pd
from playwright.sync_api import Page
from step_1_1 import OUT_DIR
from step_1_3 import search_map
from step_1_4 import parse_names

OUT_1_5 = OUT_DIR / f"{Path(__file__).stem}.csv"

def rotate_pages(page: Page) -> list[str]:
    iframe = page.locator("iframe[title='Naver Place Search']").content_frame
    prev_tag = iframe.get_by_role("button", name="이전페이지")
    navi_tag = prev_tag.locator("..")
    navi_text = navi_tag.inner_text()
    digits = [digit for digit in navi_text if digit.isdigit()]

    names = []
    for digit in digits:
        navi_tag.get_by_role("button", name=digit).click()
        page.wait_for_timeout(500)
        names += parse_names(page)
    return names

def fetch_names(kwd: str) -> list[tuple[str, str]]:
    play, browser, page = search_map(kwd)
    names = rotate_pages(page)
    browser.close()
    play.stop()
    return names

if __name__ == "__main__":
    names = fetch_names("미쉐린 서울")
    df_raw = pd.Dataframe(names, columns=["name", "category"])
    df_raw.to_csv(OUT_1_5, index=False, encoding="utf-8")