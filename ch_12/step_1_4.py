from playwright.sync_api import Page
from step_1_3 import search_map

def parse_names(page: Page) -> list[tuple[str, str]]:
    print("parse_names 진입")
    iframe = page.locator("iframe[title='Naver Place Search']").content_frame
    while iframe.locator("ul > div").count() > 0:
        iframe.locator("ul > div").last.scroll_into_view_if_needed()
        print("스크롤 중")
        page.wait_for_timeout(500)
    print("스크롤 끝")

    names = []
    for tag_li in iframe.locator("ul > li").all():
        tag_a = tag_li.locator("a").first
        print("a태그 접근 완료")
        tag_span = tag_a.locator("span")
        print("span태그 접근 완료")
        name = tag_span.first.inner_text()
        print("name 가져옴")
        category = tag_span.last.inner_text()
        print("category 가져옴")
        names.append((name, category))
        print("names append함")
    return names

if __name__ == "__main__":
    play, browser, page = search_map("미쉐린 서울")
    names = parse_names(page)
    print(names)
    browser.close()
    play.stop()