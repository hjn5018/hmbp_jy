import requests

resp = requests.get("https://ecos.bok.or.kr/api/StatisticSearch/sample/json/kr/1/10/722Y001/A/2020/2023/0101000/?/?/?")
resp.json()