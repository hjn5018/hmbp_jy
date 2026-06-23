from pathlib import Path
import pandas as pd
from step_1_1 import OUT_DIR
from step_2_1 import OUT_2_1

OUT_2_2 = OUT_DIR / f"{Path(__file__).stem}.csv"

def data_cleaning():
    df_raw: pd.DataFrame
    f_pc_cnt: pd.Series
    f_mo_cnt: pd.Series
    df_sliced: pd.DataFrame
    
    df_raw = pd.read_csv(OUT_2_1, dtype="string")
    f_pc_cnt = df_raw["검색수PC"].str.contains("<")
    f_mo_cnt = df_raw["검색수M"].str.contains("<")
    df_sliced = df_raw.loc[(-f_pc_cnt) & (-f_mo_cnt)]

    df_sliced = df_sliced.astype({"검색수M": int, "클릭률M": float})
    f_mo_cnt_cond = df_sliced["검색수M"] > 10_000
    f_mo_rate_cond = df_sliced["클릭률M"] > 1.0
    df_cond = df_sliced.loc[(f_mo_cnt_cond) & (f_mo_rate_cond)]
    df_sorted = df_cond.sort_values(["검색수M"], ascending=[False])
    df_sorted.to_csv(OUT_2_2, index=False)

if __name__ == "__main__":
    data_cleaning()