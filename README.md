Analysis of CO2 flux from eddy covariance data at Harvard Forest

## What it does

`main.py` runs the following steps in order:

1. **Summary statistics**: plots CO₂ flux as a time series and reports the number of observations, the mean, and the 25th/75th percentiles.
2. **Missing data check**: bar plot of the percentage of days with no observation in each year.
3. **Seasonal cycle**: average CO₂ flux by month for each year, plotted for comparison across years.
4. **Linear regression**: a multiple linear regression (ordinary least squares, implemented directly with the normal equations) of CO₂ flux on meteorological predictors. Plots the modeled vs. observed flux and the contribution of each predictor over time, and reports the correlation between observed and predicted values.
5. **Annual average flux**: average modeled CO₂ flux per year, plotted as a time series.

## Data

Eddy flux data from the [Harvard Forest Data Archive](https://harvardforest.fas.harvard.edu/data-archive), an open data source.

## Requirements

- Python 3.9+
- NumPy
- Matplotlib

## Usage

Place `harvard_forest-2.csv` in the same folder as `main.py`, then run:

```
python main.py
```