from pathlib import Path
import pandas as pd
from tqdm import tqdm
from step_1_1 import OUT_DIR
from step_1_5 import OUT_1_5
from step_2_1 import fetch_naver_local

OUT_2_2 = OUT_DIR / f"{Path(__file__).stem}.csv"

def naver_local_to_csv():
    df_raw = pd.read_csv(OUT_1_5, encoding="utf-8")
    addr_list = []
    nrows, _ = df_raw.shape
    with tqdm(total=nrows) as pbar:
        for idx, sr in df_raw.iterrows():
            name, category = sr["name"], sr["category"]
            resp = fetch_naver_local(name, category)
            addr_list.append(resp)
            msg = f"[{idx+1:5}[{name:10}]]"
            pbar.set_description(msg)
            pbar.update()
    df_addr = pd.DataFrame(addr_list)
    df_addr.to_csv(OUT_2_2, index=False, encoding="utf-8")

if __name__ == "__main__":
    naver_local_to_csv()
