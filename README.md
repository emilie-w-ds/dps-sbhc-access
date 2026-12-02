# DPS schools and Denver Health school-based health centers

Which Denver Public Schools are far from a Denver Health school-based health center (SBHC),
and are those schools in areas with high child poverty or many uninsured children?

## Setup

```bash
python3 -m venv DPS
source DPS/bin/activate
pip install -r requirements.txt
```

## Data

### Files to download

These large files are not stored in this repository. Download them into the project folder:

- **Public School Locations 2024-25** (NCES EDGE): https://nces.ed.gov/programs/edge/Geographic/SchoolLocations
  - `Public_School_Locations_2024-25/` (shapefile)
  - `data/Public_School_Locations_2024-25.geojson`, `data/Public_School_Locations_2024-25.csv`
  - `data/EDGE_GEOCODE_PUBLIC_TECHDOC.pdf` (documentation)
- **Census tracts, Colorado** (TIGER/Line 2023): https://www2.census.gov/geo/tiger/TIGER2023/TRACT/tl_2023_08_tract.zip
  - `data/tl_2023_08_tract.zip`
- **ACS 2020-2024 5-year estimates**, all Colorado tracts: https://data.census.gov
  - Download each table, then rename the files as shown:
  - Table S1701: `data/acs_child_poverty.csv` (column descriptions: `data/acs_child_poverty_columns.csv`)
  - Table S2701: `data/acs_uninsured.csv` (column descriptions: `data/acs_uninsured_columns.csv`)

### Files included

These files are already in the repository. The links show where the data comes from:

- **Census Geocoder** (Find Geographies, Address Batch): https://geocoding.geo.census.gov/geocoder/
  - Inputs: `data/sbhc_census_batch.csv`, `data/schools_census_batch.csv`
  - Results: `data/sbhc_geocoded.csv`, `data/schools_geocoded.csv`
- **Health center addresses**: `data/sbhc_locations.csv`

## Map

Interactive map: https://emilie-w-ds.github.io/dps-sbhc-access/

Run `01_Schools.ipynb` to rebuild `index.html`.
