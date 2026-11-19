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

Large raw files are not stored in this repository. Download them into the project folder:

- **Public School Locations 2024-25** (NCES EDGE): https://nces.ed.gov/programs/edge/Geographic/SchoolLocations
  - `Public_School_Locations_2024-25/` (shapefile)
  - `data/Public_School_Locations_2024-25.geojson`, `data/Public_School_Locations_2024-25.csv`
  - `data/EDGE_GEOCODE_PUBLIC_TECHDOC.pdf` (documentation)

Small files included in `data/`: `sbhc_locations.csv`, `sbhc_census_batch.csv`.
