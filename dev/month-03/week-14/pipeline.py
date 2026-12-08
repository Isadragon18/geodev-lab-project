"""Month 3 pipeline: from raw data to an analysis ready dataset.

Run from root directory of repoistory:
    uv run month-03/week-14/pipeline.py
"""

import logging
import time
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

import ward_tools as wt

# ------ Set up Paths and only editable parameters ------
AREA_PATH = Path("data/raw/my_dataset/study_area.gpkg")
WARDS = Path("data/raw/my_dataset/My_wards.gpkg")
FEATURES_SETTLE = Path("data/raw/my_dataset/settlement.gpkg")
FEATURES_WATER = Path("data/raw/my_dataset/NaturalWater.gpkg")
FEATURES_RIVER = Path("data/raw/my_dataset/River.gpkg")
STUDY_AREA = "Ojo"
DEM = Path("data/raw/my_dataset/dem_AOI.tif")
WORKING_CRS = "EPSG:32631"
OUT_DIR = Path("month-03/week-14/output")
# --------------------------------------------------------

OUT_DIR.mkdir(parents=True, exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(OUT_DIR / "pipeline.log", mode="w"),
        logging.StreamHandler(),
    ],
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)
log = logging.getLogger("pipeline")


def load():
    """Load the raw data to get layers."""
    wards = wt.load_layer(WARDS)
    wards_area = wt.study_wards(wards, STUDY_AREA, "lga")
    water_bodies = wt.load_layer(FEATURES_WATER)
    rivers = wt.load_layer(FEATURES_RIVER)
    settlements = wt.load_layer(FEATURES_SETTLE)
    log.info("Loaded %d wards, %d water bodies, %d rivers and %d settlements.",
            len(wards_area), len(water_bodies), len(rivers), len(settlements))
    return wards_area, water_bodies, rivers, settlements

def prepare(wards_area, water_bodies, rivers, settlements_area):
    """Reproject all layers to the same CRS with valid geometry and Clip features to study area."""
    area = wt.load_layer(AREA_PATH)
    wards_area = wt.prepare(wards_area, WORKING_CRS)
    settles = wt.prepare(settlements_area, WORKING_CRS)
    water_area = wt.prepare(water_bodies, WORKING_CRS)
    river_area = wt.prepare(rivers, WORKING_CRS)
    settle_area = wt.clipping_features(settles, area)
    log.info("Clipped %d settlement within study area.", len(settle_area))
    return wards_area, settle_area, water_area, river_area

def analyse(wards_area, settle_area, water_area, river_area):
    """Creates two variables for wards and settlement"""
    wards_area["area_km2"] = (wards_area.area / 1_000_000).round(2)
    wards_area = wt.count_features(wards_area, settle_area, "ward", "Settlement_Count")
    wards_area = wt.dem_mean(DEM, wards_area, "Mean_Elevation")
    water_area = wt.rename_col(water_area, "full_id", "water_id")
    wards_area = wt.distance_from_water(wards_area, water_area, "water_id", "ward", "water_body")
    river_area = wt.rename_col(river_area, "full_id", "river_id")
    wards_area = wt.distance_from_water(wards_area, river_area, "river_id", "ward", "river")
    settle_area = wt.distance_from_water(settle_area, water_area, "water_id", "block_id", "water_body")
    settle_area = wt.distance_from_water(settle_area, river_area, "river_id", "block_id", "river")
    settle_area = wt.dem_mean(DEM, settle_area, "Mean_Elevation")
    return wards_area, settle_area

def check(wards_area, settle_area):
    """Confirms the count for features within study area are accurate."""
    counts = wards_area["Settlement_Count"].sum() 
    if counts != len(settle_area):
        outside = len(settle_area) - counts
        log.warning("%d Settlements are missing from Study area.", outside)
    else:
        log.info("Check passed: all %d settlements counted once.")
    
def export(wards_area, water_area, river_area, settle_area):
    """Export a gpkg file, csv file and a map"""
    wards_area.to_file(OUT_DIR / "Ward_analysis.gpkg", layer="wards_analysis")
    table = wards_area.drop(columns="geometry")
    table.to_csv(OUT_DIR / "Ward_analysis.csv", index=False)
    
    settle_area.to_file(OUT_DIR / "Settlement_analysis.gpkg", layer="settlement_analysis")
    table = settle_area.drop(columns="geometry")
    table.to_csv(OUT_DIR / "Settlement_analysis.csv", index=False)
    
    fig, ax = plt.subplots(figsize=(7,8))
    wards_area.plot(ax=ax, color="green", edgecolor="black")
    water_area.plot(ax=ax, color="blue")
    river_area.plot(ax=ax, color="blue")
    settle_area.plot(ax=ax, column="Mean_Elevation", cmap="Greys", edgecolor="red", linewidth=0.1, legend=True, legend_kwds={"label": "Mean Elevation of settlements."})
    ax.set_title(f"Flood Risk Map by Settlement of {STUDY_AREA} LGA.")
    ax.set_axis_off()
    fig.savefig(OUT_DIR / "Flood_risk_map.png", dpi=150, bbox_inches="tight")
    log.info("Wrote outputs to %s.", OUT_DIR)
    
def main():
    """Run five stages in order : This is the table of content."""
    start = time.perf_counter()
    ward, water, river, settlement = load()
    ward, settlement, water, river = prepare(ward, water, river, settlement)
    ward, settlement = analyse(ward, settlement, water, river)
    check(ward, settlement)
    export(ward, water, river, settlement)
    log.info("Pipeline finished in %.1f seconds.", time.perf_counter() - start)
    
if __name__ == "__main__":
    main()