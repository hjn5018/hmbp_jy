from datakart import Naver

def fetch_naver_local(name: str, category: str) -> dict:
    NAVER_KEY = "fvsSk0ER8d3KWVrQnL13"
    NAVER_SEC = "JFYIBlvT4d"
    naver = Naver(NAVER_KEY, NAVER_SEC)
    kwd = f'"{name}" {category.split(",")[-1]}'
    resp = naver.local(kwd)
    for item in resp.get("items", []):
        title = item.get("title", "")
        if title == f"<b>{name}</b>":
            return dict(
                name=name,
                kwd=kwd,
                title=title,
                category=item.get("categoty", ""),
                addr=item.get("roadAddress", ""),
                lonx=item.get("lonx", 0.0),
                laty=item.get("laty", 0.0),
            )
    return dict(name=name, kwd=kwd)

if __name__ == "__main__":
    name, category = "마포양지설렁탕", "곰탕,설렁탕"
    print(fetch_naver_local(name, category))