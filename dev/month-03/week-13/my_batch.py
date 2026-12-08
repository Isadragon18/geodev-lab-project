from pathlib import Path
import logging
import time

import geopandas as gpd
import pandas as pd
import matplotlib.pyplot as plt

INPUT_FOLDER = Path("my_data/features")
OUTPUT_FOLDER = Path("data/processed/my_test")
IMAGE_FOLDER = Path("data/processed/images")
SUMMARY_FILE = Path("month-03/week-13/my_batch_summary.csv")
LOG_FILE = Path("month-03/week-13/my_batch_run.log")
WORKING_CRS = "EPSG:32631"
OVERWRITE = False
STUDY_AREA = Path("my_data/study_area.gpkg")


logging.basicConfig(
    level=logging.INFO,
    format = "%(asctime)s %(levelname)s %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)
logging.getLogger("pyogrio").setLevel(logging.WARNING)

# Implement a function to load the study area from a GeoPackage
def load_study_area(area_path, area_name):
    area = gpd.read_file(area_path)
    study_area = area[area["lganame"] == area_name]
    if study_area.empty:
        raise ValueError(f"Area not found: {area_name}")
    
    return study_area.to_crs(WORKING_CRS)

def image_sample(feature_path, area_path, area_name):
    # Load the study area
    study_area = load_study_area(area_path, area_name)
    # Load the features to be clipped and reproject to the working CRS
    features = gpd.read_file(feature_path).to_crs(WORKING_CRS)
    # Plot the study area and features
    fig, ax = plt.subplots(figsize=(7,8))
    study_area.plot(ax=ax, color="#43E6F4")
    features.plot(ax=ax, color="#EF1313")
    ax.set_title(f"Map of {feature_path.stem} in {area_name} LGA")
    ax.set_axis_off()

    fig.savefig(IMAGE_FOLDER / f"{feature_path.stem}.png", dpi=150, bbox_inches="tight")
    logging.info("Mapped %s", feature_path.name)
    return {"file": feature_path.name, "status": "done"}

def clipping_features(feature_path, area_path, area_name):
    # Load the study area
    study_area = load_study_area(area_path, area_name)
    # Load the features to be clipped and reproject to the working CRS
    features = gpd.read_file(feature_path).to_crs(WORKING_CRS)
    # Implementation for clipping features goes here
    clip_features = gpd.clip(features, study_area)
    # Save the clipped features to a new GeoPackage
    clip_features.to_file(OUTPUT_FOLDER / f"{feature_path.stem}_clipped.gpkg", layer="clipped")
    logging.info("Clipped %s : %d points out of %d", feature_path.name, len(clip_features), len(features))
    return {"file": feature_path.name, "status": "done", "Features": len(clip_features)}

def main():
    start = time.perf_counter()
    OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
    results = []
    for feature_path in sorted(INPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(clipping_features(feature_path, STUDY_AREA, "Ojo"))
        except Exception as error:
            logging.error("Failed on %s: %s", feature_path.name, error)
            results.append(
                {"file": feature_path.name, "status": "failed", "Features": None}
            )
    for feature_path in sorted(OUTPUT_FOLDER.glob("*.gpkg")):
        try:
            results.append(image_sample(feature_path, STUDY_AREA, "Ojo"))
        except Exception as error:
            logging.error("Failed on %s: %s", feature_path.name, error)
            results.append(
                {"file": feature_path.name, "status": "failed"}
            )
    summary = pd.DataFrame(results)
    summary["Features"]  = summary["Features"].astype("Int64")
    summary.to_csv(SUMMARY_FILE, index=False)
    elapsed = time.perf_counter() - start
    logging.info("Finished %d files in %.1f seconds", len(results), elapsed)
    print(summary)
    
if __name__ == "__main__":
    main()