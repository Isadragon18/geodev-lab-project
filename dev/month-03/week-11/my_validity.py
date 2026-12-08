from shapely.validation import explain_validity
import geopandas as gpd

wards = gpd.read_file("my_data/My_wards.gpkg").to_crs(32631)


my_wards = wards[wards["lga"] == "Ojo"]
print(f"  Error: {explain_validity(**my_wards.geometry)}")