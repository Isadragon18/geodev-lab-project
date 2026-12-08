import geopandas as gpd

wards = gpd.read_file("my_data/My_wards.gpkg").to_crs(32631)
rivers = gpd.read_file("my_data/NaturalWater.gpkg").to_crs(32631)

my_wards = wards[wards["lga"] == "Ojo"]

river_in_ward = gpd.overlay(
    rivers, my_wards[["ward", "geometry"]],
    how="intersection", keep_geom_type=True
)

river_in_ward["river_area_m2"] = river_in_ward.geometry.area


