# California cities

A small data analysis of California cities with pandas and matplotlib, done for a data science class at Polytech. It cleans and joins two datasets, then plots them in a few different ways.

The data is two CSV files: city coordinates (`cal_cities_lat_long.csv`) and census populations from 1980 to 2010 (`cal_populations_city.csv`). The script reports missing values and drops incomplete rows, joins the two files on the city name, counts cities per county, and draws the figures below.

| | |
|---|---|
| ![Cities per county](figures/exo5_pie.png) Share of cities per county | ![Incorporation dates](figures/exo6_hist.png) Year each city was incorporated |
| ![2000 vs 2010](figures/exo7_scatter.png) Population in 2000 against 2010 | ![Top 10 cities](figures/exo8_line.png) Growth of the 10 largest cities |
| ![3D scatter](figures/exo9_3d.png) Populations in 1990, 2000 and 2010 | ![Map](figures/exo10_map.png) The cities on a map, coloured by 2010 population |

The 3D plot is the one I found most interesting: the points sit almost on a line. Cities grew roughly in proportion to their size, so the ones that were big in 1990 were still proportionally big in 2010.

## Running it

```bash
python -m venv venv && source venv/bin/activate
pip install pandas matplotlib
python analysis.py        # saves the 6 figures in the current folder
```
