import trafilatura

def extract_text_img(url: str) -> tuple[str, str]:
    html = trafilatura.fetch_url(url)
    text = trafilatura.extract(
        html,
        output_format="markdown",
        include_comments=False,
    )
    img_url = trafilatura.extract_metadata(html).image
    return text, img_url

if __name__ == "__main__":
    url = "https://www.koreaherald.com/view.php?ud=20240725050618"
    text, img_url = extract_text_img(url)
    print(f"{text = }")
    print(f"{img_url = }")