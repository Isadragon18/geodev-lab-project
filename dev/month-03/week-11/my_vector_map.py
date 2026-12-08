import geopandas as gpd
import matplotlib.pyplot as plt

study_area = gpd.read_file("my_data/study_area.gpkg")
wards = gpd.read_file("my_data/My_wards.gpkg")
natural_rivers = gpd.read_file("my_data/naturalwater_reprojected.gpkg")

my_wards = wards[wards["lga"] == "Ojo"]

projected_wards = my_wards.to_crs(32631)
projected_area = my_wards.to_crs(32631)
projected_rivers = natural_rivers.to_crs(32631)

fig, ax = plt.subplots(figsize=(7,8))
projected_area.plot(ax=ax, color="#E6F2F3", edgecolor="#037E8E")
projected_wards.plot(ax=ax, edgecolor="#141414")
# projected_rivers.plot(ax=ax, color="#4E05EC")
ax.set_title("My Map")
ax.set_axis_off()

fig.savefig("data/processed/facilities_map.png", dpi=150, bbox_inches="tight")
print("Saved map to data/processed/my_map_vector.png")