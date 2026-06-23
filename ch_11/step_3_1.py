import geopandas as gpd
from datakart import Sgis

SGIS_KEY, SGIS_SECRET = "27254acf169f4da78998", "eadce9cb109b4b8abcdb"
sgis = Sgis(SGIS_KEY, SGIS_SECRET)
resp: str = sgis.hadm_area(adm_cd="11", low_search="1")
gdf_resp:gpd.GeoDataFrame = gpd.read_file(resp)
gdf_resp

gdf_resp.plot()