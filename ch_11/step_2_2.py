from datakart import Datagokr
import pandas as pd

DATAGO_KEY = "e523882b85c95b23ab7f701c932a9249fc6c8bcb627de997bf50c5bc330b5cb7"
datago = Datagokr(DATAGO_KEY)
resp = datago.apt_trade("11680", "202312")
df_raw = pd.DataFrame(resp)
df_filter = df_raw.filter([
    "sggCd", "dealYear", "dealMonth", "dealingGbn", "umdNm",
    "aptNm", "excluUseAr", "dealAmount", "cdealDay"
])
df_filter.columns = [
    "지역코드", "계약연도", "계약월", "거래유형", "법정동",
    "단지명", "전용면적", "거래금액", "해제사유발생일"
]
df_filter.head(3)