import json
from pathlib import Path
from datakart import NaverAd
from step_1_1 import OUT_DIR

def query_keywords_tool(keywords: str, event: int = None) -> list:
    AD_KEY = "01000000003411c8e4fdc8a8d03e8f9ccf2520c7efc4da2f5b8a7090df5d9466db72eabf05"
    AD_SEC = "AQAAAAA0Ecjk/cio0D6PnM8lIMfvjmZgRebQ3t0Q+CYQqlhvQQ=="
    AD_CUST_ID = "4381335"
    naver_ad = NaverAd(AD_KEY, AD_SEC, AD_CUST_ID)
    resp = naver_ad.keywords_tool(keywords=keywords, event=event, show_detail=True)
    return resp.get("keywordList", [])

if __name__ == "__main__":
    keywords = "원피스"
    resp = query_keywords_tool(keywords)
    with open(OUT_DIR / f"{Path(__file__).stem}.json", "w", encoding="utf-8") as fp:
        json.dump(resp, fp, ensure_ascii=False, indent=2)