import geopandas as gpd

wards = gpd.read_file("my_data/My_wards.gpkg")
my_wards = wards[wards["lga"] == "Ojo"]
print("Suggested CRS: ", my_wards.estimate_utm_crs())

projected = my_wards.to_crs(32631)

projected["area_km2"] = projected.area / 1_000_000
projected["area_diff"] = projected["area_sqkm"] - projected["area_km2"]

print(projected[["ward", "area_sqkm", "area_km2", "area_diff"]])
print(projected["area_diff"].describe())