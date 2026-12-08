# Month 3: Geospatial Python and automation

## The Question
Number of Settlement within each wards of Ojo LGA and the mean Elevation of each settlements?

## What the pipeline does
1. load(): loads all the required layers for analsysis.
2. prepare(): reproject all layers to a unified CRS and clip required layers.
3. analyse(): performs the required spatial operations and joins.
4. check(): confirms the final settlement total are equal to the clipped settlement.
5. export(): creates the required gpkg, csv and png files of analyse.
6. main(): stages the operations.


## How to run it
1. Clone the respository and run 'uv sync' to install the environment.
2. Put the input files in place (see data-notes.md for sources).
3. From the repository root: 'uv run month-03/week-14/pipeline.py'

## Inputs
| File | Source | Notes |
| DEM | NASA Earthdata | Elevation of area |
| Wards | GRID3 | Wards boundary |
| Settlement | GRID3 | Settlement distribution |
| River | OSM | River path |
| Waterbodies | OSM | Water bodies |

## Outputs
| File | What it holds |
| Flood Risk Map | Picture display of seetlement and colored by mean elevation |
| pipeline.log | History log of all the runs |
| Settlement analysis.gpkg | Settlement with distance to water bodies |
| Settlement analysis.csv | Table of the Settlements information and Mean elevation |
| Ward analysis.gpkg | Wards, area, number of settlements and distance to water |
| Ward analysis.csv | Table format of the gpkg without geometry |

## Findings
After all the analysis, found 52 settlements not within any of the wards but within
the study area. This is likely due to some settlements built onto waters, with wards 
boundaries not cutting into them. More than half of the settlements have high elevation 
far away from waterbodies.

## Limitations
Not enough data to make a more concrete analysis. Lack good data on drainage system 
and flooding report of Lagos.


## Weekly work
- [Week 10](week-10/) GeoPandas
- [Week 11](week-11/) CRS and spatial operations
- [Week 12](week-12/) Rasters
- [Week 13](week-13/) Batch processing
- [Week 14](week-14/) Pipeline