# Voyager 1 & 2 Trajectory Data (1977–2005)

This dataset provides daily heliocentric position and trajectory data for Voyager 1 and Voyager 2. It covers the mission phase from launch (Sept 1977) through January 2005.

The primary value of this distribution is the conversion of original NASA Planetary Data System (PDS) fixed-width ASCII tables (.TAB) into machine-readable CSV format. This removes the need for custom parsers and enables immediate analysis in tools like Polars, Pandas, and generic visualization platforms.

## Schema

Both files utilize the following schema. Coordinates are provided in two systems: **Solar Ecliptic (SE)** and **Heliographic (HG)**.

| Column | Type | Unit | Description |
| :--- | :--- | :--- | :--- |
| `YEAR` | INT | Year | Sample year (UTC). |
| `DAY` | INT | Day | Day of Year (1–366). |
| `RANGE_AU` | FLOAT64 | AU | Heliocentric Range: Distance from the Sun's center. |
| `SE_LAT_DEG` | FLOAT64 | Deg | **Solar Ecliptic Latitude:** Angular position perpendicular to the Earth's orbital plane. |
| `SE_LON_DEG` | FLOAT64 | Deg | **Solar Ecliptic Longitude:** Angular position along the Earth's orbital plane. |
| `HG_LAT_DEG` | FLOAT64 | Deg | **Heliographic Latitude:** Angular position relative to the Sun's rotational equator. |
| `HG_LON_DEG` | FLOAT64 | Deg | **Heliographic Longitude:** Angular position along the Sun's rotational equator. |
| `IHG_LON_DEG` | FLOAT64 | Deg | **Inertial Solar Heliographic Longitude:** Longitude with respect to the ascending node of the solar equator. |

## Sources

The data is compiled from two distinct NASA PDS datasets, each corresponding to one of the Voyager spacecraft:
- [VOYAGER 1 DAILY POSITION V1.0](https://pds.nasa.gov/ds-view/pds/viewDataset.jsp?dsid=VG1-SS-POS-6-1DAY-V1.0)
- [ VOYAGER 2 DAILY POSITION V1.0](https://pds.nasa.gov/ds-view/pds/viewDataset.jsp?dsid=VG2-SS-POS-6-1DAY-V1.0)

## License & Attribution

This dataset is available under public domain. As the data was generated solely by the NASA, it is freely available for use, modification, and redistribution without restriction. Attribution to NASA is strongly requested to acknowledge the original source.
