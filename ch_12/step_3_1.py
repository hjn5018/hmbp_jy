from pathlib import Path
import pandas as pd
from folium import Icon, Map, Marker
from step_1_1 import OUT_DIR
from step_2_2 import OUT_2_2

def load_data() -> pd.DataFrame:
    df_raw = pd.read_csv(OUT_2_2, encoding="utf-8")
    return df_raw.dropna(subset=["laty", "lonx"])
    # return df_raw.dropna()

def get_map() -> Map:
    return Map(tiles="CartoDB Voyager", font_size="2rem")

def get_all_coords(df_raw: pd.DataFrame) -> list[tuple[float, float]]:
    return [(sr["laty"], sr["lonx"]) for _, sr in df_raw.iterrows()]

def add_marker(df_raw: pd.DataFrame) -> Map:
    map = get_map()
    map.fit_bounds(get_all_coords(df_raw))
    for _, sr in df_raw.iterrows():
        name, category, addr = sr["name"], sr["category"], sr["addr"]
        marker = Marker(
            location=[sr["laty"], sr["lonx"]],
            tooltip=f"<b>{name}</b><br>{category}<br>{addr}",
            icon=Icon(icon="cutlery", prefix="fa", color="red"),
        )
        marker.add_to(map)
    return map

if __name__ == "__main__":
    df_raw = load_data()
    map = add_marker(df_raw)
    map.save(OUT_DIR / f"{Path(__file__).stem}.html")