import rasterio
import geopandas as gpd
import numpy as np
from rasterio.mask import mask


# with rasterio.open("my_data/dem_AOI.tif") as src:
#     polygon = gpd.read_file("my_data/My_wards.gpkg").to_crs(src.crs)
#     polygon = polygon[polygon["lga"] == "Ojo"]
#     means = []
#     for geom in polygon.geometry:
#         cells, _ = mask(src, [geom], crop=True, filled=False)
#         means.append(float(cells.mean()))
    
# polygon["mask_sample"] = np.round(means, 1)
# print(polygon[["ward" , "mask_sample"]])


polygon = gpd.read_file("my_data/My_wards.gpkg").to_crs("EPSG:32631")
features = gpd.read_file("my_data/area_settle.gpkg").to_crs("EPSG:32631")

# pts = features.copy()
# pts["geometry"] = features.geometry.representative_point()

# joined = gpd.sjoin(pts, polygon[["ward", "geometry"]], how="left", predicate="within")
# joined = joined[~joined.index.duplicated(keep="first")]
# counts = joined.groupby("ward", dropna=False).size().rename("count").reset_index()

# inter = gpd.overlay(features.reset_index(names="fid"),
#                     polygon[["ward", "geometry"]], how="intersection")
# inter["area"] = inter.geometry.area
# best = inter.sort_values("area", ascending=False).drop_duplicates("fid")
# counts = best.groupby("ward").size().rename("count").reset_index()


print(counts)

