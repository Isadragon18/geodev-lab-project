"""Reuseable Function for wards analysis in a study area."""
import geopandas as gpd
import pandas as pd
import numpy as np
import rasterio
from rasterio.mask import mask


def load_layer(path, layer=None):
    """Load a vector layer from a file, checks of data is empty and no CRS."""
    data = gpd.read_file(path, layer=layer)
    if data.empty:
        raise ValueError(f"{path}' as no feature.")
    if data.crs is None:
        raise ValueError(f"{path}' has no CRS, set it before running.")
    return data

def study_wards(wards, study_area, id_col):
    return wards[wards[id_col] == study_area]

def prepare(layer, crs):
    """Preprocess a vector layer to a specific CRS and make geometry valid."""
    layer = layer.to_crs(crs)
    layer["geometry"] = layer.make_valid()
    return layer

def count_features(polygon, features, id_col, out_col):
    """Count the number of features that are within each polygon."""
    pts = features.copy()
    pts["geometry"] = features.geometry.representative_point()

    joined = gpd.sjoin(pts, polygon[[id_col, "geometry"]], how="left", predicate="within")
    joined = joined[~joined.index.duplicated(keep="first")]
    counts = joined.groupby(id_col, dropna=False).size().rename(out_col).reset_index()
    results = polygon.merge(counts, on=id_col, how="left")
    results[out_col] = results[out_col].fillna(0).astype(int)
    return results

def dem_mean(dem_path, polygons, out_col):
    """Calculate the mean DEM value for each polygon."""
    with rasterio.open(dem_path) as src:
        shapes = polygons.to_crs(src.crs).geometry
        means = []
        for geom in shapes:
            cells, _ = mask(src, [geom], crop=True, filled=False)
            means.append(float(cells.mean()) if cells.count() > 0 else np.nan)
    polygons[out_col] = np.round(means, 1)
    return polygons

def clipping_features(features, polygon):
    # Implementation for clipping features goes here
    clip_features = gpd.clip(features, polygon)
    return clip_features

def distance_from_water(polygons, feature, id_col, pol_id, name):
    """Calculate the distance from each polygon to the nearest water feature."""
    water = feature.reset_index(drop=True)
    water[id_col] = water.index
    
    polygon = polygons.reset_index(drop=True)
    polygon[pol_id] = polygon.index

    nearest = gpd.sjoin_nearest(
        polygon[[pol_id, "geometry"]],
        water[[id_col, "geometry"]],
        how="left",
        distance_col=f"dist_m_{name}",
    )

    nearest = (nearest.sort_values(f"dist_m_{name}").drop_duplicates(subset=pol_id, keep="first"))
    polygon = polygon.merge(nearest[[pol_id, id_col, f"dist_m_{name}"]], on=pol_id, how="left")
    polygon[f"dist_m_{name}"] = (polygon[f"dist_m_{name}"] / 1000).round(2)
    return polygon

def clean_name(name):
    return str(name).strip().upper().replace("-", " ").replace("_", " ")

def rename_col(polygon, old_name, new_name):
    return polygon.rename(columns={old_name : new_name})