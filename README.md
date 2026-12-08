# Which Areas in Lagos are prone to flooding, along with pathways for routing flooded areas? (OJO LGA)

This project helps quickly identify areas prone to flooding, especially during the rainy season.
It also identifies the best drainage routes for flooded areas.
For the Urban Planning Committee.
Ojo LGA, Lagos State, Nigeria.

**GeoDev Lab Africa, Cohort One.** Yusuf Isaiah Ifeanyichukwu / POD 5

---

## The question

Flooded areas in Ojo LGA with possible drainage routes.

## What's in here

```
geodev-lab-project/
├── docs/
│   ├── 01-project-brief.md      Week 1
│   ├── 02-data-notes.md         Week 2
│   └── 03-data-preparation.md   Week 3
├── data/
│   ├── raw/                     downloads, not committed
│   └── processed/               outputs, not committed
├── dev/
│   ├── hello.py                 prints "My setup works"
│   ├── check.py                 prints the pandas version
│   ├── pyproject.toml
│   ├── uv.lock
│   ├── ward.csv
│   ├── analyse.py
│   ├── poverty_states.csv
│   ├── inspect_data.py
│   ├── summary.csv
│   ├── settlement.csv
│   ├── summary.py                       
│   └── screenshot/          
├── month-1/
│   ├── month-1-surmarry.md                  
│   └── waterway_extent          output map of month one
└── requirements.txt
```

## How to run it

```bash
git clone https://github.com/Isadragon18/geodev-lab-project.git
cd geodev-lab-project

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

The data is not in this repository. Every source is linked in
[the project brief](docs/01-project-brief.md), so anyone can fetch it.

## Month 2: development environment and early Python
- Week 5: set up Python, VS Code, and the terminal. hello.py runs.
- Week 6: set up the project with uv and add pandas + requests. check.py prints the pandas version.
- Week 7: analyse.py reads ward.csv, converts each area, and classifies each ward.
- Week 8: inspect_data.py summarises the poverty rate and rank in my poverty states file.
- Week 9: summary.py summarises each column of my settlement CSV file based on the smallest, largest, average, and count value.
- It also creates a summary CSV file.
## Month 2 Reflection:
-  This month has opened my eyes to an automated way of digitizing my GIS manual file check.

## Month 3: Geospatial Python and Automation
- Week 10: Geopandas. Loaded, checked, joined, and mapped my ward layer in code.
- Week 11: CRS and Spatial operations. Reprojected to EPSG: 32631 and measured the water area in each wards.
- Week 12: Raster. Computed the mean DEM of my study area and summarized it per wards.
- Week 13: Batch Processing. my_batch.py process the study area & features to one CRS and clips each feature to the study area (also creates a map for each features).

## Progress

- [x] Week 1, project brief with a source link for every dataset
- [x] Week 2, data downloaded, opened, and described
- [x] Week 3, reprojected, clipped, and quality-checked
- [x] Week 4, first spatial analysis, checked four ways
- [x] Week 5, The Terminal and VS Code
- [x] Week 6, Environments and project setup with uv
- [x] Week 7, Python and the six ideas
- [x] Week 8, Python, files and data
- [x] Week 9, Consolidation and refactoring

---

Yusuf Isaiah Ifeanyichukwu · GeoDev Lab Africa
Learn. Build. Collaborate. Transform.
