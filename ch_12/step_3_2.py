from pathlib import Path
import pandas as pd
from folium import Icon, Map, Marker
from folium.plugins import MarkerCluster
from step_1_1 import OUT_DIR  
from step_3_1 import get_all_coords, get_map, load_data

def add_marker_cluster(df_raw: pd.DataFrame) -> Map:
    map = get_map()
    map.fit_bounds(get_all_coords(df_raw))
    cluster = MarkerCluster().add_to(map)
    for idx, sr in df_raw.iterrows():
        name, category, addr = sr["name"], sr["category"], sr["addr"]
        marker = Marker(
            location=[sr["laty"], sr["lonx"]],
            tooltip=f"<b>{name}</b><br>{category}<br>{addr}",
            icon=Icon(icon="cutlery", prefix="fa", color="red"),
        )
        marker.add_to(cluster)
    return map


if __name__ == "__main__":
    df_raw = load_data()
    map = add_marker_cluster(df_raw)
    map.save(OUT_DIR / f"{Path(__file__).stem}.html")
