import geopandas as gpd
import matplotlib.pyplot as plt

wards = gpd.read_file("my_data/My_wards.gpkg").to_crs(32631)
rivers = gpd.read_file("my_data/NaturalWater.gpkg").to_crs(32631)

my_wards = wards[wards["lga"] == "Ojo"]

# reach = rivers[["geometry"]].copy()
# reach["geometry"] = reach.buffer(2000)
# reach = reach.dissolve()
# print("Buffered", len(reach), "rivers")

# fig, ax = plt.subplots(figsize=(7,8))
# reach.plot(ax=ax, color="#E6F2F3", edgecolor="#037E8E")

# fig.savefig("data/processed/test_map.png", dpi=150, bbox_inches="tight")

joined = gpd.sjoin(rivers, my_wards[["ward", "geometry"]], how="inner", predicate="intersects")
counts = joined.groupby("ward").size().rename("river_count").reset_index()
my_wards = my_wards.merge(counts, on="ward", how="left")
my_wards["river_count"] = my_wards["river_count"].fillna(0).astype(int)
print(my_wards[["ward", "river_count"]])
print("Total counted: ", my_wards["river_count"].sum(),"of ", len(rivers), "rivers")