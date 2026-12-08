# California Cities – Data Analysis & Visualization

Exploratory analysis of California cities with **pandas** and **matplotlib**: data cleaning, joining two datasets, aggregation, and 2D, 3D and map visualizations.

> Data science coursework, Polytech engineering school.

## Pipeline

1. **Load** the city coordinates (`cal_cities_lat_long.csv`) and the census populations 1980–2010 (`cal_populations_city.csv`).
2. **Clean**: report the missing values and drop incomplete rows.
3. **Join** the two datasets on the city name.
4. **Aggregate**: top counties by number of cities.
5. **Visualize** (figures below).

## Results

| | |
|---|---|
| ![Cities per county](figures/exo5_pie.png) Share of cities per county | ![Incorporation dates](figures/exo6_hist.png) Year each city was incorporated |
| ![2000 vs 2010](figures/exo7_scatter.png) Population in 2000 vs 2010 | ![Top 10 cities](figures/exo8_line.png) Population growth of the 10 largest cities |
| ![3D scatter](figures/exo9_3d.png) Populations in 1990 / 2000 / 2010 | ![Map](figures/exo10_map.png) Map of the cities, colored by 2010 population |

**Finding:** the 3D plot shows a strong linear relationship. City growth is roughly proportional: the cities that were large in 1990 stayed proportionally large in 2010.

## Run it

```bash
python -m venv venv && source venv/bin/activate
pip install pandas matplotlib
python analysis.py        # writes the 6 figures to the current folder
```
